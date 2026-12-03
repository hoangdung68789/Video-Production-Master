"""Thư viện đường cong (graph) + time remap cho dựng video — TC-20261203-06.

Một nguồn công thức dùng chung cho cả Python (FFmpeg/OpenCV) và để đối chiếu với Remotion/GSAP:
  - cubic-bezier giải đúng x(u)=t (Newton + chia đôi), giống CSS / Remotion Easing.bezier
  - preset: linear, easy_ease (After Effects: tốc độ 0, influence 33,33 % hai phía), ease_in/out/in_out,
    day_tha (đẩy rồi thả — đo từ mẫu pin 1147010598889097231), expo_out, back, elastic, bounce, steps, spring
  - expo_scale: nội suy tỉ lệ zoom trong không gian log (GSAP ExpoScaleEase) để zoom "đều mắt"
  - speed ramp: đổi tốc độ nguồn theo hồ sơ (giây nguồn / giây ra), có pha trộn khung (frame mix)

CLI:
  python studio/scripts/graph_ease.py ve <thư mục ra>                       # vẽ value + speed của mọi preset
  python studio/scripts/graph_ease.py push <ảnh> <ra.mp4> --ease day_tha --tu 1 --den 1.35 --giay 2 [--expo]
  python studio/scripts/graph_ease.py remap <video> <ra.mp4> --toc "0:1,1:1,1.2:0.25,2:0.25,2.2:1" --ease easy_ease
Nguồn: Adobe After Effects Help "Speed" (Easy Ease = tốc độ 0, influence 33,33 %) và "Time-stretching and time-remapping"
(frame blending: Frame Mix / Pixel Motion); remotion.dev/docs/easing, /docs/spring; gsap.com/docs/v3/Eases/ExpoScaleEase.
"""
import argparse, math, sys
from pathlib import Path
import numpy as np


# ---------- đường cong cơ bản (đầu vào t∈[0,1], ra tiến độ) ----------
def bezier(x1, y1, x2, y2):
    """cubic-bezier(x1,y1,x2,y2) như CSS: giải u từ x(u)=t rồi trả y(u). x1,x2 ∈ [0,1]."""
    if not (0 <= x1 <= 1 and 0 <= x2 <= 1):
        raise ValueError('x1, x2 phải trong [0,1] để thời gian đơn điệu')
    cx, cy = 3 * x1, 3 * y1
    bx, by = 3 * (x2 - x1) - cx, 3 * (y2 - y1) - cy
    ax, ay = 1 - cx - bx, 1 - cy - by
    X = lambda u: ((ax * u + bx) * u + cx) * u
    Y = lambda u: ((ay * u + by) * u + cy) * u
    dX = lambda u: (3 * ax * u + 2 * bx) * u + cx

    def f(t):
        t = min(max(float(t), 0.0), 1.0)
        u = t
        for _ in range(8):                         # Newton
            e = X(u) - t
            d = dX(u)
            if abs(e) < 1e-7:
                return Y(u)
            if abs(d) < 1e-6:
                break
            u -= e / d
        lo, hi, u = 0.0, 1.0, t                    # dự phòng: chia đôi
        for _ in range(60):
            if X(u) < t:
                lo = u
            else:
                hi = u
            u = (lo + hi) / 2
        return Y(u)
    return f


def out(f):
    return lambda t: 1 - f(1 - t)


def in_out(f):
    return lambda t: f(2 * t) / 2 if t < 0.5 else 1 - f(2 * (1 - t)) / 2


def back(s=1.70158):                               # công thức Remotion/React Native Easing.back
    return lambda t: t * t * ((s + 1) * t - s)


def elastic(b=1.0):                                # Easing.elastic(bounciness)
    p = b * math.pi
    return lambda t: 1 - math.cos(t * math.pi / 2) ** 3 * math.cos(t * p)


def bounce(t):                                     # Easing.bounce
    if t < 1 / 2.75:
        return 7.5625 * t * t
    if t < 2 / 2.75:
        t -= 1.5 / 2.75
        return 7.5625 * t * t + 0.75
    if t < 2.5 / 2.75:
        t -= 2.25 / 2.75
        return 7.5625 * t * t + 0.9375
    t -= 2.625 / 2.75
    return 7.5625 * t * t + 0.984375


def steps(n):
    return lambda t: min(math.floor(t * n), n - 1) / max(n - 1, 1) if t < 1 else 1.0


