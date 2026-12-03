"""Kiểm bắt buộc MỌI VAI trước khi gửi Dũng (lệnh /luat-bat-buoc, Dũng chốt 28/11/2026).

Đầu vào: vai_tro.json (đặc tả từng cảnh: màu, chữ, phụ đề, SFX, nhạc, chuyển cảnh, lời, che mờ).
Đầu ra:  kiem_vai_tro.json cạnh đặc tả — ket_qua PASS / CHO_DUYET / FAIL. Hook `hook_luat.py chan` chặn gửi khi chưa PASS.
Nguồn luật: shared-skills/hoang-dung-bds-video-doc/SKILL.md mục 2–4 (nguyên văn ở `phan/`) + Preference OWNER (`notebook.py prefs`). Mã luật ghi cạnh từng lỗi.

Chạy:  python studio/scripts/kiem_vai_tro.py <thư mục hoặc vai_tro.json>
       python studio/scripts/kiem_vai_tro.py --tu-kiem
"""
import hashlib, json, re, sys, time
from pathlib import Path

FD = Path(r'C:\Users\Admin\Downloads\Tài nguyên edit\Fonts')
CAM_MAU = {'#2EE6C5': 'ở job G05 Dũng không thích xanh ngọc — chỉ nhắc, không khoá (Dũng chốt 03/12/2026, TC-20261203-04)'}
VAI_TRUNG_TINH = {'giong_chinh', 'nhan', 'muc'}  # vai màu không mang cảm xúc riêng
VAI_FONT = {'so', 'ke', 'thi_tham', 'cam_xuc', 'nhan', 'phu_de'}  # skill mục 3a
CHUYEN_CAM = {'chop_trang', 'rung'}  # skill mục 4
SFX_HOI_HOP = ('riser', 'hồi hộp', 'hoi hop', 'tension')


def _font(file):
    from fontTools.ttLib import TTFont
    p = FD / file
    if not p.exists(): return None, None
    f = TTFont(str(p), fontNumber=0, lazy=True)
    return (f['name'].getDebugName(16) or f['name'].getDebugName(1)), set(f.getBestCmap())


def _sang(anh, y_pct):  # trung vị độ sáng dải ±25 px quanh dòng chữ, x 6–94 % (chữ chiếm ít, trung vị ra nền)
    from PIL import Image
    import numpy as np
    g = np.asarray(Image.open(anh).convert('L')); h, w = g.shape; y = int(y_pct / 100 * h)
    return float(np.median(g[max(0, y - 25):y + 25, int(w * .06):int(w * .94)]))


