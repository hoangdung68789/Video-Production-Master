"""One-shot installation verification, called by the existing orchestrator.

Writes reports only under .codex. Tests use temporary fixture databases. Never renders video.
"""
import importlib.util
import contextlib
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from codex_adapter import Adapter, filehash
import isolation


def main():
    out = HERE / 'artifacts'
    out.mkdir(exist_ok=True)
    outputs = [out / n for n in ['verification.json', 'test-report.txt', 'install-manifest.json']]
    if any(p.exists() for p in outputs):
        raise RuntimeError('Output already exists. Use a versioned verification attempt; never overwrite receipts.')
    logs = []
    checks = []
    env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONUTF8': '1'}
    commands = [
        ('Codex adapter fixtures', [sys.executable, '-B', '-X', 'utf8', str(HERE/'test_codex_adapter.py')]),
        ('Shared runtime regression', [sys.executable, '-B', '-X', 'utf8', '-c', "import sys,unittest; from pathlib import Path; sys.path.insert(0,'studio/runtime'); suite=unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(p.stem) for p in sorted(Path('studio/runtime').glob('test_*.py'))); result=unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not result.wasSuccessful())"]),
        ('Canonical integrity', [sys.executable, '-B', '-X', 'utf8', 'studio/os/tools/verify_studio_os.py', 'verify', 'studio/os', '--source', 'studio/state/migration/MIG-20261129-02/SOURCE_REVISED.md']),
        ('Routing skill validation', [sys.executable, '-B', '-X', 'utf8', 'C:/Users/Admin/.codex/skills/.system/skill-creator/scripts/quick_validate.py', str(ROOT/'.codex/skills/studio-os-codex')])]
    for label, cmd in commands:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding='utf-8', env=env, timeout=120)
        text = r.stdout + r.stderr
        logs.append(label + '\n' + text)
        tests = re.search(r'Ran (\d+) tests?', text)
        checks.append({'name': label, 'status': 'PASS' if r.returncode == 0 else 'FAIL', 'test_count': int(tests[1]) if tests else None, 'exit_code': r.returncode})
    if any(c['status'] == 'FAIL' for c in checks):
        print('\n'.join(logs))
        raise RuntimeError('A required check failed; no verification receipt written')
    a = Adapter()
    roles = [a.role(f'R{i:02d}') for i in range(1,30)]
    checks.append({'name': 'Actual shared role retrieval', 'status':'PASS', 'count': len(roles), 'competency': 'UNASSESSED where no evidence record exists', 'promotion_performed': False})
    prefs = a.prefs()
    checks.append({'name': 'Actual shared preference retrieval', 'status':'PASS', 'count': len(prefs)})
    # Exercise the exact configured hook command without granting native hook trust or running a model.
    hooks = json.loads((ROOT/'.codex/hooks.json').read_text(encoding='utf-8'))
    handler = hooks['hooks']['SessionStart'][0]['hooks'][0]
    expected_command = '"C:/Users/Admin/AppData/Local/Programs/Python/Python312/python.exe" -B -I -X utf8 "' + str(HERE/'codex_adapter.py').replace('\\','/') + '" hook'
    if handler['command'] != expected_command:
        raise RuntimeError('Configured command differs from tested command')
    native_argv = [sys.executable, '-B', '-I', '-X', 'utf8', str(HERE/'codex_adapter.py'), 'hook']
    for name, extra in [('SessionStart',{'source':'startup'}), ('PreToolUse', {'tool_name':'apply_patch','tool_input':{'command':'*** Update File: CLAUDE.md\n'}})]:
        event = {'session_id':'installation-unbound-fixture','cwd':str(ROOT),'hook_event_name':name,**extra}
        result = subprocess.run(native_argv, input=json.dumps(event), cwd=ROOT, capture_output=True, text=True, encoding='utf-8', env=env, timeout=25)
        response = json.loads(result.stdout)
        if result.returncode or (name=='PreToolUse' and response['hookSpecificOutput'].get('permissionDecision')!='deny'):
            raise RuntimeError('Hook command fixture failed: ' + name)
    checks.append({'name':'Configured hook subprocess fixtures', 'status':'PASS', 'count':2, 'native_host_invocation':False, 'note':'stdin fixtures only; exact command tested; native trust untouched'})
    with tempfile.TemporaryDirectory() as td:
        restored = Path(td)/'restore.sqlite'
        with contextlib.closing(sqlite3.connect((HERE/'integration/shared-before.sqlite').as_uri()+'?mode=ro',uri=True)) as src, contextlib.closing(sqlite3.connect(restored)) as dest:
            src.backup(dest)
            if dest.execute('PRAGMA integrity_check').fetchone()[0] != 'ok' or dest.execute('PRAGMA foreign_key_check').fetchall():
                raise RuntimeError('Backup restore fixture failed')
            restored_events = dest.execute('SELECT COUNT(*) FROM events').fetchone()[0]
    checks.append({'name':'Consistent SQLite backup restore fixture', 'status':'PASS', 'event_rows':restored_events})
    preserved = isolation.verify()
    if preserved['status'] != 'PASS':
        raise RuntimeError('Isolation failed before scoped state recording')
    checks.append({'name':'Other-host isolation', **preserved})
    report = {'contract':'MIG-20261201-02-CODEX-P0', 'created_utc':datetime.now(timezone.utc).isoformat(),
              'status':'IMPLEMENTED_HOST_ACTIVATION_PENDING', 'native_hook_status':'PENDING_OWNER_REVIEW_TRUST_AND_LIVE_CANARY',
              'checks':checks, 'production_verified':False, 'professional_mastery_claimed':False,
              'unverified':['native lifecycle/compact invocation on this desktop host','effective reasoning effort','whole-host enforcement','P1 professional labs and actual production pilot'],
              'sources':['https://learn.chatgpt.com/docs/hooks','https://learn.chatgpt.com/docs/build-skills']}
    outputs[1].write_text('\n\n'.join(logs),encoding='utf-8')
    outputs[0].write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    manifest_files = [p for p in (ROOT/'.codex').rglob('*') if p.is_file() and not p.is_relative_to(HERE/'artifacts') and not p.is_relative_to(HERE/'state') and p.name not in {'baseline.json','shared-before.sqlite'} and '__pycache__' not in p.parts]
    manifest = {'contract':report['contract'], 'file_hashes':{str(p.relative_to(ROOT)).replace('\\','/'):filehash(p) for p in sorted(manifest_files)},
                'reports':{str(p.relative_to(ROOT)).replace('\\','/'):filehash(p) for p in outputs[:2]},
                'rollback':'Disable this Codex hook source first; never remove or restore shared host files or database.'}
    outputs[2].write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'status':report['status'],'checks':len(checks),'adapter_tests':checks[0]['test_count'],'runtime_tests':checks[1]['test_count'],'roles':len(roles),'preferences':len(prefs),'native_hooks':'pending OWNER trust'},ensure_ascii=False))


if __name__ == '__main__':
    main()
