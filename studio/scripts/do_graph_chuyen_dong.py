"""Đo graph chuyển động (speed curve) của video mẫu theo từng shot — TC-20261203-03.

Đo thật trên khung thu nhỏ: bám điểm đặc trưng (Lucas-Kanade nhiều tầng) + affine RANSAC giữa 2 khung liền nhau:
  - toc_do: tốc độ trượt khung (pan/tilt/tracking) = % chiều rộng khung mỗi giây
  - zoom:   tốc độ phóng/thu = % tỉ lệ mỗi giây (dương = zoom in / dolly in)
Cắt shot khi tương quan histogram thấp, hoặc ít điểm khớp affine, hoặc trượt quá nửa khung trong 1 khung.
Mỗi shot gắn nhãn hình dạng đường cong (graph editor):
  dung_yen · deu · tang_toc · giam_toc · cham_nhanh_cham (easy ease) · nhanh_cham_nhanh (speed ramp)

Đầu ra trong --out: graph.csv (từng khung), shots.json (nhãn, số đo), graph.png (đồ thị + vạch cắt).
Đây là số đo chuyển động KHUNG HÌNH (camera hoặc keyframe scale/position của cả khung). Chuyển động
của chữ, icon, layer nhỏ không tách được bằng đo toàn khung → ghi tay vào phiếu PHAN_TICH_MAU.md.

Chạy:  python studio/scripts/do_graph_chuyen_dong.py <video> --out <thư mục> [--tu 0] [--den 30]
"""
import argparse, csv, json, pathlib, sys
import cv2
import numpy as np

W = 320            # bề rộng khung khi đo
CAT = 0.6          # tương quan histogram dưới mức này = cắt shot
TINH = 2.5         # %/s: dưới mức này coi như đứng yên (rung tay, nhiễu đo trên video thật ~1–2,3)
TI_LE = 1.5        # chênh lệch giữa các phần ba shot để gọi là đổi tốc
KHOP = 0.3         # tỉ lệ điểm khớp affine dưới mức này = cắt shot (2 cảnh cùng độ sáng)


def hist(g):
    h = cv2.calcHist([g], [0], None, [64], [0, 256])
    return cv2.normalize(h, h).flatten()