def kiem(spec, goc=Path('.')):
    loi, cho, nho = [], [], []  # nho: lời nhắc, không đổi kết quả
    def F(ma, s): loi.append(f'[{ma}] {s}')
    loai = spec.get('loai', 'khung')

    # ---- MÀU (mục 3 + MEMORY) ----
    tong = {t['hex'].upper(): t for t in spec.get('mau', {}).get('tong', [])}
    for h, t in tong.items():
        if h in CAM_MAU: nho.append(f'[MAU1] {h}: {CAM_MAU[h]}')
        if not (t.get('vai') and t.get('nguon')): F('MAU3', f'{h} thiếu vai hoặc nguồn đo')
        if t.get('vai') not in VAI_TRUNG_TINH and not t.get('cam_xuc'): F('MAU3', f'{h} vai {t.get("vai")} chưa gán cảm xúc')
        if t.get('vai') == 'nhan_job' and not t.get('dung_duyet'): cho.append(f'[MAU5] màu nhấn {h} chờ Dũng duyệt')
        if t.get('vai') not in VAI_TRUNG_TINH | {'nhan_job'} and not re.search(r'\d', t.get('nguon', '')):
            F('MAU6', f'{h}: nguồn "{t.get("nguon")}" không có số đo — sợi màu phải đo từ cảnh (K16)')
    if sum(t.get('vai') != 'muc' for t in tong.values()) > 3: F('MAU2', 'quá 3 tông chữ (chưa tính màu mực)')

    # ---- FONT (mục 3a) ----
    fonts, ho = {}, set()
    for fo in spec.get('font', []):
        if fo.get('vai') not in VAI_FONT: F('CHU2', f'{fo.get("file")} vai "{fo.get("vai")}" không thuộc {sorted(VAI_FONT)}')
        fam, cmap = _font(fo['file'])
        if fam is None: F('CHU8', f'không thấy font {fo["file"]}'); continue
        ho.add(fam); fonts[fo['file']] = (fo.get('vai'), cmap)
        if 'script' in fo['file'].lower() and fo.get('vai') != 'cam_xuc': F('CHU2', f'{fo["file"]} là script, chỉ được vai cam_xuc')
    if len(ho) > 4: F('CHU1', f'{len(ho)} họ font > 4: {sorted(ho)}')

    canh = spec.get('canh', [])
    sig, cx_co_chu, so_nhan = set(), set(), 0
    for c in canh:
        cid, cx, dai = c.get('id', '?'), c.get('cam_xuc'), c.get('t1', 0) - c.get('t0', 0)
        if not cx: F('CAM1', f'cảnh {cid} chưa ghi cảm xúc — mọi vai phải phục vụ 1 cảm xúc')
        so_nhan += bool(c.get('nhan_manh'))
        anh = goc / c['anh'] if c.get('anh') else None
        if anh and not anh.exists(): F('KHUNG2', f'cảnh {cid}: không thấy ảnh {c["anh"]}'); anh = None
        mau_canh, trang_tri = set(), 0
        for ch in c.get('chu', []):
            tx, h = ch.get('text', ''), ch.get('mau', '').upper()
            if h not in tong: F('MAU3', f'cảnh {cid} "{tx}": màu {h} không có trong bảng tông'); continue
            t = tong[h]
            if t.get('vai') not in VAI_TRUNG_TINH:
                mau_canh.add(h)
                if cx and cx not in t.get('cam_xuc', []): F('MAU4', f'cảnh {cid} ({cx}) "{tx}" dùng {h} — tông này cho {t.get("cam_xuc") or "chưa gán cảm xúc"}, không khớp cảm xúc cảnh')
            vai_f, cmap = fonts.get(ch.get('font'), (None, None))
            if vai_f is None: F('CHU2', f'cảnh {cid} "{tx}": font {ch.get("font")} chưa khai vai'); continue
            thieu = {k for k in tx if k.strip() and ord(k) not in cmap}
            if thieu: F('CHU8', f'cảnh {cid} "{tx}": font {ch["font"]} thiếu glyph {"".join(sorted(thieu))}')
            if vai_f == 'cam_xuc' and len(tx.split()) > 1: F('CHU3', f'cảnh {cid}: script "{tx}" > 1 từ')
            y = ch.get('y_pct')
            gioi = (47, 66) if vai_f == 'phu_de' else (14, 65)
            if y is None or not gioi[0] <= y <= gioi[1]: F('CHU4', f'cảnh {cid} "{tx}" y={y}% ngoài dải {gioi}')
            sang = _sang(anh, y) if anh and y is not None else None
            if sang is not None and sang >= 150 and ch.get('xu_ly') not in ('vien_kinh_toi', 'lop_toi_thich_ung'):
                if vai_f == 'nhan' or 'light' in ch['font'].lower():
                    F('CHU5', f'cảnh {cid} nhãn "{tx}" trên nền sáng (đo {sang:.0f}/255) chưa có viên kính tối (mục 3c)')
            if 'light' in ch['font'].lower() and sang is not None and sang >= 150: F('CHU5', f'cảnh {cid}: nét Light trên nền sáng bị cấm')
            if ch.get('t_hien') is not None and ch.get('t_loi') is not None and ch['t_hien'] < ch['t_loi']:
                F('CHU6', f'cảnh {cid} "{tx}" hiện {ch["t_hien"]} s sớm hơn lời {ch["t_loi"]} s')
            trang_tri += len(ch.get('trang_tri', []))
        if trang_tri > 1: F('CHU7', f'cảnh {cid}: {trang_tri} trang trí > 1')
        hops = [(ch['text'], ch['hop']) for ch in c.get('chu', []) if ch.get('hop')]
        for i, (a, p) in enumerate(hops):  # CHU9: chữ/viên chạm nhau (mắt soát bắt 29/11: dấu hỏi "TỶ" đè viên nhãn)
            for b, q in hops[i + 1:]:
                if p[0] < q[2] and q[0] < p[2] and p[1] < q[3] + 8 and q[1] < p[3] + 8: F('CHU9', f'cảnh {cid}: "{a}" chạm "{b}" (cách < 8 px)')
        if c.get('chu'): sig.add(frozenset(mau_canh)); cx_co_chu.add(cx)

        pd = c.get('phu_de')
        if pd:
            if pd.get('cum_nhan') and not pd.get('kieu_nhan'): F('PD1', f'cảnh {cid}: cụm nhấn phụ đề chưa có kiểu (phụ đề cũng là typography)')
            if c.get('nhan_manh') and not pd.get('cum_nhan'): F('PD1', f'cảnh {cid} là khoảnh khắc nhấn nhưng phụ đề không có cụm nhấn')
            if len(pd.get('cum_nhan', []) if isinstance(pd.get('cum_nhan'), list) else [1] * bool(pd.get('cum_nhan'))) > 1: F('PD2', f'cảnh {cid}: > 1 cụm nhấn mỗi dòng')

        # ---- ICON + PHỐI HỢP VAI (mục 3d, HO_SO_KIEN_THUC K19, K21) ----
        for ic in c.get('icon', []):
            if not ic.get('minh_hoa'): F('ICON1', f'cảnh {cid}: icon {ic.get("hinh")} không ghi từ nó minh hoạ')
            if ic.get('mau', '').upper() not in tong: F('ICON1', f'cảnh {cid}: icon {ic.get("hinh")} màu {ic.get("mau")} không thuộc bảng tông (phải cùng hệ màu chữ)')
            if ic.get('t_hien') is not None and ic.get('t_loi') is not None and ic['t_hien'] < ic['t_loi']:
                F('ICON1', f'cảnh {cid}: icon {ic.get("hinh")} hiện trước lời')
        if c.get('nhan_manh') and bool(c.get('chu')) + bool(c.get('icon')) + bool(c.get('sfx')) < 2:
            F('NHAN1', f'cảnh {cid} là khoảnh khắc nhấn nhưng chỉ có 1 vai — cần ≥2 trong chữ to, icon, SFX (K21)')

        # ---- SFX (mục 3b) ----
        for s in c.get('sfx', []):
            ten = (s.get('file', '') + ' ' + s.get('loai', '')).lower()
            if any(k in ten for k in SFX_HOI_HOP) and s.get('t', 0) > 3: F('SFX1', f'cảnh {cid}: {s.get("file")} ở {s.get("t")} s — riser/hồi hộp chỉ ở mở đầu')
            if not (s.get('ly_do') and s.get('gan_voi')): F('SFX2', f'cảnh {cid}: {s.get("file")} thiếu lý do cảm xúc hoặc vai gắn kèm')
            if s.get('dinh_s') is None: F('SFX3', f'cảnh {cid}: {s.get("file")} chưa đo đỉnh file (đặt đỉnh trùng mốc hình)')
        # ---- CẮT / CHUYỂN ĐỘNG (mục 2, 4) ----
        if c.get('chuyen_canh') in CHUYEN_CAM: F('CUT1', f'cảnh {cid}: chuyển cảnh {c["chuyen_canh"]} bị cấm')
        if dai > 5 and c.get('chuyen_dong', 'tinh') == 'tinh': F('CUT2', f'cảnh {cid}: khung tĩnh {dai:.1f} s > 5 s, cần push-in/cắt cận')

    if len(cx_co_chu) >= 2 and len(sig) == 1: F('MAU4', f'màu khoá cứng: mọi cảnh có chữ dùng cùng bộ {sorted(next(iter(sig)))} dù {len(cx_co_chu)} cảm xúc khác nhau')
    if canh and so_nhan > len(canh) / 2: F('CAM2', f'{so_nhan}/{len(canh)} cảnh nhấn mạnh — chỉ nhấn ở khoảnh khắc nổi bật')
    hieu_ung = {c.get('chuyen_canh') for c in canh} - {None, 'cat'}
    if len(hieu_ung) > 1: F('CUT1', f'> 1 kiểu chuyển cảnh: {sorted(hieu_ung)}')

    # ---- NHẠC, LỜI, CHE MỜ, KHUNG ----
    n = spec.get('nhac')
    if not n or not n.get('file'): F('NHAC1', 'chưa có nhạc nền')
    elif not n.get('ducking'): F('NHAC1', 'nhạc chưa nhường lời (ducking)')
    l = spec.get('loi', {})
    if l.get('cau_dau', '').strip().lower().startswith('và'): F('LOI1', 'mở đầu bằng "Và"')
    thieu = set(l.get('y_goc', [])) - set(l.get('y_dung', [])) - set(l.get('y_bo', {}))
    if thieu: F('LOI2', f'thiếu ý so với lời gốc: {sorted(thieu)}')
    for m in spec.get('che_mo', []):
        if not m.get('da_che'): F('CHE1', f'{m.get("clip")}: {m.get("vung")} chưa che mờ')
    if loai == 'khung' and not spec.get('sau_dung'): F('KHUNG1', 'khung mẫu phải là khung "sau khi dựng"')
    # ---- XUẤT (R24, K34: thông số tải lên chính thức YouTube; 'xuat' = số đo ffprobe của file thật) ----
    x = spec.get('xuat')
    if loai == 'master' and not x: F('XUAT1', 'master chưa có số đo ffprobe (xuat)')
    if x:
        for k, dung in (('vcodec', 'h264'), ('pix_fmt', 'yuv420p'), ('acodec', 'aac'), ('sample_rate', 48000)):
            if x.get(k) != dung: F('XUAT1', f'xuất {k}={x.get(k)}, cần {dung} (K34)')
        if x.get('color_primaries') not in (None, 'bt709'): F('XUAT1', f'không gian màu {x["color_primaries"]}, cần bt709 (K34)')
    if spec.get('sua'):
        s = spec['sua']
        if not s.get('da_hoi_dung'): F('SUA1', 'chưa liệt kê thay đổi và hỏi Dũng trước khi sửa')
        # SUA4 (K36, Dũng 29/11): hỏi sửa gì + sửa thế nào → khung cũ cạnh khung mới → Dũng duyệt → mới sao lưu và thực thi
        if s.get('dung_duyet'):
            if not s.get('sao_luu') or not (goc / s['sao_luu']).exists(): F('SUA2', 'chưa sao lưu bản cũ')
        elif s.get('sao_luu') or loai != 'khung': F('SUA4', 'Dũng chưa duyệt đề xuất sửa — chưa được sao lưu hay dựng preview/master')
        else: cho.append('[SUA4] đề xuất sửa chờ Dũng duyệt')
        for d in s.get('thay_doi', []):
            if not d.get('gop_y'): F('SUA3', f'thay đổi "{d.get("mo_ta")}" không gắn góp ý nào của Dũng')
            if not (d.get('sua_gi') and d.get('sua_the_nao')): F('SUA4', f'thay đổi "{d.get("mo_ta")}" chưa ghi rõ sửa gì và sửa thế nào')
            for k in ('khung_cu', 'khung_moi'):
                if not d.get(k) or not (goc / d[k]).exists(): F('SUA4', f'thay đổi "{d.get("mo_ta")}" thiếu ảnh {k} (khung cũ phải đặt cạnh khung mới)')

    # ---- DÙNG LẠI (policy OWNER-REUSE-20261203 G, TC-20261203-04): dẫn file job khác phải có lời Dũng + điểm yếu + phương án mới ----
    job = _job(goc)
    khac = sorted({m.group(1) for s in _chuoi(spec) for m in [re.search(r'studio[\\/]+projects[\\/]+([^\\/]+)[\\/]', s)] if m and m.group(1) != job})
    dl = spec.get('dung_lai', [])
    for d in dl:
        thieu = [k for k in ('loi_dung', 'diem_yeu', 'phuong_an_moi') if not d.get(k)]
        if thieu: F('DUNGLAI1', f'dùng lại "{d.get("nguon")}" thiếu {", ".join(thieu)}')
    for j in khac:
        if not any(j in str(d.get('nguon', '')) for d in dl):
            F('DUNGLAI1', f'dẫn file của job "{j}" nhưng không có mục dung_lai (lời Dũng chỉ định, điểm yếu, phương án mới)')

    kq = 'FAIL' if loi else ('CHO_DUYET' if cho else 'PASS')
    if kq == 'CHO_DUYET' and loai != 'khung': kq = 'FAIL'; loi += cho  # preview/master không được còn việc chờ duyệt
    return {'ket_qua': kq, 'loi': loi, 'cho_duyet': cho, 'nhac_nho': nho}


