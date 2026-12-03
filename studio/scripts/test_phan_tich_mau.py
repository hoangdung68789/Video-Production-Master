"""Test đo graph chuyển động + máy kiểm phiếu phân tích mẫu (TC-20261203-03).
Chạy: python -m unittest studio/scripts/test_phan_tich_mau.py  (từ gốc dự án)"""
import pathlib, sys, tempfile, unittest
import cv2
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import do_graph_chuyen_dong as g

FPS, W, H = 30, 320, 180


def nen(seed, lo, hi):
    r = np.random.default_rng(seed).random((H * 3, W * 6)).astype(np.float32)
    r = cv2.GaussianBlur(r, (0, 0), 3)
    r = (r - r.min()) / (r.max() - r.min())
    return (lo + r * (hi - lo)).astype(np.uint8)


def video(path):
    """3 shot nhân tạo, biết trước đường cong: easy ease, đều, speed ramp."""
    vw = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*'mp4v'), FPS, (W, H))
    shots = [(nen(1, 20, 235), lambda u: 3 * u * u - 2 * u ** 3),          # chậm-nhanh-chậm
             (nen(2, 0, 90), lambda u: u),                                   # đều
             (nen(3, 160, 255), lambda u: u + 0.12 * np.sin(2 * np.pi * u))]  # nhanh-chậm-nhanh
    for img, f in shots:
        for k in range(60):
            x = int(round(f(k / 59) * 700))
            vw.write(cv2.cvtColor(img[H:2 * H, x:x + W], cv2.COLOR_GRAY2BGR))
    vw.release()


class TestGraph(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = pathlib.Path(tempfile.mkdtemp())
        video(cls.tmp / 'mau.mp4')
        cls.shots = g.main([str(cls.tmp / 'mau.mp4'), '--out', str(cls.tmp / 'out')])

    def test_cat_dung_3_shot(self):
        self.assertEqual(len(self.shots), 3)
        self.assertAlmostEqual(self.shots[1]['tu'], 2.0, delta=0.05)
        self.assertAlmostEqual(self.shots[2]['tu'], 4.0, delta=0.05)

    def test_nhan_duong_cong(self):
        self.assertEqual([s['nhan_toc_do'] for s in self.shots], ['cham_nhanh_cham', 'deu', 'nhanh_cham_nhanh'])

    def test_toc_do_deu_dung_so(self):
        # 700 px / 59 khung trên khung rộng 320 → 700/59/320*100*30 ≈ 111 %w/s
        self.assertAlmostEqual(self.shots[1]['toc_do_tb'], 700 / 59 / W * 100 * FPS, delta=8)

    def test_file_dau_ra(self):
        for f in ('graph.csv', 'shots.json', 'graph.png'):
            self.assertTrue((self.tmp / 'out' / f).stat().st_size > 0, f)

    def test_zoom_in_easy_ease(self):
        img, path = nen(4, 20, 235), self.tmp / 'zoom.mp4'
        vw = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*'mp4v'), FPS, (W, H))
        cy, cx = img.shape[0] // 2, img.shape[1] // 2
        for k in range(60):
            u = k / 59
            s = 1 + 0.4 * (3 * u * u - 2 * u ** 3)          # phóng 1,0 → 1,4, chậm-nhanh-chậm
            hw, hh = int(W / s / 2), int(H / s / 2)
            vw.write(cv2.cvtColor(cv2.resize(img[cy - hh:cy + hh, cx - hw:cx + hw], (W, H)), cv2.COLOR_GRAY2BGR))
        vw.release()
        s = g.main([str(path), '--out', str(self.tmp / 'oz')])
        self.assertEqual(len(s), 1)
        self.assertEqual(s[0]['nhan_zoom'], 'cham_nhanh_cham')
        self.assertGreater(s[0]['zoom_tb'], 5)
        self.assertLess(s[0]['toc_do_tb'], 5)

    def test_dung_yen(self):
        self.assertEqual(g.nhan(np.zeros(30)), 'dung_yen')
        self.assertEqual(g.nhan(np.ones(3)), 'qua_ngan')


