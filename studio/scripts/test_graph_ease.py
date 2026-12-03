"""Test thư viện đường cong: đúng toán + vòng khép kín (dựng bằng đường cong → đo lại bằng do_graph_chuyen_dong).
Chạy: python -m unittest studio/scripts/test_graph_ease.py"""
import pathlib, sys, tempfile, unittest
import cv2
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import graph_ease as ge
import do_graph_chuyen_dong as dg

TMP = pathlib.Path(tempfile.mkdtemp())


def nen(seed=7, h=900, w=1600):
    r = np.random.default_rng(seed).random((h, w)).astype(np.float32)
    r = cv2.GaussianBlur(r, (0, 0), 3)
    r = ((r - r.min()) / (r.max() - r.min()) * 215 + 20).astype(np.uint8)
    return cv2.cvtColor(r, cv2.COLOR_GRAY2BGR)


def do_zoom(ease, tu, den, expo=False):
    p = TMP / f'{ease}_{expo}.mp4'
    ge.push(nen(), p, ease, tu, den, 2.0, 30, expo, kho=(360, 640))
    s = dg.main([str(p), '--out', str(TMP / f'o_{ease}_{expo}')])
    assert len(s) == 1, s
    return s[0]


class TestToan(unittest.TestCase):
    def test_bezier(self):
        f = ge.bezier(0.25, 0.1, 0.25, 1)                     # CSS "ease"
        self.assertAlmostEqual(f(0.5), 0.8024, places=3)
        self.assertEqual((f(0), f(1)), (0.0, 1.0))
        self.assertAlmostEqual(ge.PRESET['easy_ease'](0.5), 0.5, places=6)
        with self.assertRaises(ValueError):
            ge.bezier(1.2, 0, 0.5, 1)

    def test_hinh_dang_toc_do(self):
        for ten, dau_nhanh in (('ease_out', True), ('day_tha', True), ('ease_in', False)):
            t, y, v = ge.toc_do(ge.PRESET[ten])
            self.assertEqual(v[5] > v[-6], dau_nhanh, ten)
        t, y, v = ge.toc_do(ge.PRESET['day_tha'])
        self.assertGreater(y[np.searchsorted(t, 0.25)], 0.8)     # 25 % thời gian đã đi ~83 % quãng (đo)

    def test_spring_va_vuot(self):
        mem, nay = ge.PRESET['spring_mem'], ge.PRESET['spring_nay']
        self.assertLessEqual(max(mem(x) for x in np.linspace(0, 1, 300)), 1.0001)
        self.assertGreater(max(nay(x) for x in np.linspace(0, 1, 300)), 1.05)
        self.assertLess(min(ge.PRESET['back_out'](x) for x in np.linspace(0, 1, 50)), 1.2)
        self.assertGreater(max(ge.PRESET['back_out'](x) for x in np.linspace(0, 1, 50)), 1.0)

    def test_expo_scale(self):
        f = ge.expo_scale(1, 2, lambda t: t)
        self.assertAlmostEqual(f(0.5), 2 ** 0.5, places=6)    # giữa đường zoom 1→2 là √2, không phải 1,5


class TestVongKhepKin(unittest.TestCase):
    """Dựng push-in bằng từng đường cong rồi đo: nhãn đo phải khớp đường cong đã dùng."""

    def test_nhan_zoom(self):
        self.assertEqual(do_zoom('easy_ease', 1, 1.5, True)['nhan_zoom'], 'cham_nhanh_cham')
        self.assertEqual(do_zoom('ease_in', 1, 1.5, True)['nhan_zoom'], 'tang_toc')
        self.assertEqual(do_zoom('day_tha', 1, 1.5, True)['nhan_zoom'], 'giam_toc')
        self.assertEqual(do_zoom('linear', 1, 2.2, True)['nhan_zoom'], 'deu')       # có expo: đều mắt
        self.assertEqual(do_zoom('linear', 1, 2.2, False)['nhan_zoom'], 'giam_toc')  # không expo: zoom chậm dần

    def test_speed_ramp(self):
        img = nen(3)
        p = TMP / 'pan.mp4'
        vw = cv2.VideoWriter(str(p), cv2.VideoWriter_fourcc(*'mp4v'), 30, (320, 180))
        for k in range(150):                                   # pan đều 4 px/khung
            vw.write(img[300:480, 20 + 4 * k:340 + 4 * k])
        vw.release()
        src = ge.remap(p, TMP / 'ramp.mp4', '0:2,0.9:2,1.1:0.3,1.9:0.3,2.1:2', 'easy_ease')
        self.assertTrue(np.all(np.diff(src) > 0))
        s = dg.main([str(TMP / 'ramp.mp4'), '--out', str(TMP / 'o_ramp')])
        self.assertEqual([x['nhan_toc_do'] for x in s], ['nhanh_cham_nhanh'])
        (a, b), = s[0]['doan_cham']                            # đoạn chậm đo được nằm trong 1,0–2,0 s
        self.assertTrue(0.9 <= a <= 1.2 and 1.8 <= b <= 2.1, s[0]['doan_cham'])
        # ramp ngắn ở đầu shot: nhãn 3 phần là "deu" nhưng doan_cham vẫn bắt được
        ge.remap(p, TMP / 'ramp2.mp4', '0:2,0.6:2,0.9:0.3,1.5:0.3,1.8:2', 'easy_ease')
        s2 = dg.main([str(TMP / 'ramp2.mp4'), '--out', str(TMP / 'o_ramp2')])
        self.assertEqual(len(s2[0]['doan_cham']), 1)


if __name__ == '__main__':
    unittest.main()
