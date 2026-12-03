"""Bóc thông số chữ từ 1 khung mẫu (TC-20261203-06): màu chữ/nền, tương phản, cỡ, độ đậm, quầng sáng/bóng, viền,
và dò font gần nhất trong font có trên máy.

Chạy: python studio/scripts/boc_chu.py <ảnh.png> --vung x,y,w,h [--chu "500"] [--top 8] [--font-dir D ...]
  --vung  hộp bao CHẶT quanh 1 dòng chữ (toạ độ ảnh gốc). Để dư ~20 px nếu muốn đo quầng sáng/bóng.
  --chu   đúng chữ trong hộp (đọc từ khung) → bật dò font. Không có thì chỉ đo màu/hình.
Kết quả là ỨNG VIÊN để kiểm bằng mắt (dựng lại đặt cạnh khung mẫu), không phải kết luận font.
Giới hạn: chữ có gradient/ảnh lấp, chữ mờ đang chuyển động, chữ chồng lên nền nhiều màu → màu/mask kém tin cậy.
"""
import argparse, glob, os, pathlib, sys
import logging
import cv2
logging.getLogger("fontTools").setLevel(logging.ERROR)  # font hỏng in cảnh báo hàng loạt
import numpy as np

FONT_DIRS = ['C:/Windows/Fonts', os.path.expandvars('%LOCALAPPDATA%/Microsoft/Windows/Fonts')]


def hex_(c):
    return '#%02X%02X%02X' % tuple(int(v) for v in c[::-1])


