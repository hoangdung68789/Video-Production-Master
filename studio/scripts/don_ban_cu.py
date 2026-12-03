"""Giữ 2 bản sửa video gần nhất của job, dọn bản cũ theo NHAT_KY_SUA.md — TC-20261203-04 (policy OWNER-REUSE-20261203).

Chỉ đụng file ghi ở dòng "- **File:**" của các mục "## Vxx" trong NHAT_KY_SUA.md, nằm trong thư mục job, không thuộc
thư mục footage gốc. Giữ N mục mới nhất (mặc định 2). Mặc định CHỈ LIỆT KÊ; --xoa đưa file vào Thùng rác Windows
(khôi phục được) và ghi "đã dọn <ngày>" vào dòng "Trạng thái file". Nhật ký giữ nguyên: yêu cầu, cách sửa, phản hồi.

Chạy: python studio/scripts/don_ban_cu.py <thư mục job> [--giu 2] [--xoa]
"""
import argparse, ctypes, re, sys, time
from ctypes import wintypes
from pathlib import Path

BAO_VE = {'footage', 'goc', 'gốc', 'nguon', 'nguồn', 'source', 'raw', 'input'}   # thư mục footage gốc: không bao giờ dọn


def doc(nk):
    """[(tiêu đề, [file], dòng trạng thái index)] theo thứ tự trong nhật ký."""
    lines = nk.read_text(encoding='utf-8').splitlines()
    muc, cur = [], None
    for i, l in enumerate(lines):
        if re.match(r'##\s+V\d+', l):
            cur = {'ten': l[2:].strip(), 'file': [], 'tt': None}
            muc.append(cur)
        elif cur and l.startswith('- **File:**'):
            cur['file'] = [f.strip().strip('`') for f in l.split(':**', 1)[1].split(';') if f.strip()]
        elif cur and l.startswith('- **Trạng thái file:**'):
            cur['tt'] = i
    return lines, muc


def vao_thung_rac(p):
    """SHFileOperationW + FOF_ALLOWUNDO: xoá vào Thùng rác (Windows), khôi phục được."""
    class SH(ctypes.Structure):
        _fields_ = [('hwnd', wintypes.HWND), ('wFunc', wintypes.UINT), ('pFrom', wintypes.LPCWSTR),
                    ('pTo', wintypes.LPCWSTR), ('fFlags', ctypes.c_uint16), ('fAnyOperationsAborted', wintypes.BOOL),
                    ('hNameMappings', ctypes.c_void_p), ('lpszProgressTitle', wintypes.LPCWSTR)]
    op = SH(None, 3, str(p.resolve()) + '\0', None, 0x0040 | 0x0010 | 0x0004 | 0x0400, False, None, None)
    if ctypes.windll.shell32.SHFileOperationW(ctypes.byref(op)) or op.fAnyOperationsAborted:
        raise OSError(f'không đưa được vào Thùng rác: {p}')


def don(job, giu=2, xoa=False, thung_rac=vao_thung_rac):
    job = Path(job).resolve()
    nk = job / 'NHAT_KY_SUA.md'
    if not nk.is_file():
        raise SystemExit(f'không có {nk} — chưa ghi nhật ký thì không dọn (không đoán bản nào cũ)')
    lines, muc = doc(nk)
    cu = [m for m in muc[:-giu] if m['tt'] is not None and 'đã dọn' not in lines[m['tt']]] if giu > 0 else []
    ke = []
    for m in cu:
        for f in m['file']:
            p = (job / f).resolve() if not Path(f).is_absolute() else Path(f).resolve()
            if job not in p.parents or BAO_VE & {x.lower() for x in p.relative_to(job).parts[:-1]}:
                print(f'BỎ QUA (ngoài job hoặc footage gốc): {f}')
            elif p.exists():
                ke.append((m, p))
    for m, p in ke:
        print(f"{'XOÁ' if xoa else 'SẼ XOÁ'} [{m['ten']}] {p.relative_to(job)} ({p.stat().st_size / 1e6:.1f} MB)")
    if not xoa:
        print(f'{len(ke)} file của {len(cu)} bản cũ; giữ {min(giu, len(muc))} bản mới nhất. Chạy lại với --xoa khi Dũng đồng ý.')
        return ke
    for m, p in ke:
        thung_rac(p)
    for m in cu:
        lines[m['tt']] = f"- **Trạng thái file:** đã dọn {time.strftime('%Y-%m-%d')} (Thùng rác Windows)"
    nk.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'đã dọn {len(ke)} file, nhật ký cập nhật')
    return ke


def tu_kiem():
    import tempfile
    d = Path(tempfile.mkdtemp())
    (d / 'xuat').mkdir(); (d / 'footage').mkdir()
    for n in ('v1.mp4', 'v2.mp4', 'v3.mp4'): (d / 'xuat' / n).write_bytes(b'x')
    (d / 'footage' / 'goc.mp4').write_bytes(b'x')
    muc = lambda n, f: f'## V0{n} — 2026-12-0{n}\n- **Lời Dũng (nguyên văn):** sửa {n}\n- **File:** {f}\n- **Trạng thái file:** còn\n'
    (d / 'NHAT_KY_SUA.md').write_text('# Nhật ký\n' + muc(1, 'xuat/v1.mp4; footage/goc.mp4') + muc(2, 'xuat/v2.mp4') + muc(3, 'xuat/v3.mp4'), encoding='utf-8')
    assert [p.name for _, p in don(d)] == ['v1.mp4']                     # liệt kê: chỉ bản cũ, không footage gốc
    assert (d / 'xuat' / 'v1.mp4').exists()                              # mặc định không xoá
    da = []
    don(d, xoa=True, thung_rac=lambda p: (da.append(p.name), p.unlink()))
    assert da == ['v1.mp4'] and (d / 'footage' / 'goc.mp4').exists() and (d / 'xuat' / 'v2.mp4').exists()
    t = (d / 'NHAT_KY_SUA.md').read_text(encoding='utf-8')
    assert 'đã dọn' in t and 'sửa 1' in t                                 # lời Dũng vẫn còn sau khi dọn
    assert don(d, xoa=True, thung_rac=lambda p: 1 / 0) == []              # chạy lại: không còn gì để dọn
    print('tự kiểm ok')


if __name__ == '__main__':
    if sys.argv[1:] == ['--tu-kiem']:
        tu_kiem()
    else:
        ap = argparse.ArgumentParser()
        ap.add_argument('job'); ap.add_argument('--giu', type=int, default=2); ap.add_argument('--xoa', action='store_true')
        a = ap.parse_args()
        don(a.job, a.giu, a.xoa)