def spring(damping=10.0, mass=1.0, stiffness=100.0, nguong=0.005):
    """Lò xo tắt dần (x'' = -k x - c v)/m, kéo giãn để chạm |1-x|<nguong ở t=1 (như durationInFrames của Remotion)."""
    dt, x, v, xs = 1 / 600, 0.0, 0.0, [0.0]
    for _ in range(600 * 20):
        a = (-stiffness * (x - 1) - damping * v) / mass
        v += a * dt
        x += v * dt
        xs.append(x)
    xs = np.array(xs)
    ngoai = np.nonzero(np.abs(xs - 1) >= nguong)[0]
    n = (ngoai[-1] + 1) if len(ngoai) else 1
    xs = xs[:n + 1]
    return lambda t: float(np.interp(min(max(t, 0), 1) * n, np.arange(len(xs)), xs)) if t < 1 else 1.0


PRESET = {
    'linear': lambda t: t,
    'easy_ease': bezier(1 / 3, 0, 2 / 3, 1),       # AE Easy Ease (tốc độ 0, influence 33,33 % hai đầu)
    'ease_in': bezier(1 / 3, 0, 1, 1),             # AE Easy Ease In ở keyframe sau = tăng tốc từ đứng
    'ease_out': bezier(0, 0, 2 / 3, 1),            # rời keyframe nhanh rồi chậm dần
    'css_ease': bezier(0.25, 0.1, 0.25, 1),
    'day_tha': bezier(0.05, 0.7, 0.1, 1),          # đẩy rồi thả: đỉnh tốc độ ngay khung đầu, ~25 % thời gian là gần đứng
    'expo_out': bezier(0.16, 1, 0.3, 1),
    'back_out': out(back()),
    'elastic_out': elastic(1),                    # công thức Remotion vốn nảy ở cuối (không bọc out)
    'bounce_out': bounce,
    'steps4': steps(4),
    'spring_mem': spring(damping=200),             # Remotion gợi ý damping cao để bỏ nảy
    'spring_nay': spring(damping=10),              # mặc định Remotion: nảy
}


def lay(ten):
    if ten in PRESET:
        return PRESET[ten]
    if ten.startswith('bezier(') and ten.endswith(')'):
        return bezier(*[float(x) for x in ten[7:-1].split(',')])
    raise SystemExit(f'không có đường cong "{ten}". Có: {", ".join(PRESET)} hoặc bezier(x1,y1,x2,y2)')


def expo_scale(s0, s1, f):
    """Tỉ lệ zoom theo log (GSAP expoScale): tốc độ zoom cảm nhận (%/s) đi theo đúng hình dạng của f."""
    a, b = math.log(s0), math.log(s1)
    return lambda t: math.exp(a + (b - a) * f(t))


def toc_do(f, n=200):
    t = np.linspace(0, 1, n + 1)
    y = np.array([f(x) for x in t])
    return t, y, np.gradient(y, t)