def lum(bgr):
    r, g, b = [((v / 255) / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4) for v in bgr[::-1]]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def tach(crop, k=3):
    """k-means màu; cụm chữ = cụm ít xuất hiện ở viền hộp nhất (viền hộp chủ yếu là nền)."""
    px = np.float32(crop.reshape(-1, 3))
    _, nhan, tam = cv2.kmeans(px, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 4, cv2.KMEANS_PP_CENTERS)
    nhan = nhan.reshape(crop.shape[:2])
    vien = np.concatenate([nhan[0], nhan[-1], nhan[:, 0], nhan[:, -1]])
    tl = [(np.mean(vien == i) + 1e-6) / (np.mean(nhan == i) + 1e-6) for i in range(k)]
    chu = int(np.argmin(tl))
    nen = int(np.bincount(vien, minlength=k).argmax())
    mask = (nhan == chu).astype(np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    return mask, tam[chu], tam[nen]


def quang(crop, mask, nen):
    """Độ sáng theo khoảng cách ra ngoài mép chữ: sáng hơn nền xa = quầng sáng (glow), tối hơn = bóng."""
    g = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY).astype(float)
    d = cv2.distanceTransform((1 - mask).astype(np.uint8), cv2.DIST_L2, 3)
    xa = g[d > d.max() * 0.7].mean() if (d > d.max() * 0.7).any() else g[mask == 0].mean()
    prof = [g[(d > r) & (d <= r + 2)].mean() - xa for r in range(0, int(min(30, d.max())), 2) if ((d > r) & (d <= r + 2)).any()]
    dai = next((i * 2 for i, v in enumerate(prof) if abs(v) < 8), len(prof) * 2)
    loai = 'không rõ' if dai <= 2 else ('quầng sáng' if np.mean(prof[:max(1, dai // 2)]) > 0 else 'bóng/viền tối')
    return {'loai': loai, 'rong_px': dai, 'ho_so': [round(v) for v in prof[:10]]}


def vien_chu(crop, mask):
    """Viền: vành 1–3 px ngoài mép khác màu cả chữ lẫn nền xa → có stroke."""
    k = np.ones((3, 3), np.uint8)
    ngoai = cv2.dilate(mask, k, iterations=3) - mask
    xa = 1 - cv2.dilate(mask, k, iterations=10)
    if not ngoai.any() or not xa.any():
        return None
    c_v, c_c, c_n = [np.median(crop[m.astype(bool)], 0) for m in (ngoai, mask, xa)]
    if np.linalg.norm(c_v - c_c) > 60 and np.linalg.norm(c_v - c_n) > 60:
        return hex_(c_v)
    return None


def hinh(mask):
    ys, xs = np.nonzero(mask)
    h = ys.max() - ys.min() + 1
    dt = cv2.distanceTransform(mask, cv2.DIST_L2, 3)
    return {'cao_px': int(h), 'net_tren_cao': round(float(2 * np.percentile(dt[mask > 0], 90) / h), 3)}


def ve_chu(font, chu, cao=64):
    from PIL import Image, ImageDraw, ImageFont
    try:
        f = ImageFont.truetype(font, 96)
        im = Image.new('L', (96 * (len(chu) + 2), 200), 0)
        ImageDraw.Draw(im).text((20, 30), chu, font=f, fill=255)
    except Exception:  # vài font trên máy hỏng bảng glyph → bỏ qua
        return None
    a = np.array(im) > 127
    if not a.any():
        return None
    ys, xs = np.nonzero(a)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.uint8)
    return cv2.resize(a, (max(1, int(a.shape[1] * cao / a.shape[0])), cao), interpolation=cv2.INTER_AREA)


def co_du_ky_tu(font, chu):
    try:
        from fontTools.ttLib import TTFont
        t = TTFont(font, fontNumber=0, lazy=True)
        cm = t.getBestCmap() or {}
        return all(ord(c) in cm for c in chu if not c.isspace())
    except Exception:
        return False


def do_font(mask, chu, dirs, top=8, cao=64):
    ys, xs = np.nonzero(mask)
    m = mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    m = cv2.resize(m, (max(1, int(m.shape[1] * cao / m.shape[0])), cao), interpolation=cv2.INTER_AREA)
    kq = []
    for f in sorted({p for d in dirs for e in ('ttf', 'otf', 'TTF', 'OTF') for p in glob.glob(f'{d}/*.{e}')}):
        if not co_du_ky_tu(f, chu):
            continue
        r = ve_chu(f, chu, cao)
        if r is None:
            continue
        ti = np.log(r.shape[1] / m.shape[1])
        rr = cv2.resize(r, (m.shape[1], cao))
        iou = np.logical_and(rr, m).sum() / max(1, np.logical_or(rr, m).sum())
        kq.append((round(float(iou - 0.5 * abs(ti)), 3), round(float(iou), 3), round(float(np.exp(ti)), 2), pathlib.Path(f).name))
    return sorted(kq, reverse=True)[:top]


def boc(anh, vung, chu=None, top=8, dirs=FONT_DIRS):
    img = cv2.imread(str(anh)) if isinstance(anh, (str, pathlib.Path)) else anh
    x, y, w, h = vung
    crop = img[y:y + h, x:x + w]
    mask, c_chu, c_nen = tach(crop)
    L1, L2 = sorted([lum(c_chu), lum(c_nen)], reverse=True)
    kq = {'mau_chu': hex_(c_chu), 'mau_nen': hex_(c_nen), 'tuong_phan_wcag': round((L1 + 0.05) / (L2 + 0.05), 2),
          'cao_khung_%': round(100 * hinh(mask)['cao_px'] / img.shape[0], 1), **hinh(mask),
          'vien': vien_chu(crop, mask), 'quang': quang(crop, mask, c_nen)}
    if chu:
        kq['font_gan_nhat'] = do_font(mask, chu, dirs, top)
    return kq


def _tu_kiem():
    """Dựng chữ biết trước (font, màu, glow) rồi bóc lại: phải ra đúng màu, có quầng sáng, font đúng nằm trong top 3."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    ung = [f for f in ['C:/Windows/Fonts/impact.ttf', 'C:/Windows/Fonts/arial.ttf', 'C:/Windows/Fonts/georgia.ttf',
                       'C:/Windows/Fonts/times.ttf', 'C:/Windows/Fonts/verdana.ttf', 'C:/Windows/Fonts/comic.ttf'] if os.path.exists(f)]
    assert len(ung) >= 4, 'thiếu font hệ thống để tự kiểm'
    d = pathlib.Path(os.environ.get('TEMP', '.')) / 'boc_chu_tu_kiem'; d.mkdir(exist_ok=True)
    for f in ung:
        (d / pathlib.Path(f).name).write_bytes(pathlib.Path(f).read_bytes())
    nen = Image.new('RGB', (600, 300), (25, 30, 28))
    lop = Image.new('RGBA', (600, 300), (0, 0, 0, 0))
    ImageDraw.Draw(lop).text((60, 60), '500', font=ImageFont.truetype(ung[0], 150), fill=(60, 240, 160, 255))
    quang_ = lop.filter(ImageFilter.GaussianBlur(10))
    nen.paste(quang_, (0, 0), quang_); nen.paste(lop, (0, 0), lop)
    img = cv2.cvtColor(np.array(nen), cv2.COLOR_RGB2BGR)
    ys, xs = np.nonzero(np.array(lop)[:, :, 3] > 0)
    kq = boc(img, (xs.min() - 25, ys.min() - 25, xs.max() - xs.min() + 50, ys.max() - ys.min() + 50), '500', 3, [str(d)])
    c = np.array([int(kq['mau_chu'][i:i + 2], 16) for i in (1, 3, 5)])
    assert np.abs(c - [60, 240, 160]).max() < 25, kq
    assert kq['quang']['loai'] == 'quầng sáng', kq
    assert 'impact.ttf' in [f[-1] for f in kq['font_gan_nhat']], kq
    print('tự kiểm ok', kq['mau_chu'], kq['quang'], kq['font_gan_nhat'][0])


if __name__ == '__main__':
    if sys.argv[1:] == ['--tu-kiem']:
        _tu_kiem(); sys.exit()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('anh'); ap.add_argument('--vung', required=True); ap.add_argument('--chu'); ap.add_argument('--top', type=int, default=8)
    ap.add_argument('--font-dir', nargs='*', default=FONT_DIRS)
    a = ap.parse_args()
    import json
    print(json.dumps(boc(a.anh, [int(v) for v in a.vung.split(',')], a.chu, a.top, a.font_dir), ensure_ascii=False, indent=1))
