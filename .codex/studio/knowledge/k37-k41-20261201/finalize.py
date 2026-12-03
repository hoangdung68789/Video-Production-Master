"""Finalize scoped knowledge docs and expose approved reference lessons separately in Codex."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
sys.path.insert(0,str(HERE))
import maintain as m

ADAPTER='.codex/studio/codex_adapter.py'
TESTS='.codex/studio/test_codex_adapter.py'
SKILL='.codex/skills/studio-os-codex/SKILL.md'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def write(p,text):
    p.write_text(text,encoding='utf-8',newline='')

def verify():
    data=json.loads((HERE/'artifacts/final.json').read_text(encoding='utf-8'))
    assert all(sha(ROOT/n)==h for n,h in data['files'].items())
    m.check_docs()
    m.check_store()
    spec=importlib.util.spec_from_file_location('codex_reference_final',ROOT/ADAPTER)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    a=module.Adapter(ROOT)
    expected={r:{k for k,rs in m.ROLES.items() if r in rs} for r in sorted({r for rs in m.ROLES.values() for r in rs})}
    for role,ids in expected.items():
        packet=a.role(role)
        assert not ({l['id'] for l in packet['lessons']} & set(m.ROLES))
        refs={l['id']:l for l in packet['reference_lessons'] if l['id'] in m.ROLES}
        assert set(refs)==ids
        assert all(l['scope']['application_validation']=='NOT_TESTED' and l['status']=='conditional' for l in refs.values())
        assert not packet['mastery_claimed']
    print('PASS: Codex reference_lessons routed separately for 9 roles; no verified-lesson or mastery promotion')

def finalize():
    for name,marker in [(m.HOSO,'### K37–K41'),(m.SKILL,'## 8. K37–K41')]:
        p=ROOT/name
        old=(HERE/'backups'/name.replace('/','__')).read_bytes().decode('utf-8')
        text=p.read_text(encoding='utf-8')
        end_marker='## Chưa biết'
        start=text.index(marker)
        end=text.index(end_marker,start)
        assert text[:start]+text[end:]==old, 'Unexpected pre-existing text edit: '+name
        write(p,text)
    for name in [ADAPTER,TESTS,SKILL]:
        raw=(ROOT/name).read_bytes()
        backup=HERE/'backups'/name.replace('/','__')
        assert not backup.exists()
        backup.write_bytes(raw)
    path=ROOT/ADAPTER
    text=path.read_text(encoding='utf-8')
    marker="            comp = [dict(r) for r in c.execute("
    assert text.count(marker)==1
    addition="""            # Approved reference knowledge stays separate from verified lessons.
            # Only workspace-wide reference records using the explicit schema may surface here.
            reference_lessons = []
            candidates = c.execute("SELECT n.id,n.label,n.ref,n.status,e.scope FROM kg_edge e JOIN kg_node n ON n.id=e.src WHERE e.type='USED_BY' AND e.dst=? AND e.status='verified' AND n.status='conditional' AND e.scope IS NOT NULL ORDER BY n.id", (role_id,))
            for candidate in candidates:
                item = dict(candidate)
                try:
                    scope = json.loads(item['scope'])
                except (TypeError, ValueError):
                    continue
                if not isinstance(scope, dict) or not (
                    scope.get('schema') == 'studio.knowledge.reference/1'
                    and scope.get('project') == 'Video Production Master'
                    and scope.get('usage') == 'REFERENCE_ONLY'
                    and scope.get('owner_approval') == 'OWNER_APPROVED'
                ):
                    continue
                item['scope'] = scope
                reference_lessons.append(item)