# ---------- dựng thử ----------
def push(anh, ra, ease='easy_ease', tu=1.0, den=1.35, giay=2.0, fps=30, expo=False, kho=(1080, 1920)):
    """Push-in/pull-out trên ảnh tĩnh (Ken Burns) theo đường cong — để thử graph và làm B-roll từ ảnh."""
    import cv2
    img = cv2.imread(str(anh)) if not isinstance(anh, np.ndarray) else anh
    if img is None:
        raise SystemExit(f'không đọc được ảnh {anh}')
    W, H = kho
    f = lay(ease) if isinstance(ease, str) else ease
    s = expo_scale(tu, den, f) if expo else (lambda t: tu + (den - tu) * f(t))
    h, w = img.shape[:2]
    k0 = max(W / w, H / h)
    vw = cv2.VideoWriter(str(ra), cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
    n = int(round(giay * fps))
    for i in range(n):
        sc = k0 * s(i / (n - 1))
        M = np.array([[sc, 0, W / 2 - sc * w / 2], [0, sc, H / 2 - sc * h / 2]], np.float32)
        vw.write(cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
    vw.release()


def ho_so_toc(chuoi):
    """'0:1,1:1,1.2:0.25' → [(giây ra, tốc độ nguồn)]."""
    return [(float(a), float(b)) for a, b in (p.split(':') for p in chuoi.split(','))]


def ban_do_thoi_gian(diem, ease, fps, dai_ra):
    """Tốc độ v(t) đi giữa các điểm theo đường cong ease; tích phân ra giây nguồn cho từng khung ra."""
    f = lay(ease) if isinstance(ease, str) else ease
    t = np.arange(int(round(dai_ra * fps))) / fps
    v = np.empty_like(t)
    for i, x in enumerate(t):
        if x <= diem[0][0]:
            v[i] = diem[0][1]
        elif x >= diem[-1][0]:
            v[i] = diem[-1][1]
        else:
            j = max(k for k in range(len(diem) - 1) if diem[k][0] <= x)
            (a, va), (b, vb) = diem[j], diem[j + 1]
            v[i] = va + (vb - va) * f((x - a) / (b - a))
    return np.concatenate([[0], np.cumsum(v[:-1]) / fps])


def remap(video, ra, toc, ease='easy_ease', tron=True):
    """Speed ramp: khung ra i lấy giây nguồn src[i]; tron=True trộn 2 khung kề (Frame Mix) khi rơi giữa khung."""
    import cv2
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    khung = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        khung.append(fr)
    cap.release()
    if not khung:
        raise SystemExit(f'không đọc được {video}')
    dai_nguon = len(khung) / fps
    diem = ho_so_toc(toc) if isinstance(toc, str) else toc
    lo, hi = 0.0, dai_nguon * 10                  # tìm thời lượng ra sao cho dùng hết nguồn
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ban_do_thoi_gian(diem, ease, fps, mid)[-1] < dai_nguon - 1 / fps else (lo, mid)
    src = ban_do_thoi_gian(diem, ease, fps, lo) * fps
    h, w = khung[0].shape[:2]
    vw = cv2.VideoWriter(str(ra), cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
    for s in src:
        a = min(int(s), len(khung) - 1)
        b, r = min(a + 1, len(khung) - 1), s - int(s)
        vw.write(cv2.addWeighted(khung[a], 1 - r, khung[b], r, 0) if tron and r > 1e-3 else khung[a])
    vw.release()
    return src / fps


def ve(thu_muc):
    import cv2
    out_dir = Path(thu_muc)
    out_dir.mkdir(parents=True, exist_ok=True)
    W, H = 300, 220
    tiles = []
    for ten, f in PRESET.items():
        t, y, v = toc_do(f)
        img = np.full((H, W, 3), 255, np.uint8)
        lo_, hi_ = min(y.min(), 0), max(y.max(), 1)
        P = lambda a, b, l, h: (int(10 + a * (W - 20)), int(H - 30 - (b - l) / (h - l + 1e-9) * (H - 60)))
        for a, b in zip(range(len(t) - 1), range(1, len(t))):
            cv2.line(img, P(t[a], y[a], lo_, hi_), P(t[b], y[b], lo_, hi_), (200, 60, 0), 2)
            cv2.line(img, P(t[a], abs(v[a]), 0, abs(v).max()), P(t[b], abs(v[b]), 0, abs(v).max()), (0, 150, 0), 1)
        cv2.putText(img, ten, (8, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
        cv2.putText(img, 'xanh duong: gia tri  xanh la: toc do', (8, H - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 0), 1)
        tiles.append(img)
    while len(tiles) % 4:
        tiles.append(np.full((H, W, 3), 255, np.uint8))
    cv2.imwrite(str(out_dir / 'duong_cong.png'), np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]))


def main(argv=None):
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='lenh', required=True)
    a = sp.add_parser('ve'); a.add_argument('ra')
    a = sp.add_parser('push'); a.add_argument('anh'); a.add_argument('ra')
    a.add_argument('--ease', default='easy_ease'); a.add_argument('--tu', type=float, default=1.0)
    a.add_argument('--den', type=float, default=1.35); a.add_argument('--giay', type=float, default=2.0)
    a.add_argument('--fps', type=int, default=30); a.add_argument('--expo', action='store_true')
    a = sp.add_parser('remap'); a.add_argument('video'); a.add_argument('ra')
    a.add_argument('--toc', required=True); a.add_argument('--ease', default='easy_ease'); a.add_argument('--khong-tron', action='store_true')
    g = ap.parse_args(argv)
    if g.lenh == 've':
        ve(g.ra)
    elif g.lenh == 'push':
        push(g.anh, g.ra, g.ease, g.tu, g.den, g.giay, g.fps, g.expo)
    else:
        remap(g.video, g.ra, g.toc, g.ease, not g.khong_tron)


if __name__ == '__main__':
    main(sys.argv[1:])
