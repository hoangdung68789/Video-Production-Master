"""Đo màu + âm thanh + nhịp cắt so với nhạc + trích khung cho một video mẫu (TC-20261203-06).

Chạy: python studio/scripts/do_mau_am.py <thư mục mẫu chứa video.mp4 và graph/shots.json>
Ra (trong thư mục mẫu): do_mau_am.txt, do_mau_am.json, audio.wav, khung/<giây>s.png (mỗi 1 s, 270×480),
khung/tong_quan.png (ảnh ghép mỗi 1 s có ghi giây), khung/cat_<giây>.png (cặp khung trước|sau mỗi cú cắt, tối đa 40).
Đo: k-means 5 cụm, bão hoà/sáng/tương phản TB; tempo, beat, onset mạnh (librosa); I/LRA (ffmpeg ebur128);
đỉnh năng lượng >4 kHz gấp >4× trung vị (nghi SFX); lệch cú cắt → onset mạnh gần nhất.
"""
import json, pathlib, re, subprocess, sys
import cv2
import numpy as np

KICH = (270, 480)


def khung_tai(cap, fps, t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, int(round(t * fps))))
    ok, fr = cap.read()
    return fr if ok else None


def nho(fr):
    h, w = fr.shape[:2]
    s = min(KICH[0] / w, KICH[1] / h)
    fr = cv2.resize(fr, (int(w * s), int(h * s)))
    out = np.zeros((KICH[1], KICH[0], 3), np.uint8)
    y, x = (KICH[1] - fr.shape[0]) // 2, (KICH[0] - fr.shape[1]) // 2
    out[y:y + fr.shape[0], x:x + fr.shape[1]] = fr
    return out


def mau(cap, fps, dai):
    px, hsv = [], []
    for t in np.arange(0, dai, 2.0):
        fr = khung_tai(cap, fps, t)
        if fr is None:
            continue
        fr = cv2.resize(fr, (160, 284))
        px.append(fr.reshape(-1, 3)); hsv.append(cv2.cvtColor(fr, cv2.COLOR_BGR2HSV).reshape(-1, 3))
    px = np.float32(np.vstack(px)); hsv = np.vstack(hsv)
    _, nhan, tam = cv2.kmeans(px, 5, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    tl = np.bincount(nhan.ravel(), minlength=5) / len(nhan)
    cum = sorted((('#%02X%02X%02X' % tuple(int(v) for v in c[::-1]), round(float(p), 2)) for c, p in zip(tam, tl)), key=lambda x: -x[1])
    return {'cum': cum, 'bao_hoa': round(float(hsv[:, 1].mean())), 'sang': round(float(hsv[:, 2].mean())),
            'tuong_phan': round(float(hsv[:, 2].std()))}


def am(video, wav, cats):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(video), '-vn', '-ac', '1', '-ar', '22050', str(wav)], check=False)
    if not wav.exists() or wav.stat().st_size < 10000:
        return {'co_am': False}
    import librosa
    y, sr = librosa.load(str(wav), sr=22050)
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units='time')
    env = librosa.onset.onset_strength(y=y, sr=sr)
    on = librosa.onset.onset_detect(onset_envelope=env, sr=sr, units='time')
    manh = [float(t) for t in on if env[min(len(env) - 1, librosa.time_to_frames(t, sr=sr))] > np.percentile(env, 85)]
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=256))
    e = S[librosa.fft_frequencies(sr=sr, n_fft=1024) > 4000].sum(0)
    te = librosa.frames_to_time(np.arange(len(e)), sr=sr, hop_length=256)
    med = float(np.median(e)) or 1e-9
    dinh, da = [], []
    for i in np.argsort(e)[::-1]:
        if e[i] / med < 4 or len(dinh) >= 8:
            break
        if all(abs(te[i] - d) > 0.5 for d in da):
            da.append(te[i]); dinh.append((round(float(te[i]), 2), round(float(e[i] / med), 1)))
    lech = [min((o - c for o in manh), key=abs) for c in cats] if manh and cats else []
    lech = [x for x in lech if abs(x) <= 0.3]
    # đối chứng: khoảng cách |cắt → onset mạnh| của cú cắt thật so với mốc ngẫu nhiên (onset dày thì gần là chuyện thường)
    kc = lambda ts: float(np.median([min(abs(o - c) for o in manh) for c in ts])) if manh and len(ts) else None
    kb = lambda ts: float(np.median([np.min(np.abs(beats - c)) for c in ts]))
    ngau = np.random.default_rng(0).uniform(0, len(y) / sr, 2000)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(video), '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); L = re.findall(r'LRA:\s+([\d.]+) LU', r)
    return {'co_am': True, 'tempo': round(float(np.atleast_1d(tempo)[0]), 1), 'so_beat': len(beats),
            'beat_cach': round(float(np.median(np.diff(beats))), 3) if len(beats) > 2 else None,
            'onset_manh': len(manh), 'cao_tan': sorted(dinh), 'I': float(I[-1]) if I else None, 'LRA': float(L[-1]) if L else None,
            'cat_gan_onset': len(lech), 'cat_tong': len(cats),
            'lech_cat_onset_tv': round(float(np.median(lech)), 3) if lech else None,
            'kc_that': round(kc(cats), 3) if cats else None, 'kc_ngau_nhien': round(kc(ngau), 3),
            'beat_that': round(kb(cats), 3) if cats and len(beats) else None, 'beat_ngau_nhien': round(kb(ngau), 3) if len(beats) else None,
            'lech_beat_tv': round(float(np.median([min((b - c for b in beats), key=abs) for c in cats])), 3) if cats and len(beats) else None}


