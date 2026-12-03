"""Máy kiểm phiếu phân tích video mẫu (studio/knowledge/mau/PHAN_TICH_MAU.md) — TC-20261203-03.

FAIL khi: thiếu lớp L01–L10; lớp không có dòng nào và không ghi "Không dùng: <lý do>"; dòng thiếu timecode,
bằng chứng, mã vai R hoặc công cụ dựng lại; L03 không dẫn số đo graph (shots.json/graph.csv); thiếu phối hợp
giữa các lớp; bài học thiếu vai R hoặc căn cứ timecode; còn ô mẫu <...>.
TC-20261203-06: thêm FAIL khi thiếu "Ngăn xếp lớp" (≥3 lớp, đủ 7 cột), "Cốt lõi" (≥3 điều), "Công thức dựng lại" (≥3 bước, đủ cột đo kiểm).
Chạy: python studio/scripts/kiem_phan_tich_mau.py <phiếu.md>   (exit 1 khi FAIL)
"""
import re, sys, pathlib

LOP = ['L%02d' % i for i in range(1, 11)]
TC = re.compile(r'\d+:\d{2}|\d+(?:[.,]\d+)?\s*(?:–|-|s\b)')
VAI = re.compile(r'\bR(?:0[1-9]|1\d|2\d)\b')
MAU = re.compile(r'<[^<>]*>')


def muc(text):
    """{tiêu đề '## ...': nội dung} (bỏ chú thích HTML)."""
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    out, cur = {}, None
    for line in text.splitlines():
        if line.startswith('## '):
            cur = line[3:].strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return out


def dong(lines):
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines if l.strip().startswith('|')]
    return [r for r in rows[2:]] if len(rows) >= 2 else []   # bỏ dòng tiêu đề + |---|


def kiem(text):
    loi, m = [], muc(text)
    if MAU.search(re.sub(r'<!--.*?-->', '', text, flags=re.S)):
        loi.append('còn ô mẫu <...> chưa điền')
    for k in LOP:
        ten = next((t for t in m if t.startswith(k)), None)
        if ten is None:
            loi.append(f'{k}: thiếu lớp')
            continue
        body = '\n'.join(m[ten])
        rows = dong(m[ten])
        kd = re.search(r'Không dùng:\s*(.{10,})', body)
        if not rows and not kd:
            loi.append(f'{k}: không có quan sát và không ghi "Không dùng: <lý do>"')
        for i, r in enumerate(rows, 1):
            if len(r) < 5:
                loi.append(f'{k} dòng {i}: thiếu cột (cần Timecode | Quan sát | Bằng chứng | Vai | Dựng lại bằng)')
                continue
            tc, qs, bc, vai, cc = r[:5]
            if not TC.search(tc):
                loi.append(f'{k} dòng {i}: thiếu timecode')
            if not qs:
                loi.append(f'{k} dòng {i}: thiếu quan sát')
            if not bc:
                loi.append(f'{k} dòng {i}: thiếu bằng chứng')
            if not VAI.search(vai):
                loi.append(f'{k} dòng {i}: thiếu mã vai R')
            if not cc:
                loi.append(f'{k} dòng {i}: thiếu công cụ dựng lại')
        if k == 'L03' and rows and not re.search(r'shots\.json|graph\.csv', body):
            loi.append('L03: chưa dẫn số đo do_graph_chuyen_dong.py (shots.json/graph.csv)')
    nx = next((t for t in m if t.startswith('Ngăn xếp')), None)    # TC-20261203-06: ngăn xếp lớp, cốt lõi, công thức
    if nx is None or len(dong(m[nx])) < 3:
        loi.append('thiếu mục "Ngăn xếp lớp" (ít nhất 3 lớp)')
    else:
        for i, r in enumerate(dong(m[nx]), 1):
            if len(r) < 7 or not all(r[:6]) or not VAI.search(r[6]):
                loi.append(f'Ngăn xếp lớp dòng {i}: cần đủ z, lớp, thời gian, mục đích, kỹ thuật + thông số, phụ thuộc, vai R')
    cl = next((t for t in m if t.startswith('Cốt lõi')), None)
    if cl is None or sum(bool(re.match(r'\s*\d+\.\s+\S', l)) for l in m[cl]) < 3:
        loi.append('thiếu mục "Cốt lõi" (ít nhất 3 điều đánh số)')
    ct = next((t for t in m if t.startswith('Công thức')), None)
    if ct is None or len(dong(m[ct])) < 3:
        loi.append('thiếu mục "Công thức dựng lại" (ít nhất 3 bước)')
    else:
        for i, r in enumerate(dong(m[ct]), 1):
            if len(r) < 5 or not all(r[:5]):
                loi.append(f'Công thức dòng {i}: cần đủ làm gì, thông số, lệnh/file kỹ thuật, đo kiểm')
    ph = next((t for t in m if t.startswith('Phối hợp')), None)
    if ph is None or not dong(m[ph]):
        loi.append('thiếu mục "Phối hợp giữa các lớp" (ít nhất 1 dòng)')
    bh = next((t for t in m if t.startswith('Bài học')), None)
    if bh is None or not dong(m[bh]):
        loi.append('thiếu mục "Bài học rút ra" (ít nhất 1 dòng)')
    else:
        for i, r in enumerate(dong(m[bh]), 1):
            if len(r) < 4 or not VAI.search(r[1]) or not TC.search(r[3]):
                loi.append(f'Bài học dòng {i}: cần vai R và căn cứ timecode')
            elif not re.search(r'\bK\d{2}\b|MỚI', r[2]):
                loi.append(f'Bài học dòng {i}: ghi mã K liên quan hoặc MỚI')
    return loi


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    loi = kiem(pathlib.Path(argv[0]).read_text(encoding='utf-8'))
    print('PASS' if not loi else 'FAIL\n- ' + '\n- '.join(loi))
    return 0 if not loi else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