import kiem_phan_tich_mau as kp
MAU_PHIEU = pathlib.Path(__file__).parents[1] / 'knowledge' / 'mau' / 'PHAN_TICH_MAU.md'


def phieu_du():
    lop = []
    for i in range(1, 11):
        bc = 'mau/shots.json + graph.png' if i == 3 else f'khung/{i}.2s.png'
        lop.append(f'## L{i:02d} Lớp {i}\n| Timecode | Quan sát | Bằng chứng | Vai | Dựng lại bằng |\n|---|---|---|---|---|\n'
                   f'| {i}.2 s | quan sát thật | {bc} | R09 | Remotion |\n')
    lop[4] = '## L05 Effects\nKhông dùng: không có hiệu ứng nào, soát 3 khung 1 s, 5 s, 9 s\n'
    lop.append('## Ngăn xếp lớp\n| z | Lớp | Thời gian | Mục đích | Kỹ thuật | Phụ thuộc | Vai |\n|---|---|---|---|---|---|---|\n'
               + ''.join(f'| {z} | lớp {z} | 0–2 s | giữ mắt | blur 0,25 s | lời | R14 |\n' for z in (3, 2, 1)))
    lop.append('## Cốt lõi\n1. cắt mỗi beat\n2. đẩy rồi thả\n3. chữ theo từ\n')
    lop.append('## Công thức dựng lại\n| Bước | Làm gì | Thông số | Lệnh | Đo |\n|---|---|---|---|---|\n'
               + ''.join(f'| {b} | việc {b} | 0,1 s | cutting-rhythm.md | shot ≈ 0,8 s |\n' for b in (1, 2, 3)))
    return ('**Video:** mau.mp4\n' + '\n'.join(lop) +
            '## Phối hợp giữa các lớp\n| Timecode | Các lớp | Quan sát | Bằng chứng |\n|---|---|---|---|\n| 4.2 s | L03 + L08 | x | y |\n'
            '## Bài học rút ra\n| Bài học | Vai | K | Căn cứ |\n|---|---|---|---|\n| chữ hiện ở đỉnh graph | R09 | MỚI | 4.2 s |\n')


class TestKiemPhieu(unittest.TestCase):
    def test_phieu_mau_chua_dien_fail(self):
        loi = kp.kiem(MAU_PHIEU.read_text(encoding='utf-8'))
        self.assertTrue(any('ô mẫu' in l for l in loi))

    def test_phieu_du_pass(self):
        self.assertEqual(kp.kiem(phieu_du()), [])

    def test_thieu_lop_va_bang_chung_graph(self):
        t = phieu_du().replace('mau/shots.json + graph.png', 'nhìn thấy').replace('## L07', '## X07')
        loi = kp.kiem(t)
        self.assertIn('L07: thiếu lớp', loi)
        self.assertTrue(any(l.startswith('L03: chưa dẫn số đo') for l in loi))

    def test_thieu_vai_timecode(self):
        loi = kp.kiem(phieu_du().replace('| 2.2 s | quan sát thật | khung/2.2s.png | R09 |', '| đầu video | quan sát thật | khung/2.2s.png | dựng |'))
        self.assertIn('L02 dòng 1: thiếu timecode', loi)
        self.assertIn('L02 dòng 1: thiếu mã vai R', loi)

    def test_thieu_ngan_xep_cot_loi_cong_thuc(self):
        t = phieu_du().replace('| 1 | lớp 1 | 0–2 s | giữ mắt | blur 0,25 s | lời | R14 |', '| 1 | lớp 1 | 0–2 s |  | blur 0,25 s | lời | R14 |')
        t = t.replace('3. chữ theo từ\n', '').replace('| 3 | việc 3 | 0,1 s | cutting-rhythm.md | shot ≈ 0,8 s |\n', '')
        loi = kp.kiem(t)
        self.assertTrue(any(l.startswith('Ngăn xếp lớp dòng 3') for l in loi), loi)
        self.assertIn('thiếu mục "Cốt lõi" (ít nhất 3 điều đánh số)', loi)
        self.assertIn('thiếu mục "Công thức dựng lại" (ít nhất 3 bước)', loi)


if __name__ == '__main__':
    unittest.main()