def gop(shots, khe=0.2):
    """Chuỗi shot 'qua_ngan' liền nhau = 1 transition nhiều khung, không phải nhiều cú cắt.
    Trả [(bắt đầu, kết thúc, số khung)] mỗi sự kiện chuyển; số khung 1 = cắt thẳng."""
    ev = []
    for s in shots[1:]:
        if ev and s['tu'] - ev[-1][1] <= khe:
            a, _, k = ev[-1]; ev[-1] = (a, s['tu'], k + 1)
        else:
            ev.append((s['tu'], s['tu'], 1))
    return ev


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    d = pathlib.Path(argv[0]); video = d / 'video.mp4'
    shots = json.loads((d / 'graph' / 'shots.json').read_text(encoding='utf-8'))['shots']
    su_kien = gop(shots)
    cats = [a for a, b, k in su_kien]
    cap = cv2.VideoCapture(str(video)); fps = cap.get(cv2.CAP_PROP_FPS) or 30
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); dai = n / fps
    W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    kd = d / 'khung'; kd.mkdir(exist_ok=True)
    o = []
    for t in np.arange(0, dai, 1.0):
        fr = khung_tai(cap, fps, t)
        if fr is None:
            continue
        a = nho(fr); cv2.imwrite(str(kd / f'{t:05.2f}s.png'), a)
        b = a.copy(); cv2.putText(b, f'{t:.0f}s', (8, 34), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 255), 3); o.append(b)
    while len(o) % 10:
        o.append(np.zeros_like(o[0]))
    tq = np.vstack([np.hstack(o[i:i + 10]) for i in range(0, len(o), 10)])
    cv2.imwrite(str(kd / 'tong_quan.png'), cv2.resize(tq, (tq.shape[1] // 2, tq.shape[0] // 2)))
    for c in cats[:40]:
        a, b = khung_tai(cap, fps, c - 2 / fps), khung_tai(cap, fps, c + 1 / fps)
        if a is not None and b is not None:
            cv2.imwrite(str(kd / f'cat_{c:05.2f}.png'), np.hstack([nho(a), nho(b)]))
    bien = [0.0] + [x for a, b, k in su_kien for x in (a, b)] + [dai]
    dai_shot = [bien[i + 1] - bien[i] for i in range(0, len(bien), 2)]
    chuyen = [(round(a, 2), k) for a, b, k in su_kien if k > 1]
    kq = {'video': str(video), 'kich_thuoc': f'{W}x{H}', 'fps': round(fps, 3), 'dai': round(dai, 2), 'so_shot': len(dai_shot),
          'shot_tv': round(float(np.median(dai_shot)), 2), 'shot_min': round(min(dai_shot), 2), 'shot_max': round(max(dai_shot), 2),
          'cat_thang': sum(k == 1 for *_, k in su_kien), 'chuyen_nhieu_khung': chuyen, 'mau': mau(cap, fps, dai), 'am': am(video, d / 'audio.wav', cats)}
    cap.release()
    (d / 'do_mau_am.json').write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding='utf-8')
    m, a = kq['mau'], kq['am']
    dong = [f'# Số đo màu + âm thanh (do_mau_am.py)', f'{kq["kich_thuoc"]} {kq["fps"]} fps {kq["dai"]} s; {kq["so_shot"]} shot (gộp transition), trung vị {kq["shot_tv"]} s, ngắn {kq["shot_min"]}, dài {kq["shot_max"]}',
            f'cắt thẳng {kq["cat_thang"]}; transition nhiều khung {len(chuyen)}: ' + ', '.join(f'{a}s×{k}khung' for a, k in chuyen)]
    dong += [f'kmeans {c} {int(p * 100)}%' for c, p in m['cum']] + [f'bao_hoa_TB {m["bao_hoa"]} sang_TB {m["sang"]} tuong_phan {m["tuong_phan"]}']
    if a['co_am']:
        dong += [f'tempo {a["tempo"]} BPM, beat cách {a["beat_cach"]} s, {a["onset_manh"]} onset mạnh',
                 f'cắt gần onset mạnh (±0,3 s): {a["cat_gan_onset"]}/{a["cat_tong"]}, lệch trung vị {a["lech_cat_onset_tv"]} s (dương = cắt trước onset)',
                 f'khoảng cách cắt → onset mạnh: thật {a["kc_that"]} s, mốc ngẫu nhiên {a["kc_ngau_nhien"]} s (onset dày nên ít phân biệt)',
                 f'khoảng cách cắt → beat: thật {a["beat_that"]} s, ngẫu nhiên {a["beat_ngau_nhien"]} s; lệch có dấu trung vị {a["lech_beat_tv"]} s (dương = cắt trước beat)']
        dong += [f'cao_tan {t}s {x}x' for t, x in a['cao_tan']] + [f'I {a["I"]} LUFS, LRA {a["LRA"]} LU']
    else:
        dong.append('không có âm thanh')
    (d / 'do_mau_am.txt').write_text('\n'.join(dong) + '\n', encoding='utf-8')
    print('\n'.join(dong))
    return kq


def _tu_kiem():
    s = [{'tu': 0}, {'tu': 1.0}, {'tu': 2.0}, {'tu': 2.04}, {'tu': 2.08}, {'tu': 3.0}]
    assert gop(s) == [(1.0, 1.0, 1), (2.0, 2.08, 3), (3.0, 3.0, 1)], gop(s)


if __name__ == '__main__':
    _tu_kiem()
    main(sys.argv[1:])
