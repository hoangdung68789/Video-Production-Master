import json, sys, tempfile, unittest
from pathlib import Path
from orchestrator import Gate

class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name); (self.root/'input.txt').write_text('hello')
        def task(k, deps, inp, out):
            return dict(id=k, deps=deps, inputs=[inp], outputs=[out], timeout=15,
                        run=[sys.executable,'-c',f'from pathlib import Path; Path({out!r}).write_bytes(Path({inp!r}).read_bytes())'],
                        checks=[[sys.executable,'-c',f'from pathlib import Path; assert Path({out!r}).read_bytes()==Path({inp!r}).read_bytes()']])
        self.plan = {'context': {'fixture': True}, 'tasks': [task('a', [], 'input.txt', 'artifacts/a.txt'),task('b',['a'],'artifacts/a.txt','artifacts/b.txt')]}
        self.save()
    def save(self): (self.root/'plan.json').write_text(json.dumps(self.plan))
    def test_dependency_and_cache(self):
        g=Gate(self.root); self.assertFalse(g.ready('b'))
        with self.assertRaises(ValueError): g.execute('b')
        g.execute('a'); g.execute('b'); self.assertTrue(g.valid('b')); self.assertIn('cached',g.execute('b'))
    def test_invalidation(self):
        g=Gate(self.root); g.execute('a'); g.execute('b'); (self.root/'input.txt').write_text('changed')
        self.assertFalse(g.valid('a')); self.assertFalse(g.valid('b'))
        with self.assertRaises(ValueError): g.execute('a')
    def test_tamper(self):
        g=Gate(self.root); g.execute('a'); (self.root/'artifacts/a.txt').write_text('tampered'); self.assertFalse(g.valid('a'))
    def test_failed_check(self):
        self.plan['tasks'][0]['checks']=[[sys.executable,'-c','raise SystemExit(3)']]; self.save(); g=Gate(self.root)
        with self.assertRaises(Exception): g.execute('a')
        self.assertFalse(g.valid('a')); self.assertFalse(g.ready('b'))
    def test_cycle(self):
        self.plan['tasks'][0]['deps']=['b']; self.save()
        with self.assertRaises(ValueError): Gate(self.root)
    def test_escape(self):
        self.plan['tasks'][0]['outputs']=['../escape']; self.save()
        with self.assertRaises(ValueError): Gate(self.root)
    def test_undeclared_dependency(self):
        self.plan['tasks'][1]['deps']=[]; self.save()
        with self.assertRaises(ValueError): Gate(self.root)

if __name__ == '__main__': unittest.main()