def chuyen_dong(a, b):
    """Trượt (dx, dy px/khung) và tỉ lệ zoom mỗi khung: bám điểm LK nhiều tầng + affine RANSAC."""
    p0 = cv2.goodFeaturesToTrack(a, 300, 0.01, 7)
    if p0 is None or len(p0) < 8:
        return None
    p1, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p0, None, winSize=(21, 21), maxLevel=4)
    ok = st.ravel() == 1
    if ok.sum() < 8:
        return None
    m, inl = cv2.estimateAffinePartial2D(p0[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=2.0)
    if m is None:
        return None
    s = float(np.hypot(m[0, 0], m[1, 0]))          # tỉ lệ phóng giữa 2 khung
    h, w = a.shape
    c = np.array([w / 2, h / 2])
    dx, dy = m[:, :2] @ c + m[:, 2] - c            # độ trượt của tâm khung
    return float(dx), float(dy), s - 1, float(inl.sum()) / len(inl)


def nhan(v):
    v = np.convolve(v, np.ones(5) / 5, mode='same') if len(v) >= 5 else v
    if len(v) < 6:
        return 'qua_ngan'
    if np.max(np.abs(v)) < TINH:
        return 'dung_yen'
    a, b, c = (float(np.mean(np.abs(p))) + 1e-6 for p in np.array_split(v, 3))
    if b > TI_LE * a and b > TI_LE * c:
        return 'cham_nhanh_cham'
    if b * TI_LE < a and b * TI_LE < c:
        return 'nhanh_cham_nhanh'
    if c > TI_LE * a:
        return 'tang_toc'
    if a > TI_LE * c:
        return 'giam_toc'
    return 'deu'


def do(video, tu=0.0, den=None):
    cap = cv2.VideoCapture(str(video))
    if not cap.isOpened():
        raise SystemExit(f'không mở được video: {video}')
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    cap.set(cv2.CAP_PROP_POS_MSEC, tu * 1000)
    rows, prev, ph, shot, i = [], None, None, 0, int(round(tu * fps))
    while True:
        ok, fr = cap.read()
        if not ok or (den is not None and i / fps > den):
            break
        h = int(fr.shape[0] * W / fr.shape[1])
        g = cv2.cvtColor(cv2.resize(fr, (W, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        hh = hist(g)
        cd = None
        row = {'khung': i, 't': round(i / fps, 3), 'shot': shot, 'toc_do': '', 'dx': '', 'dy': '', 'zoom': ''}
        if prev is not None:
            if cv2.compareHist(ph, hh, cv2.HISTCMP_CORREL) < CAT:
                shot += 1
                row['shot'] = shot
            elif (cd := chuyen_dong(prev, g)) is not None:
                dx, dy, z, khop = cd
                if khop < KHOP or np.hypot(dx, dy) > W / 2 or abs(z) > 0.3:
                    shot += 1
                    row['shot'] = shot
            if cd is not None and row['shot'] == rows[-1]['shot']:
                k = 100 * fps / W
                row.update(dx=round(dx * k, 2), dy=round(dy * k, 2),
                           toc_do=round(float(np.hypot(dx, dy)) * k, 2), zoom=round(z * 100 * fps, 2))
        rows.append(row)
        prev, ph, i = g, hh, i + 1
    cap.release()
    return fps, rows


def doan_cham(rs, v):
    """Đoạn trong shot chậm dưới 50 % tốc độ đỉnh (p90) ≥3 khung: bắt speed ramp cục bộ mà nhãn 3 phần bỏ sót."""
    if len(v) < 6:
        return []
    s = np.convolve(v, np.ones(3) / 3, mode='same')
    ref = float(np.percentile(s, 90))
    if ref < TINH * 2:
        return []
    out, dau = [], None
    for k, x in enumerate(list(s < 0.5 * ref) + [False]):
        if x and dau is None:
            dau = k
        elif not x and dau is not None:
            if k - dau >= 3:
                out.append([rs[dau]['t'], rs[k - 1]['t']])
            dau = None
    return out


def tom_tat(rows):
    out = []
    for s in sorted({r['shot'] for r in rows}):
        rs = [r for r in rows if r['shot'] == s]
        rv = [r for r in rs if r['toc_do'] != '']
        v = np.array([r['toc_do'] for r in rv], dtype=float)
        z = np.array([r['zoom'] for r in rs if r['zoom'] != ''], dtype=float)
        out.append({'shot': s, 'tu': rs[0]['t'], 'den': rs[-1]['t'],
                    'toc_do_tb': round(float(v.mean()), 2) if len(v) else 0.0,
                    'toc_do_dinh': round(float(v.max()), 2) if len(v) else 0.0,
                    'dinh_tai': rv[int(v.argmax())]['t'] if len(v) else None,
                    'nhan_toc_do': nhan(v), 'doan_cham': doan_cham(rv, v), 'zoom_tb': round(float(z.mean()), 2) if len(z) else 0.0,
                    'nhan_zoom': nhan(z)})
    return out


def ve(rows, shots, path):
    H, Wd, L = 360, 1200, 50
    img = np.full((H, Wd, 3), 255, np.uint8)
    t0, t1 = rows[0]['t'], max(rows[-1]['t'], rows[0]['t'] + 1e-3)
    vs = [abs(r[k]) for r in rows for k in ('toc_do', 'zoom') if r[k] != '']
    vmax = max(vs + [TINH * 2])
    X = lambda t: int(L + (t - t0) / (t1 - t0) * (Wd - L - 10))
    Y = lambda v: int(H - 30 - v / vmax * (H - 60))
    cv2.line(img, (L, H - 30), (Wd - 10, H - 30), (0, 0, 0), 1)
    for s in shots[1:]:
        cv2.line(img, (X(s['tu']), 10), (X(s['tu']), H - 30), (160, 160, 160), 1)
    for s in shots:
        cv2.putText(img, s['nhan_toc_do'], (X(s['tu']) + 3, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 200), 1)
    for k, col in (('toc_do', (200, 60, 0)), ('zoom', (0, 150, 0))):
        pts = [(X(r['t']), Y(abs(r[k]))) for r in rows if r[k] != '']
        for a, b in zip(pts, pts[1:]):
            if b[0] - a[0] < 20:
                cv2.line(img, a, b, col, 2)
    cv2.putText(img, f'xanh duong: toc do %w/s   xanh la: |zoom| %/s   dinh truc = {vmax:.0f}',
                (L, H - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1)
    cv2.imwrite(str(path), img)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('--out', required=True)
    ap.add_argument('--tu', type=float, default=0.0)
    ap.add_argument('--den', type=float)
    a = ap.parse_args(argv)
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    fps, rows = do(a.video, a.tu, a.den)
    if len(rows) < 2:
        raise SystemExit('video quá ngắn để đo')
    with open(out / 'graph.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    shots = tom_tat(rows)
    (out / 'shots.json').write_text(json.dumps({'video': str(a.video), 'fps': fps, 'shots': shots},
                                               ensure_ascii=False, indent=1), encoding='utf-8')
    ve(rows, shots, out / 'graph.png')
    for s in shots:
        print(f"shot {s['shot']}: {s['tu']}–{s['den']}s  tốc độ {s['nhan_toc_do']} (tb {s['toc_do_tb']}, "
              f"đỉnh {s['toc_do_dinh']} %w/s @ {s['dinh_tai']}s)  zoom {s['nhan_zoom']} (tb {s['zoom_tb']} %/s)"
              + (f"  đoạn chậm {s['doan_cham']}" if s['doan_cham'] else ''))
    return shots


if __name__ == '__main__':
    main(sys.argv[1:])