"""
    text=text.replace(marker,addition+marker)
    before="'lessons': lessons, 'competency': comp or 'UNASSESSED'"
    assert text.count(before)==1
    text=text.replace(before,"'lessons': lessons, 'reference_lessons': reference_lessons, 'competency': comp or 'UNASSESSED'")
    write(path,text)
    path=ROOT/TESTS
    text=path.read_text(encoding='utf-8')
    marker="\n\nif __name__ == '__main__':"
    assert text.count(marker)==1
    tests='''
    def test_conditional_reference_lessons_do_not_become_verified_or_cross_project(self):
        # Knowledge schema is created only in this disposable fixture database.
        kspec=importlib.util.spec_from_file_location('reference_knowledge_fixture', HERE.parents[1]/'studio/runtime/knowledge.py')
        kg=importlib.util.module_from_spec(kspec); kspec.loader.exec_module(kg)
        card=self.root/'cards.md'
        card.write_text('## R14 — Typography\\nfixture body\\n',encoding='utf-8')
        scope={'schema':'studio.knowledge.reference/1','project':'Video Production Master',
               'usage':'REFERENCE_ONLY','owner_approval':'OWNER_APPROVED','application_validation':'NOT_TESTED'}
        with self.a.connection() as c:
            pass
        # Fixture setup uses its own direct connection, never the live shared store.
        with sqlite3.connect(self.a.db) as c:
            c.executescript(kg.SCHEMA)
            c.execute('INSERT INTO role_dossier VALUES(?,?,?,?,?,?,?,?,?)',
                      ('R14',1,1,'Typography','cards.md#R14',kg.sha('fixture body'),'{}','UNASSESSED','fixture'))
            kg.node(c,'R14','role','Typography',prov='fixture')
            cases=[
                ('K37','conditional',json.dumps(scope)),
                ('PROPOSED','proposed',json.dumps(scope)),
                ('OTHER_PROJECT','conditional',json.dumps({**scope,'project':'another project'})),
                ('UNAPPROVED','conditional',json.dumps({**scope,'owner_approval':'PROPOSED'})),
                ('BAD_JSON','conditional','{broken'),
                ('BAD_SHAPE','conditional','[]'),
                ('WRONG_USAGE','conditional',json.dumps({**scope,'usage':'PRODUCTION'})),
                ('LEGACY_VERIFIED','verified',None),
            ]
            for kid,status,edge_scope in cases:
                kg.node(c,kid,'lesson','fixture reference','cards.md',status=status,prov='fixture')
                kg.edge(c,kid,'USED_BY','R14','fixture',scope=edge_scope)
        result=self.a.role('R14')
        self.assertEqual([l['id'] for l in result['lessons']],['LEGACY_VERIFIED'])
        self.assertEqual([l['id'] for l in result['reference_lessons']],['K37'])
        self.assertEqual(result['reference_lessons'][0]['scope']['application_validation'],'NOT_TESTED')
        self.assertEqual(result['competency'],'UNASSESSED')
        self.assertFalse(result['mastery_claimed'])
'''
    text=text.replace(marker,'\n'+tests+marker)
    write(path,text)
    path=ROOT/SKILL
    text=path.read_text(encoding='utf-8')
    marker='Lấy hồ sơ thực bằng '
    line=[line for line in text.splitlines() if marker in line]
    assert len(line)==1
    original=line[0]
    extra=(' Role packet có mục reference_lessons dành cho kiến thức OWNER đã duyệt tham khảo có điều kiện (ví dụ K37–K41). '
           'Đọc scope, điều kiện và tiêu chí soát mắt ở ref trước khi đề xuất; REFERENCE_ONLY/NOT_TESTED không là bài học production đã kiểm chứng hoặc competency.')
    text=text.replace(original,original+extra)
    write(path,text)
    contract_path=HERE/'contract.json'
    contract=json.loads(contract_path.read_text(encoding='utf-8-sig'))
    for name in [ADAPTER,TESTS,SKILL]:
        if name not in contract['allowed_paths']:
            contract['allowed_paths'].append(name)
    contract['retrieval_support']='Chỉ bổ sung reference_lessons riêng trong role packet Codex và test cách ly trạng thái/phạm vi; không sửa guard, trust hoặc runtime chung.'
    write(contract_path,json.dumps(contract,ensure_ascii=False,indent=2)+'\n')
    files=m.FILES+[ADAPTER,TESTS,SKILL]
    m.save('final.json',{'status':'PASS','files':{n:sha(ROOT/n) for n in files},
                        'owner_approval':'OWNER_APPROVED','application_validation':'NOT_TESTED',
                        'shared_runtime_changed':False,'competency_promoted':False,
                        'codex_reference_roles':9,'line_endings_preserved':'LF for shared tracked docs'})
    verify()

if __name__=='__main__':
    if sys.argv[1]=='finalize':
        finalize()
    elif sys.argv[1]=='verify':
        verify()
    else:
        raise ValueError(sys.argv[1])