def _chuoi(o):
    """Mọi chuỗi trong đặc tả (trừ mục dung_lai) để tìm đường dẫn job khác."""
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k != 'dung_lai': yield from _chuoi(v)
    elif isinstance(o, list):
        for v in o: yield from _chuoi(v)


def _job(goc):
    parts = Path(goc).resolve().parts
    low = [x.lower() for x in parts]
    for i in range(len(low) - 2):
        if low[i] == 'studio' and low[i + 1] == 'projects': return parts[i + 2]
    return None


def chay(p):
    p = Path(p); sp = p / 'vai_tro.json' if p.is_dir() else p
    raw = sp.read_bytes(); r = kiem(json.loads(raw), sp.parent)
    r.update(dac_ta=str(sp), sha256=hashlib.sha256(raw).hexdigest(), luc=time.strftime('%Y-%m-%d %H:%M:%S'))
    (sp.parent / 'kiem_vai_tro.json').write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding='utf-8')
    print(r['ket_qua'], f'— {len(r["loi"])} lỗi, {len(r["cho_duyet"])} chờ duyệt')
    for s in r['loi'] + r['cho_duyet']: print(' ', s)
    for s in r['nhac_nho']: print('  nhắc:', s)
    return r['ket_qua']


def tu_kiem():
    tot = {'loai': 'khung', 'sau_dung': True,
           'mau': {'tong': [{'hex': '#F7F2E8', 'vai': 'giong_chinh', 'nguon': 'ngà'},
                            {'hex': '#ECC896', 'vai': 'tong_hai', 'cam_xuc': ['tiền'], 'nguon': 'trung vị đèn 228,188,145'},
                            {'hex': '#9DB4C8', 'vai': 'tong_hai', 'cam_xuc': ['yên tâm'], 'nguon': 'trung vị trời 150,175,200'}]},
           'font': [{'file': 'Anton-Regular.ttf', 'vai': 'so'}],
           'canh': [{'id': 1, 't0': 0, 't1': 2, 'cam_xuc': 'tiền', 'chu': [{'text': '6 TỶ', 'font': 'Anton-Regular.ttf', 'mau': '#ECC896', 'y_pct': 25}]},
                    {'id': 2, 't0': 2, 't1': 4, 'cam_xuc': 'yên tâm', 'chu': [{'text': 'HẺM 8 M', 'font': 'Anton-Regular.ttf', 'mau': '#9DB4C8', 'y_pct': 25}]}],
           'nhac': {'file': 'n.mp3', 'ducking': True}}
    assert kiem(tot)['ket_qua'] == 'PASS', kiem(tot)
    xau = json.loads(json.dumps(tot)); xau['canh'][1]['chu'][0]['mau'] = '#ECC896'
    r = kiem(xau); assert r['ket_qua'] == 'FAIL' and any('[MAU4]' in s for s in r['loi']), r  # khoá 1 màu cho 2 cảm xúc
    xau = json.loads(json.dumps(tot)); xau['mau']['tong'].append({'hex': '#2ee6c5', 'vai': 'nhan_job', 'cam_xuc': ['x'], 'nguon': 'x'})
    r = kiem(xau); assert not any('[MAU1]' in s for s in r['loi']) and any('[MAU1]' in s for s in r['nhac_nho']), r  # chỉ nhắc
    xau = json.loads(json.dumps(tot)); xau['mau']['tong'][2]['hex'] = '#2EE6C5'; xau['canh'][1]['chu'][0]['mau'] = '#2EE6C5'
    r = kiem(xau); assert r['ket_qua'] == 'PASS' and r['nhac_nho'], r  # xanh ngọc có số đo + cảm xúc: nhắc, không chặn
    xau = json.loads(json.dumps(tot)); xau['canh'][0]['sfx'] = [{'file': 'Riser.mp3', 't': 16, 'ly_do': 'x', 'gan_voi': 'x', 'dinh_s': 1.4}]
    assert any('[SFX1]' in s for s in kiem(xau)['loi'])
    xau = json.loads(json.dumps(tot)); xau['canh'][0]['t1'] = 9
    assert any('[CUT2]' in s for s in kiem(xau)['loi'])
    xau = json.loads(json.dumps(tot)); xau['che_mo'] = [{'clip': '0029', 'vung': 'biển', 'da_che': False}]
    assert any('[CHE1]' in s for s in kiem(xau)['loi'])
    xau = json.loads(json.dumps(tot)); xau['loai'] = 'preview'; xau['mau']['tong'][1]['vai'] = 'nhan_job'
    assert kiem(xau)['ket_qua'] == 'FAIL'  # preview còn màu chờ duyệt → không gửi
    xau = json.loads(json.dumps(tot)); xau['canh'][0]['chu'] = [dict(xau['canh'][0]['chu'][0], hop=[300, 350, 780, 600]), dict(xau['canh'][0]['chu'][0], text='CHỈ HƠN', hop=[400, 270, 680, 360])]
    assert any('[CHU9]' in s for s in kiem(xau)['loi'])
    xau = json.loads(json.dumps(tot)); xau['mau']['tong'][1]['nguon'] = 'đo footage'
    assert any('[MAU6]' in s for s in kiem(xau)['loi'])  # màu không có số đo
    xau = json.loads(json.dumps(tot)); xau['canh'][0]['icon'] = [{'hinh': 'ống nghe', 'mau': '#FF0000'}]
    assert sum('[ICON1]' in s for s in kiem(xau)['loi']) == 2  # thiếu từ minh hoạ + màu ngoài hệ
    tot2 = json.loads(json.dumps(tot)); tot2['canh'][0]['nhan_manh'] = True
    tot2['canh'][0]['icon'] = [{'hinh': 'ống nghe', 'minh_hoa': 'gọi', 'mau': '#ECC896', 't_hien': 1, 't_loi': 1}]
    assert kiem(tot2)['ket_qua'] == 'PASS', kiem(tot2)  # chữ + icon = 2 vai
    xau = json.loads(json.dumps(tot)); xau['canh'][0]['nhan_manh'] = True
    assert any('[NHAN1]' in s for s in kiem(xau)['loi'])  # nhấn mà chỉ có chữ
    xau = json.loads(json.dumps(tot)); xau['loai'] = 'master'
    assert any('[XUAT1]' in s for s in kiem(xau)['loi'])  # master thiếu số đo xuất
    xau['xuat'] = {'vcodec': 'h264', 'pix_fmt': 'yuv420p', 'acodec': 'aac', 'sample_rate': 44100}
    assert sum('[XUAT1]' in s for s in kiem(xau)['loi']) == 1  # sai đúng 1 chỗ: 44,1 kHz
    xau['xuat']['sample_rate'] = 48000
    assert not any('[XUAT1]' in s for s in kiem(xau)['loi'])
    # SUA4: đề xuất sửa (khung) chưa duyệt → CHO_DUYET; sao lưu/preview trước duyệt → FAIL; thiếu sửa gì/khung cũ-mới → FAIL
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        g = Path(td); (g / 'cu.jpg').write_bytes(b'x'); (g / 'moi.jpg').write_bytes(b'x'); (g / 'bk').mkdir()
        tx = {'mo_ta': 'đổi màu', 'gop_y': 'Dũng 29/11', 'sua_gi': 'màu chữ cảnh 06', 'sua_the_nao': 'xanh trời → champagne', 'khung_cu': 'cu.jpg', 'khung_moi': 'moi.jpg'}
        de = json.loads(json.dumps(tot)); de['sua'] = {'da_hoi_dung': True, 'thay_doi': [tx]}
        r = kiem(de, g); assert r['ket_qua'] == 'CHO_DUYET' and any('[SUA4]' in s for s in r['cho_duyet']), r
        xau = json.loads(json.dumps(de)); xau['sua']['sao_luu'] = 'bk'
        assert any('[SUA4]' in s for s in kiem(xau, g)['loi'])  # sao lưu trước khi duyệt
        xau = json.loads(json.dumps(de)); xau['loai'] = 'preview'
        assert any('[SUA4]' in s for s in kiem(xau, g)['loi'])  # dựng preview trước khi duyệt
        xau = json.loads(json.dumps(de)); del xau['sua']['thay_doi'][0]['khung_cu']; del xau['sua']['thay_doi'][0]['sua_the_nao']
        assert sum('[SUA4]' in s for s in kiem(xau, g)['loi']) == 2
        ok = json.loads(json.dumps(de)); ok['sua'].update(dung_duyet=True, sao_luu='bk')
        assert kiem(ok, g)['ket_qua'] == 'PASS', kiem(ok, g)
        ok['sua']['sao_luu'] = 'khong_co'; assert any('[SUA2]' in s for s in kiem(ok, g)['loi'])  # đã duyệt mà chưa sao lưu
    # DUNGLAI1 (policy OWNER-REUSE-20261203): dẫn file job khác không có lời Dũng → FAIL; có đủ 3 trường → PASS; job hiện tại thì không tính
    xau = json.loads(json.dumps(tot)); xau['nhac']['file'] = r'C:\x\studio\projects\job_cu\nhac.mp3'
    assert any('[DUNGLAI1]' in s for s in kiem(xau)['loi'])
    xau['dung_lai'] = [{'nguon': 'job_cu/nhac.mp3', 'loi_dung': 'dùng lại nhạc job cũ'}]
    assert sum('[DUNGLAI1]' in s for s in kiem(xau)['loi']) == 1  # thiếu điểm yếu + phương án mới
    xau['dung_lai'][0].update(diem_yeu='nhịp chậm', phuong_an_moi='nhạc mới 120 BPM để so A/B')
    assert kiem(xau)['ket_qua'] == 'PASS', kiem(xau)
    xau = json.loads(json.dumps(tot)); xau['nhac']['file'] = 'studio/projects/job_nay/nhac.mp3'
    assert kiem(xau, Path('studio/projects/job_nay'))['ket_qua'] == 'PASS'
    print('tự kiểm ok')


if __name__ == '__main__':
    tu_kiem() if sys.argv[1:] == ['--tu-kiem'] else sys.exit(0 if chay(sys.argv[1]) in ('PASS', 'CHO_DUYET') else 1)
