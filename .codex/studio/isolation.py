"""Isolation evidence for the Codex addon. No shared runtime or schema writes."""
import hashlib
import contextlib
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / '.codex/studio/integration'
DB = ROOT / 'studio/state/ledger/studio.db'


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def files():
    raw = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=True).stdout
    names = {p.decode('utf-8') for p in raw.split(b'\0') if p}
    for name in ['.agents', 'GEMINI.md', 'studio/runtime/agy_session_start.py', 'studio/runtime/antigravity', 'studio/state/activation/MIG-20261201-01', 'studio/state/migration/MIG-20261201-01']:
        p = ROOT / name
        if p.is_dir():
            names.update(str(f.relative_to(ROOT)).replace('\\', '/') for f in p.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.suffix != '.pyc')
        else:
            names.add(name)
    return {n: sha(ROOT / n) for n in sorted(names) if not n.startswith('.codex/') and n != 'studio/state/ledger/studio.db'}


def db_state():
    c = sqlite3.connect(DB.as_uri() + '?mode=ro', uri=True, timeout=15)
    try:
        c.execute('PRAGMA query_only=ON')
        schema = c.execute("SELECT type,name,tbl_name,sql FROM sqlite_master ORDER BY type,name").fetchall()
        tables = [n for (n,) in c.execute("SELECT name FROM sqlite_master WHERE type='table'")]
        return {'schema': schema, 'tables': {t: c.execute('SELECT * FROM "' + t + '" ORDER BY rowid').fetchall() for t in tables}}
    finally:
        c.close()


def capture():
    target = BASE / 'baseline.json'
    if target.exists():
        raise ValueError('baseline exists; refusing to replace it')
    state = db_state()
    c = sqlite3.connect(DB.as_uri() + '?mode=ro', uri=True, timeout=15)
    try:
        with contextlib.closing(sqlite3.connect(BASE / 'shared-before.sqlite')) as backup:
            c.backup(backup)
    finally:
        c.close()
    record = {'files': files(), 'db': state, 'backup_kind': 'inert evidence; never an active store'}
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'captured_files': len(record['files']), 'event_rows': len(state['tables']['events'])}))


def capture_concurrent():
    """Reconcile the independently observed Antigravity migration; preserve the original baseline.

    Never accepts edits to old DB rows or arbitrary file drift. No Codex state has been written yet.
    """
    target = BASE / 'concurrent-baseline.json'
    if target.exists():
        raise ValueError('Concurrent baseline already captured; do not hide further drift')
    before = json.loads((BASE / 'baseline.json').read_text(encoding='utf-8'))
    after = db_state()
    changed = {n: {'before':h,'after':sha(ROOT/n)} for n,h in before['files'].items() if sha(ROOT/n)!=h}
    allowed = {'.agents/hooks.json','GEMINI.md','studio/runtime/agy_session_start.py','studio/state/SESSION_NOTEBOOK.md','studio/state/journal.jsonl'}
    if not set(changed) <= allowed or digest(before['db']['schema']) != digest(after['schema']):
        raise ValueError('Unreviewed file/schema drift; cannot reconcile')
    deltas = {}
    for table, rows in before['db']['tables'].items():
        current = after['tables'][table]
        if table == 'sqlite_sequence':
            continue
        if digest(rows) == digest(current):
            continue
        if table not in {'events','checkpoints'}:
            raise ValueError('Unexpected external table delta: '+table)
        indexed = {row[0]:row for row in current}
        if any(digest(row)!=digest(indexed.get(row[0])) for row in rows):
            raise ValueError('An existing DB row changed; cannot reconcile')
        old_ids = {row[0] for row in rows}
        added = [row for row in current if row[0] not in old_ids]
        if table == 'events' and any(str(row[9]).startswith('codex:') or 'Antigravity' not in str(row[4]) for row in added):
            raise ValueError('New event not attributable to the observed Antigravity migration')
        deltas[table] = added
    observation = {'classification':'concurrent external Antigravity migration, observed not approved or tested by this Codex task',
                   'original_baseline_sha256':sha(BASE/'baseline.json'), 'file_delta':changed,'db_appends':deltas,
                   'codex_live_state_written_before_reconciliation':False}
    (BASE/'concurrent-observation.json').write_text(json.dumps(observation,ensure_ascii=False,indent=2),encoding='utf-8')
    record = {'files':files(),'db':after,'external_observation':'concurrent-observation.json','original_baseline':'baseline.json'}
    target.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'reconciled_files':len(changed),'protected_files':len(record['files']),'event_rows':len(after['tables']['events']),'original_baseline_preserved':True}))


