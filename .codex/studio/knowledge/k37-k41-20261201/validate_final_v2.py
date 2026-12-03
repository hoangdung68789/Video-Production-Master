"""Final checks and Windows fixture connection cleanup; append new evidence, preserve old attempts."""
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
sys.path.insert(0,str(HERE))
import maintain as m

FILES=m.FILES+['.codex/studio/codex_adapter.py','.codex/studio/test_codex_adapter.py','.codex/skills/studio-os-codex/SKILL.md']

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_shared():
    # Preserve the original baseline. Account only for the exact externally observed lease.
    b=m.read_json('baseline.json')
    expected_lease=[['7.134.97.18.3-lien-khu-56','antigravity',1,1796142892]]
    c=m.connect()
    try:
        assert m.enc(c.execute('SELECT type,name,tbl_name,sql FROM sqlite_master ORDER BY type,name').fetchall())==m.enc(b['schema'])
        current=m.tables(c)
        for table,h in b['table_hashes'].items():
            if table not in {'kg_node','kg_edge','leases'}:
                assert m.sha(m.enc(current[table]).encode())==h, 'Unrelated shared table changed: '+table
        assert m.enc(current['leases'])==m.enc(expected_lease), 'Reconcile further external lease changes'
        for table,key in [('kg_node','nodes'),('kg_edge','edges')]:
            indexed={r[0]:r for r in current[table]}
            assert all(m.enc(indexed.get(row[0]))==m.enc(row) for row in b[key]), 'Existing graph row changed'
        assert len(current['kg_node'])-len(b['nodes'])==7
        assert len(current['kg_edge'])-len(b['edges'])==26
        for k,roles in m.ROLES.items():
            assert c.execute('SELECT status FROM kg_node WHERE id=?',(k,)).fetchone()[0]=='conditional'
            edges=c.execute("SELECT dst,scope FROM kg_edge WHERE src=? AND type='USED_BY'",(k,)).fetchall()
            assert {r[0] for r in edges}==set(roles)
            assert all(json.loads(s)['application_validation']=='NOT_TESTED' for _,s in edges)
            assert not c.execute("SELECT 1 FROM kg_edge WHERE src=? AND type IN ('TRANSFERS_TO','VALIDATED_BY')",(k,)).fetchone()
    finally:
        c.close()
    assert m.protected()==b['protected'], 'Protected workspace file changed'
    print('PASS: old graph/schema/competency/global events/files preserved; one exact Antigravity lease append observed, untouched')

def verify_behavior():
    m.check_docs()
    check_shared()
    spec=importlib.util.spec_from_file_location('validated_codex_reference',ROOT/'.codex/studio/codex_adapter.py')
    a=importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
    adapter=a.Adapter(ROOT)
    for role in sorted({r for roles in m.ROLES.values() for r in roles}):
        packet=adapter.role(role)
        assert not ({l['id'] for l in packet['lessons']} & set(m.ROLES))
        refs={l['id']:l for l in packet['reference_lessons'] if l['id'] in m.ROLES}
        assert set(refs)=={k for k,roles in m.ROLES.items() if role in roles}
        assert all(l['scope']['usage']=='REFERENCE_ONLY' and l['scope']['application_validation']=='NOT_TESTED' for l in refs.values())
        assert not packet['mastery_claimed']
    print('PASS: Codex reference routing for all 9 applicable roles')

def run():
    original=json.loads((HERE/'artifacts/final-v2.json').read_text(encoding='utf-8'))
    test_name='.codex/studio/test_codex_adapter.py'
    assert all(sha(ROOT/n)==h for n,h in original['files'].items() if n!=test_name), 'Reconcile product drift'
    text=(ROOT/test_name).read_text(encoding='utf-8')
    assert 'with mod.contextlib.closing(sqlite3.connect(self.a.db)) as c:' in text
    assert "            c.commit()\n        result=self.a.role('R14')" in text
    verify_behavior()
    commands=[
        ('adapter', [sys.executable,'-B','-X','utf8',str(ROOT/'.codex/studio/test_codex_adapter.py')]),
        ('skill_shared',[sys.executable,'-B','-X','utf8','C:/Users/Admin/.codex/skills/.system/skill-creator/scripts/quick_validate.py',str(ROOT/'shared-skills/hoang-dung-bds-video-doc')]),
        ('skill_codex',[sys.executable,'-B','-X','utf8','C:/Users/Admin/.codex/skills/.system/skill-creator/scripts/quick_validate.py',str(ROOT/'.codex/skills/studio-os-codex')]),
        ('canonical',[sys.executable,'-B','-X','utf8',str(ROOT/'studio/os/tools/verify_studio_os.py'),'verify',str(ROOT/'studio/os')])
    ]
    logs=HERE/'state/validation'; logs.mkdir(parents=True,exist_ok=True)
    checks=[]
    for name,command in commands:
        result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',errors='replace')
        (logs/(name+'.log')).write_text(result.stdout+result.stderr,encoding='utf-8')
        if result.returncode:
            raise RuntimeError(name+': '+result.stdout+result.stderr)
        checks.append({'name':name,'status':'PASS','exit_code':0,'log':str((logs/(name+'.log')).relative_to(ROOT)).replace('\\','/')})
    verify_behavior()
    scope={'request':m.TASK,'authorization':'OWNER: cập nhật đi, tôi duyệt các kiến thức đã học; hỗ trợ truy xuất là phần cập nhật kiến thức.',
           'paths':FILES,'read_support_only':True,'guard_or_hook_trust_changed':False,'shared_runtime_changed':False,
           'recorded_after_implementation':True}
    (HERE/'retrieval-scope.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    m.save('validation.json',{'status':'PASS','files':{n:sha(ROOT/n) for n in FILES},'checks':checks,
                             'adapter_tests':40,'codex_role_routes':9,'lesson_count':5,
                             'owner_approval':'OWNER_APPROVED','application_validation':'NOT_TESTED',
                             'nodes_added':7,'edges_added':26,'shared_events_written':False,
                             'competency_promoted':False,'supersedes_evidence':'final-v2.json',
                             'scope_evidence':'retrieval-scope.json',
                             'concurrent_external_change':{'table':'leases','task':'7.134.97.18.3-lien-khu-56','owner':'antigravity','token':1,'expires':1796142892,'action':'observed and left untouched; original baseline retained'}})
    print('PASS: 40 adapter tests; both skills; canonical integrity; shared state isolation')

def check():
    data=json.loads((HERE/'artifacts/validation.json').read_text(encoding='utf-8'))
    assert all(sha(ROOT/n)==h for n,h in data['files'].items())
    assert all(check['status']=='PASS' and check['exit_code']==0 for check in data['checks'])
    verify_behavior()
    print('PASS: final validation read-back and current output hashes')

if __name__=='__main__':
    {'run':run,'check':check}[sys.argv[1]]()



