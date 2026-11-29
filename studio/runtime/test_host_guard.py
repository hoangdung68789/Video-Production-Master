"""Test host_guard MIG-20261129-02: H1 chặn nhầm, H2 chỗ lọt, H5 cổng khôi phục (DB sổ phiên tạm)."""
import os, sys, tempfile, unittest
from pathlib import Path

TMP = Path(tempfile.mkdtemp(prefix='hg_test_'))
os.environ['VPM_NOTEBOOK_DB'] = str(TMP / 'studio.db')
os.environ['VPM_NOTEBOOK_MD'] = str(TMP / 'nb.md')
sys.path.insert(0, str(Path(__file__).parent))
import host_guard as hg  # noqa: E402
import notebook as nb  # noqa: E402

DB = TMP / 'studio.db'
SRC = 'studio/core/source/a.md'


def bash(cmd, s='S'):
    return hg.verdict({'tool_name': 'Bash', 'session_id': s, 'tool_input': {'command': cmd}}, DB)[0]


def write(path, s='S'):
    return hg.verdict({'tool_name': 'Write', 'session_id': s, 'tool_input': {'file_path': str(path)}}, DB)[0]


class T(unittest.TestCase):
    def setUp(self):
        nb.DB, nb.MD = DB, TMP / 'nb.md'   # chạy chung process: module có thể đã import với DB khác
        for f in TMP.glob('studio.db*'):
            f.unlink()

    def test_h1_read_only_not_blocked(self):
        for cmd in [f'grep -n x {SRC} 2>/dev/null', f'ls {SRC} 2>&1', f'python -c "print(open(\'{SRC}\').read())"',
                    f'cat {SRC} | head', f'test -f {SRC} && echo ok']:
            self.assertTrue(bash(cmd), cmd)

    def test_h1_h2_writes_blocked(self):
        for cmd in [f'echo x > {SRC}', f'echo x >> {SRC}', f'Add-Content {SRC} x', f'Rename-Item {SRC} b.md',
                    f'del {SRC}', f'[IO.File]::WriteAllText("{SRC}","x")', f'git checkout -- {SRC}',
                    f'python -c "open(\'{SRC}\',\'w\').write(1)"', f'Clear-Content {SRC}']:
            self.assertFalse(bash(cmd), cmd)

    def test_h5_gate_inactive_without_db(self):
        self.assertTrue(write(Path(hg.ROOT) / 'studio/projects/x/a.txt'))

    def test_h5_gate_blocks_until_verified(self):
        c = nb.connect(DB)
        for k in nb.KEYS:
            ev = TMP / 'e.txt'; ev.write_text('e', encoding='utf-8')
            nb.note(c, k, k, session='S', evidence=str(ev) if k == 'done' else None)
        nb.checkpoint(c, 'S')
        prod = Path(hg.ROOT) / 'studio/projects/x/a.txt'
        self.assertFalse(write(prod, 'khac'))                        # phiên chưa đăng ký
        nb.txn(c, lambda: nb._set_state(c, 'S', 'RECOVERY_REQUIRED', 'test'))
        self.assertFalse(write(prod)); self.assertFalse(bash('echo x > a.txt'))
        self.assertTrue(bash('python studio/runtime/notebook.py recover --session S'))  # lệnh khôi phục được chạy
        self.assertFalse(bash('echo x > a.txt  # notebook.py'))      # chữ notebook.py không lách được
        self.assertFalse(bash('python studio/runtime/notebook.py state; rm -rf x'))
        self.assertTrue(bash('git status'))                          # chỉ đọc được chạy
        self.assertTrue(write(Path(tempfile.gettempdir()) / 'scratch.txt'))  # ngoài workspace
        ack, _ = nb.recover(c, 'S'); self.assertEqual(nb.verify_recovery(c, 'S', ack)[0], 'RECOVERY_VERIFIED')
        self.assertTrue(write(prod))
        c.close()


if __name__ == '__main__':
    unittest.main()
