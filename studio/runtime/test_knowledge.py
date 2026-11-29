"""Test knowledge.py (TC-20261129-03 Đ1–Đ3): store dùng chung, append-only, không tự chấm, seed idempotent."""
import os, tempfile, unittest
from pathlib import Path

TMP = Path(tempfile.mkdtemp(prefix='vpm_kn_'))
os.environ['VPM_NOTEBOOK_DB'] = str(TMP / 'studio.db')
os.environ['VPM_NOTEBOOK_MD'] = str(TMP / 'SESSION_NOTEBOOK.md')
import knowledge as kn  # noqa: E402


class T(unittest.TestCase):
    def setUp(self):
        for p in TMP.glob('studio.db*'):
            p.unlink()
        self.c = kn.connect(TMP / 'studio.db')  # đường dẫn rõ: notebook có thể đã được test khác import với DB khác

    def tearDown(self):
        self.c.close()

    def test_same_store_as_notebook(self):
        tables = {t for (t,) in self.c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertTrue({'events', 'checkpoints', 'role_dossier', 'competency', 'gap', 'kg_node', 'kg_edge'} <= tables)

    def test_seed_real_files_idempotent(self):
        s1 = kn.seed(self.c)
        self.assertEqual(s1['dossier_new'], 29); self.assertEqual(s1['gap_new'], 8)
        self.assertEqual(kn.seed(self.c), {'dossier_new': 0, 'gap_new': 0})
        p = kn.role_packet(self.c, 'R14')
        ids = [l['id'] for l in p['lessons']]
        self.assertIn('K11', ids); self.assertIn('K36', ids)            # K36 "mọi vai"
        self.assertIn('CHU5', next(l for l in p['lessons'] if l['id'] == 'K11')['checks'])
        self.assertEqual(p['competency'], 'UNASSESSED')
        self.assertNotIn('G2-01', p['open_gaps'])                      # đã đóng bằng bản ghi mới
        self.assertIn('G2-06', kn.role_packet(self.c, 'R29')['open_gaps'])
        self.assertNotIn('G2-06', p['open_gaps'])
        sua = [l for l in kn.role_packet(self.c, 'R28')['lessons'] if l['id'] == 'K29'][0]['checks']
        self.assertEqual(sorted(sua), ['SUA1', 'SUA2', 'SUA3'])

    def test_append_only(self):
        kn.seed(self.c)
        for sql in ("UPDATE role_dossier SET status='L7'", 'DELETE FROM gap', "UPDATE kg_edge SET type='X'", 'DELETE FROM kg_node'):
            with self.assertRaises(Exception, msg=sql):
                self.c.execute(sql)

    def test_no_self_assessment(self):
        with self.assertRaises(kn.KnowledgeError):
            kn.assess(self.c, 'R14', 'caption-vn', 'L3', [], 'Haiku')       # thiếu evidence
        with self.assertRaises(kn.KnowledgeError):
            kn.assess(self.c, 'R14', 'caption-vn', 'L3', ['x.json'], 'R14')  # tự chấm
        with self.assertRaises(kn.KnowledgeError):
            kn.assess(self.c, 'R14', 'caption-vn', 'L9', ['x.json'], 'Haiku')
        a = kn.assess(self.c, 'R14', 'caption-vn', 'L3', ['x.json'], 'Haiku')
        kn.assess(self.c, 'R14', 'caption-vn', 'L4', ['y.json'], 'Haiku', supersedes=a)
        self.assertEqual(kn.latest_competency(self.c, 'R14'), [('caption-vn', 'L4', 'Haiku')])

    def test_bad_graph_types(self):
        with self.assertRaises(kn.KnowledgeError):
            kn.node(self.c, 'x', 'banana', 'x')
        with self.assertRaises(kn.KnowledgeError):
            kn.edge(self.c, 'a', 'MAGIC', 'b', 't')

    def test_coverage_render(self):
        kn.seed(self.c)
        text = kn.coverage(self.c, TMP / 'COVERAGE.md')
        self.assertIn('| R29 |', text); self.assertIn('G2-05', text); self.assertNotIn('**G2-01**', text)


if __name__ == '__main__':
    unittest.main()