def verify():
    baseline = BASE / 'concurrent-baseline.json'
    if not baseline.exists():
        baseline = BASE / 'baseline.json'
    before = json.loads(baseline.read_text(encoding='utf-8'))
    after = db_state()
    errors = []
    for n, h in before['files'].items():
        if sha(ROOT / n) != h:
            errors.append('file changed: ' + n)
    previous_schema = {(row[0],row[1]):row for row in before['db']['schema']}
    current_schema = {(row[0],row[1]):row for row in after['schema']}
    if any(digest(row)!=digest(current_schema.get(k)) for k,row in previous_schema.items()):
        errors.append('pre-existing shared DB schema changed')
    allowed_additions = {('table','codex_events'),('table','codex_leases'),('trigger','codex_events_no_update'),('trigger','codex_events_no_delete'),('index','sqlite_autoindex_codex_leases_1')}
    if not (set(current_schema)-set(previous_schema)) <= allowed_additions:
        errors.append('unexpected schema addition')
    for table, rows in before['db']['tables'].items():
        current = after['tables'][table]
        if table == 'events':
            by_id = {row[0]: row for row in current}
            for row in rows:
                if digest(row) != digest(by_id.get(row[0])):
                    errors.append('pre-existing event changed: ' + str(row[0]))
            old_ids = {row[0] for row in rows}
            for row in current:
                if row[0] not in old_ids:
                    errors.append('global event appended: ' + str(row[0]))
        elif table == 'leases':
            old = {row[0]: row for row in rows}; new = {row[0]: row for row in current}
            for task, row in old.items():
                if digest(row) != digest(new.get(task)):
                    errors.append('pre-existing lease changed: ' + task)
            for task, row in new.items():
                if task not in old:
                    errors.append('global lease appended: ' + task)
        elif table == 'sqlite_sequence':
            old = dict(rows); new = dict(current)
            if any(new.get(k) != v for k, v in old.items()) or not (set(new)-set(old)) <= {'codex_events'}:
                errors.append('global sequence changed')
        elif digest(rows) != digest(current):
            errors.append('shared table changed: ' + table)
    for row in after['tables'].get('codex_events',[]):
        if not (str(row[2]).startswith('codex:') and str(row[8]).startswith('codex:') and str(row[9]).startswith('codex:')):
            errors.append('invalid namespace in codex_events')
    for row in after['tables'].get('codex_leases',[]):
        if not (row[0].startswith('codex:') and row[1].startswith('codex:')):
            errors.append('invalid namespace in codex_leases')
    result = {'status': 'PASS' if not errors else 'FAIL', 'baseline':baseline.name, 'external_delta_documented':baseline.name=='concurrent-baseline.json', 'protected_files': len(before['files']), 'preserved_event_rows': len(before['db']['tables']['events']), 'schema_additions':sorted(k[1] for k in set(current_schema)-set(previous_schema)), 'errors': errors}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result


if __name__ == '__main__':
    if sys.argv[1:] == ['capture']:
        capture()
    elif sys.argv[1:] == ['capture-concurrent']:
        capture_concurrent()
    elif sys.argv[1:] == ['verify']:
        raise SystemExit(0 if verify()['status'] == 'PASS' else 1)
    else:
        raise SystemExit('usage: isolation.py capture|verify')
