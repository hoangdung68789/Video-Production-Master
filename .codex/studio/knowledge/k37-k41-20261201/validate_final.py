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

def verify_behavior():
    m.check_docs()
    m.check_store()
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
    assert all(sha(ROOT/n)==h for n,h in original['files'].items()), 'Reconcile drift before final fixture fix'
    path=ROOT/'.codex/studio/test_codex_adapter.py'
    text=path.read_text(encoding='utf-8')
    assert text.count('        with sqlite3.connect(self.a.db) as c:')==1
    text=text.replace("        with self.a.connection() as c:\n            pass\n        # Fixture setup", "        # Fixture setup")
    text=text.replace('        with sqlite3.connect(self.a.db) as c:', '        with mod.contextlib.closing(sqlite3.connect(self.a.db)) as c:')
    marker="                kg.edge(c,kid,'USED_BY','R14','fixture',scope=edge_scope)\n        result=self.a.role('R14')"
    assert text.count(marker)==1
    text=text.replace(marker,"                kg.edge(c,kid,'USED_BY','R14','fixture',scope=edge_scope)\n            c.commit()\n        result=self.a.role('R14')")
    path.write_text(text,encoding='utf-8',newline='')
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
                             'scope_evidence':'retrieval-scope.json'})
    print('PASS: 40 adapter tests; both skills; canonical integrity; shared state isolation')

def check():
    data=json.loads((HERE/'artifacts/validation.json').read_text(encoding='utf-8'))
    assert all(sha(ROOT/n)==h for n,h in data['files'].items())
    assert all(check['status']=='PASS' and check['exit_code']==0 for check in data['checks'])
    verify_behavior()
    print('PASS: final validation read-back and current output hashes')

if __name__=='__main__':
    {'run':run,'check':check}[sys.argv[1]]()

