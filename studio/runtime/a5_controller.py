"""Controller A5 (lane DIRECTOR gọi): ghi ledger SQLite ở studio/state/ledger/<job>.db qua studio_runtime.Ledger.
Lệnh: start | restart | advance <gate> <record.json> | status | code <gate> <record.json> | approve <gate> <record.json> <transcript.jsonl>
record.json: {"verdict","major_issues","artifacts":[{"kind","path"}], ...}; path tương đối gốc job; sha256 do controller tính.
shortcut: chỉ là quy ước "chỉ Director gọi", chưa có ACL OS chặn worker gọi script này; nâng cấp khi có sandbox/user riêng.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from professional_gate import digest, filehash
from studio_runtime import Ledger, OWNER
import bridge

STUDIO = Path(__file__).resolve().parents[1]
JOB = '122.1C-mieu-go-xoai-elite'
ROOT = STUDIO / 'projects' / JOB
DB = STUDIO / 'state' / 'ledger' / f'{JOB}.db'


def led():
    DB.parent.mkdir(parents=True, exist_ok=True)
    return Ledger(str(DB), str(ROOT))


def load(path):
    rec = json.loads(Path(path).read_text(encoding='utf-8'))
    for a in rec['artifacts']:
        a['sha256'] = filehash(ROOT / a['path'])
    return rec


def owner_binding(L, rec):
    rev, binding = L.current(JOB)
    return {'job': JOB, 'revision': rev, 'content': digest(rec['artifacts']), 'job_binding': binding}


def main(cmd, *a):
    L = led()
    try:
        if cmd in ('start', 'restart'):
            binding = json.loads((ROOT / 'control' / 'job_binding.json').read_text(encoding='utf-8'))
            # restart: lên revision mới, mọi gate cũ hết hiệu lực (Conservative full invalidation)
            L.start(JOB, binding) if cmd == 'start' else L.restart_revision(JOB, binding)
        elif cmd in ('advance', 'approve'):
            gate, rec = a[0], load(a[1])
            rec.update(job_binding=L.current(JOB)[1], controller_verified=True)
            if gate in OWNER:
                if cmd != 'approve':
                    sys.exit(f'{gate} cần lệnh duyệt của Dũng: dùng approve')
                rec['approval'] = bridge.owner_event(Path(a[2]), gate, owner_binding(L, rec))
            L.advance(JOB, gate, rec)
        elif cmd == 'code':
            print(bridge.approval_code(owner_binding(L, load(a[1]))))
            return
        print(json.dumps(L.status(JOB), ensure_ascii=False))
    finally:
        L.close()


if __name__ == '__main__':
    main(*sys.argv[1:])
