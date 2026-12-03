"""Resume the completed finalize mutation without replaying it; preserve the failed receipt attempt."""
import importlib.util
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('finalize_verified',HERE/'finalize.py')
f=importlib.util.module_from_spec(spec)
spec.loader.exec_module(f)
data=json.loads((HERE/'artifacts/final.json').read_text(encoding='utf-8'))
if not (HERE/'artifacts/final-v2.json').exists():
    f.verify()
    data['recovery_note']='Original finalize changed its input contract; restored the exact original contract, retained original output/log, verified existing changes without replay.'
    data['retrieval_scope']='Codex-only read support for approved reference_lessons; no guard, hook trust or shared runtime change.'
    f.m.save('final-v2.json',data)
else:
    f.verify()
    report=json.loads((HERE/'artifacts/final-v2.json').read_text(encoding='utf-8'))
    assert all(f.sha(f.ROOT/n)==h for n,h in report['files'].items())
print('PASS: final evidence read-back; original contract and prior output retained')

