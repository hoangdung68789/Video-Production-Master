"""Record the approved Codex installation in isolated tables, preserving all shared host state."""
import contextlib
import json
import sqlite3
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from codex_adapter import Adapter, filehash
import isolation


def main():
    target=HERE/'artifacts/handoff.json'
    if target.exists():
        raise RuntimeError('Final handoff exists; do not repeat side effects')
    report=json.loads((HERE/'artifacts/verification.json').read_text(encoding='utf-8'))
    if not all(c['status']=='PASS' for c in report['checks']):
        raise RuntimeError('Verification incomplete')
    manifest=json.loads((HERE/'artifacts/install-manifest.json').read_text(encoding='utf-8'))
    for name,expected in {**manifest['file_hashes'],**manifest['reports']}.items():
        path=(isolation.ROOT/name).resolve()
        if not path.is_relative_to(isolation.ROOT/'.codex') or filehash(path)!=expected:
            raise RuntimeError('Installation source changed after verification: '+name)
    if isolation.verify()['status']!='PASS':
        raise RuntimeError('External drift; reconcile before initializing state')
    a=Adapter()
    backup=HERE/'integration/shared-before-codex.sqlite'
    if backup.exists():
        raise RuntimeError('Pre-Codex backup exists; investigate prior attempt')
    with a.connection() as src, contextlib.closing(sqlite3.connect(backup)) as dest:
        src.backup(dest)
    initialization=a.init_state()
    task='integration-p0'; session='install-20261201'
    binding=a.bind(task,session); token=binding['token']
    fields={
        'objective':'Tích hợp Studio OS riêng cho Codex; bảo toàn Claude và Antigravity.',
        'in_progress':'P0 đã cài và kiểm fixture; native hook activation còn chờ OWNER review/trust.',
        'owner_requests':'ok thực hiện gói tích hợp, tuy nhiên tôi muốn việc này chỉ dành riêng cho codex, không xâm phạm đến claude hoặc antigravity',
        'owner_decisions':{'source':'current Codex OWNER chat','scope':'Codex-only P0','machine_authenticated_receipt':False},
        'scope':{'mode':'SYSTEM_CHANGE','allowed_paths':['.codex/**'],'state':'codex_events/codex_leases only in existing studio.db'},
        'method':'Dedicated .codex hooks/skill/adapter; same canonical/store; separate tables avoid global recovery conflict.',
        'protected':'AGENTS/CLAUDE/GEMINI/MEMORY, .claude, .agents, shared runtime/canonical, pre-existing DB rows and definitions.',
        'not_done':['OWNER hook review/trust and fresh-session lifecycle canary','Effective effort attestation','P1 professional labs and pilot'],
        'next_action':'OWNER reviews .codex/hooks.json in /hooks, trusts reviewed definitions, then opens a fresh Codex session for the live canary.',
        'modules':['01_CORE','00_INDEX','04_ARCHITECTURE_CONFIG_DEPLOYMENT','03_ACCEPTANCE','D01 context/knowledge','D03 workflow/QC'],
        'issues':'Hooks are guardrails, not an OS sandbox or approval authenticator; no whole-host/production verification claimed.'}
    for field,value in fields.items():
        a.note(task,session,field,value,token)
    a.note(task,session,'done','Codex addon installed; adapter and shared runtime fixtures passed; host activation pending.',token,evidence='.codex/studio/artifacts/verification.json')
    cp=a.checkpoint(task,session,token=token)
    recovered=a.verify_recovery(task,session,cp['ack'],token)
    a.release(task,session,token)
    isolation_result=isolation.verify()
    if isolation_result['status']!='PASS':
        raise RuntimeError('Isolation failed after Codex state recording; preserve evidence and stop')
    result={'contract':report['contract'],'installation':'IMPLEMENTED','native_hooks':'PENDING_OWNER_REVIEW_TRUST_AND_LIVE_CANARY',
            'state':initialization,'checkpoint_event':cp['event_id'],'checkpoint_sha256':cp['ack'],'recovery':recovered,
            'lease_released':True,'other_hosts':isolation_result,'production_verified':False}
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    (HERE/'artifacts/isolation-final.json').write_text(json.dumps(isolation_result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'installation':'IMPLEMENTED','protected_files':isolation_result['protected_files'],'shared_events_preserved':isolation_result['preserved_event_rows'],'codex_checkpoint_event':cp['event_id'],'native_hooks':'pending OWNER trust'}))


if __name__=='__main__':
    main()
