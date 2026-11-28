"""Bridge B1 tối thiểu (controller-side) cho Claude Code trên máy Dũng — không sinh từ prompt, viết tay ở A3.
Nguồn tin cậy duy nhất: transcript JSONL do host Claude Code ghi trong ~/.claude/projects.
Không nhận receipt/approval do worker tự khai. Chỉ thành HOST_ENFORCEMENT khi host_guard đang bật (chặn ghi transcript/ledger).
"""
import json, re
from pathlib import Path
from professional_gate import MODELS, digest, require, authorize_dispatch

HOST_ROOT = Path.home() / '.claude' / 'projects'
OWNER_GATES = ('G05', 'G06', 'G08', 'G15')
APPROVE = re.compile(r'^\s*DUYỆT\s+(G\d\d)\s+([0-9a-f]{12})\s*$', re.I | re.M)


def _transcript(path, host_root):
    p, root = Path(path).resolve(), Path(host_root).resolve()
    require(root in p.parents and p.suffix == '.jsonl' and p.is_file(), 'transcript ngoài thư mục host')
    return p


def _rows(p):
    for line in p.read_text(encoding='utf-8').splitlines():
        if line.strip():
            yield json.loads(line)


def host_receipt(transcript, lane, task_id, role, host_root=HOST_ROOT):
    """Receipt model/effort từ metadata host; professional_gate.identity quyết định đúng/sai lane."""
    p = _transcript(transcript, host_root)
    # '<synthetic>' = dòng host tự chèn (vd. báo lỗi rate limit), không phải lượt model chạy → bỏ qua
    rows = [d for d in _rows(p) if d.get('type') == 'assistant' and d['message'].get('model') != '<synthetic>']
    require(rows, 'transcript không có lượt assistant')
    models = {d['message'].get('model') for d in rows}
    efforts = {d.get('effort') for d in rows}
    ids = {d.get('agentId') or d.get('sessionId') for d in rows}
    require(len(models) == len(efforts) == len(ids) == 1, 'model/effort/invocation không nhất quán')
    inv = ids.pop()
    if p.parent.name == 'subagents':
        require(p.stem == 'agent-' + str(inv), 'tên transcript không khớp agentId')
    return {'lane': lane, 'effective_model': models.pop(), 'effective_effort': efforts.pop(),
            'verified_by_host': True, 'invocation_id': inv, 'task_id': task_id, 'role': role,
            'transcript': str(p)}


def approval_code(binding):
    return digest(binding)[:12]


def owner_event(transcript, gate, binding, host_root=HOST_ROOT):
    """Chỉ tin dòng 'DUYỆT <gate> <mã 12 hex>' do chính Dũng gõ (origin.kind=human), không phải tool output/subagent."""
    require(gate in OWNER_GATES, 'gate không cần owner')
    p = _transcript(transcript, host_root)
    require(p.parent.name != 'subagents', 'transcript subagent không phải kênh owner')
    code = approval_code(binding)
    for d in _rows(p):
        if (d.get('type') != 'user' or d.get('isSidechain') or d.get('isMeta')
                or (d.get('origin') or {}).get('kind') != 'human' or d.get('userType') != 'external'):
            continue
        c = d['message']['content']
        text = c if isinstance(c, str) else '\n'.join(
            x.get('text', '') for x in c if isinstance(x, dict) and x.get('type') == 'text')
        if any(g.upper() == gate and h.lower() == code for g, h in APPROVE.findall(text)):
            return {'authenticated_owner_event': True, 'event_id': d['uuid'], 'gate': gate,
                    'binding': binding, 'decision': 'approve'}
    return {}


def map_plan(p_plan):
    """B1.1: P plan (tasks map) → O runner plan (tasks list); trả kèm hash mapping để bind vào job revision."""
    tasks = []
    for tid in sorted(p_plan['tasks']):
        t = p_plan['tasks'][tid]
        tasks.append({'id': tid, 'deps': list(t['deps']), 'inputs': list(t.get('inputs', [])),
                      'outputs': list(t['outputs']), 'run': list(t['run']),
                      'checks': [list(c) for c in t['checks']], 'timeout': t.get('timeout', 300)})
    o_plan = {'context': {'job': p_plan['job'], 'p_plan_sha256': digest(p_plan)}, 'tasks': tasks}
    mapping = {tid: {k: t[k] for k in ('role', 'lane', 'stage', 'method_id')} for tid, t in p_plan['tasks'].items()}
    return o_plan, digest({'o_plan': o_plan, 'mapping': mapping})


def dispatch(ledger, job, task_id, plan, methods, owner_events, transcript, accepted, prototype=None, host_root=HOST_ROOT):
    """B1.2: authorize_dispatch → ticket controller → Ledger.issue rồi consume ngay trước khi runner chạy."""
    t = plan['tasks'][task_id]
    inv = host_receipt(transcript, t['lane'], task_id, t['role'], host_root)
    base = authorize_dispatch(task_id, plan, methods, owner_events, inv, ledger.root, accepted, prototype)
    ticket = {**base, 'job_binding': ledger.current(job)[1], 'stage': t['stage'], 'controller_authorized': True}
    ledger.consume(job, ledger.issue(job, ticket), ticket)
    return ticket
