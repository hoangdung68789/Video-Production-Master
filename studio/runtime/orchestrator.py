"""Small local execution gate. Trusted, coordinator-authored plan only; not a sandbox."""
import argparse, hashlib, json, os, re, subprocess, tempfile, time
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':')).encode()).hexdigest()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent,
                                     delete=False) as f:
        tmp = Path(f.name)
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)


class Gate:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.plan = json.loads((self.root / 'plan.json').read_text(encoding='utf-8'))
        if not isinstance(self.plan['tasks'], list) or not self.plan['tasks']:
            raise ValueError('empty plan')
        self.tasks = {t['id']: t for t in self.plan['tasks']}
        if len(self.tasks) != len(self.plan['tasks']): raise ValueError('duplicate task')
        owners = {}
        for k, t in self.tasks.items():
            if not re.fullmatch(r'[A-Za-z0-9_-]+', k): raise ValueError('invalid task ID')
            if not isinstance(t['deps'], list) or len(set(t['deps'])) != len(t['deps']):
                raise ValueError('invalid deps')
            if not t['outputs'] or not t['checks'] or not t['run']:
                raise ValueError('missing executable contract: ' + k)
            if not 0 < t.get('timeout', 300) <= 86400: raise ValueError('timeout')
            for argv in [t['run'], *t['checks']]:
                if not isinstance(argv, list) or not argv or not all(isinstance(x, str) for x in argv):
                    raise ValueError('argv must be a list of strings')
            for name in t['outputs']:
                p = self.path(name)
                if not p.is_relative_to(self.root / 'artifacts') or p in owners:
                    raise ValueError('output must have unique owner under artifacts/')
                owners[p] = k
            for name in t.get('inputs', []): self.path(name)
        visiting, done = set(), set()
        def visit(k):
            if k in visiting: raise ValueError('cycle')
            if k not in self.tasks: raise ValueError('unknown dependency: ' + k)
            if k in done: return
            visiting.add(k)
            for d in self.tasks[k]['deps']: visit(d)
            visiting.remove(k); done.add(k)
        for k in self.tasks: visit(k)
        for k, t in self.tasks.items():
            # All generated inputs require declared dependency edges (direct).
            for name in t.get('inputs', []):
                p = self.path(name)
                if p.is_relative_to(self.root / 'artifacts') and owners.get(p) not in t['deps']:
                    raise ValueError('generated input missing direct dependency: ' + name)

    def path(self, name):
        p = (self.root / name).resolve()
        if not p.is_relative_to(self.root) or p == self.root: raise ValueError('path escape')
        return p

    def receipt_path(self, k): return self.path('state/receipts/' + k + '.json')
    def hashes(self, names): return {n: digest(self.path(n)) for n in names}

    def signature(self, k, memo):
        t = self.tasks[k]
        deps = {}
        for d in t['deps']:
            if not self.valid(d, memo): raise ValueError('dependency not verified: ' + d)
            deps[d] = digest(self.receipt_path(d))
        return fingerprint({'task': t, 'context': self.plan.get('context', {}),
                            'inputs': self.hashes(t.get('inputs', [])), 'deps': deps})

    def valid(self, k, memo=None):
        memo = {} if memo is None else memo
        if k in memo: return memo[k]
        try:
            t = self.tasks[k]
            r = json.loads(self.receipt_path(k).read_text(encoding='utf-8'))
            memo[k] = (r['signature'] == self.signature(k, memo) and
                       r['outputs'] == self.hashes(t['outputs']) and
                       r['check_count'] == len(t['checks']) and r['status'] == 'verified')
        except (OSError, ValueError, KeyError, TypeError): memo[k] = False
        return memo[k]

    def ready(self, k):
        if self.valid(k): return False
        try: self.signature(k, {})
        except (OSError, ValueError): return False
        return True

    def execute(self, k):
        if self.valid(k): return 'verified (cached)'
        if not self.ready(k): raise ValueError('blocked: ' + k)
        t = self.tasks[k]; sig = self.signature(k, {})
        # Never silently overwrite outputs from an earlier attempt/revision.
        for name in t['outputs']:
            p = self.path(name)
            if p.exists(): raise ValueError('archive stale output or create a new task path: ' + name)
            p.parent.mkdir(parents=True, exist_ok=True)
        log = self.path('state/logs/' + k + '-' + str(time.time_ns()) + '.log')
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open('wb') as out:
            subprocess.run(t['run'], cwd=self.root, stdout=out, stderr=subprocess.STDOUT,
                           timeout=t.get('timeout', 300), check=True, shell=False)
            first = self.hashes(t['outputs'])
            for check in t['checks']:
                subprocess.run(check, cwd=self.root, stdout=out, stderr=subprocess.STDOUT,
                               timeout=t.get('timeout', 300), check=True, shell=False)
        if first != self.hashes(t['outputs']) or sig != self.signature(k, {}):
            raise ValueError('inputs or outputs changed during validation')
        write_json(self.receipt_path(k), {'status': 'verified', 'signature': sig,
                   'outputs': first, 'check_count': len(t['checks']), 'log': str(log.relative_to(self.root)),
                   'timestamp_ns': time.time_ns()})
        return 'verified'


def main():
    p = argparse.ArgumentParser(); p.add_argument('root'); p.add_argument('action', choices=['status','run']);
    p.add_argument('task', nargs='?'); a = p.parse_args(); g = Gate(a.root)
    if a.action == 'status':
        print(json.dumps({k: 'verified' if g.valid(k) else 'ready' if g.ready(k) else 'blocked'
                          for k in g.tasks}, indent=2))
    else:
        if not a.task: p.error('run requires task ID')
        # One coordinator writer. Stale lock must be investigated, never automatically removed.
        lock = g.path('state/writer.lock'); lock.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        try:
            os.write(fd, str(os.getpid()).encode()); os.close(fd)
            print(g.execute(a.task))
        finally: lock.unlink()


if __name__ == '__main__': main()
