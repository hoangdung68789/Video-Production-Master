> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: RUNTIME/Professional_Gate.md -->
# Reference professional control gate — executable seed

Trích xuất hai Python blocks bên dưới thành `runtime/professional_gate.py` và `runtime/test_professional_gate.py`, chạy `python -m unittest -v test_professional_gate` (Python 3.9+). Chạy cùng runner O và bộ test kế thừa. Đây là **logic tham chiếu**, không phải bộ điều phối native hoàn chỉnh, không tự gọi Claude, không tự xác thực model/owner, không tự phân tích frame/audio, không thực thi ACL. Mọi cờ `verified_by_host`, `authenticated_owner_event`, `*_by_controller` phải đến từ trusted host/controller đã kiểm thật; worker không được ghi hoặc supply chúng. Fixture tests dùng byte strings và record tổng hợp, không phải footage, model invocations hoặc user approval thật. Seed kiểm G05/G06/G08, role/model/effort, dependency, artifact/receipt bindings, review separation, regression và final approval cho revision có baseline. Không tự bao phủ toàn bộ 15 gate, không xác minh semantics của media/manifest, không phải security sandbox; production bridge phải triển khai đầy đủ P05–P10 (bao gồm discovery/research, no-baseline workflow, all-gate ledger, authentication/ACL, exact media manifest and actual technical/creative review). Không dùng seed riêng lẻ để tuyên bố production verified. Controller phải gọi authorize_dispatch trước broker thực thi, accept_task sau runner và review, authorize_promotion trước đổi pointer. Chạy unit tests + integration/negative host tests như P10. Đối với job không có baseline dùng gate phù hợp theo brief, không chế baseline giả.

## Embedded: runtime/professional_gate.py
```python
"""Pure control logic seed. Trusted controller supplies all records, not workers.
Not a sandbox, model attestor, media inspector, or user-authentication mechanism.
"""
import hashlib
import json
from pathlib import Path

MODELS = {'DIRECTOR':'claude-opus-5-5','PRODUCTION':'claude-sonnet-5-5',
          'REVIEW':'claude-haiku-5-5','EXPERT_REVIEW':'claude-opus-5-5'}

class Rejected(ValueError):
    pass

def require(condition, reason):
    if not condition:
        raise Rejected(reason)

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                         separators=(',', ':'), allow_nan=False).encode()).hexdigest()

def filehash(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def actual(root, record):
    root = Path(root).resolve()
    p = (root / record['path']).resolve()
    require(p != root and root in p.parents, 'artifact outside root')
    require(p.is_file() and p.stat().st_size > 0, 'missing/empty artifact')
    require(filehash(p) == record['sha256'], 'artifact hash mismatch')
    return p

def identity(receipt, lane):
    require(lane in MODELS and receipt.get('lane') == lane, 'wrong lane')
    require(receipt.get('effective_model') == MODELS[lane], 'wrong model')
    require(receipt.get('effective_effort') == 'high', 'wrong effort')
    require(receipt.get('verified_by_host') is True and bool(receipt.get('invocation_id')), 'unverified invocation')

def owner_approval(approval, gate, binding):
    # Caller must authenticate owner event and hold ledger outside worker scope.
    require(approval.get('authenticated_owner_event') is True and bool(approval.get('event_id')), 'owner event absent')
    require(approval.get('gate') == gate and approval.get('binding') == binding and approval.get('decision') == 'approve', 'wrong/stale approval')

def locks(plan, methods):
    return {'plan':digest(plan), 'methods':digest(methods)}

def authorize_dispatch(task_id, plan, methods, owner_events, host_invocation,
                       root, accepted, prototype=None):
    """Call before broker dispatch; host authenticates events and accepted receipts."""
    binding = locks(plan, methods)
    owner_approval(owner_events.get('G05',{}), 'G05', {'plan':binding['plan']})
    owner_approval(owner_events.get('G06',{}), 'G06', binding)
    tasks = plan['tasks']
    require(task_id in tasks, 'unregistered task')
    t = tasks[task_id]
    require(t['role'] in plan['roles'] and t['lane'] in plan['roles'][t['role']], 'role/lane not registered')
    require(t['lane'] in ('DIRECTOR','PRODUCTION'), 'worker lane not permitted')
    identity(host_invocation,t['lane'])
    require(host_invocation.get('task_id') == task_id and host_invocation.get('role') == t['role'], 'wrong task/role')
    require(task_id in methods and methods[task_id].get('method_id') == t['method_id'], 'method mismatch')
    require(t['stage'] in ('G07','G09','G10','G14'), 'unregistered production stage')
    for item in plan.get('sources',[]): actual(root,item)
    for dep in t['deps']:
        require(dep in tasks and dep in accepted, 'dependency not accepted')
        r = accepted[dep]
        require(r.get('task_id')==dep and r.get('locks')==binding and r.get('accepted_by_controller') is True,'stale dependency')
        for f in r['artifacts']: actual(root,f)
    if t['stage'] != 'G07':
        require(prototype is not None, 'prototype missing')
        actual(root, prototype)
        owner_approval(owner_events.get('G08',{}),'G08',{**binding,'prototype':prototype['sha256']})
    return {'task_id':task_id,'role':t['role'],'locks':binding,'invocation_id':host_invocation['invocation_id']}

def accept_task(root, ticket, task, output, haiku, expert=None):
    """Host validates actual media derivation and review coverage before setting trusted flags."""
    for key in ('task_id','role','locks','invocation_id'):
        require(output.get(key)==ticket[key], 'output binding mismatch: '+key)
    require(output.get('technical_verified_by_controller') is True, 'technical check absent')
    artifacts = output.get('artifacts',[])
    for a in artifacts: actual(root,a)
    require(set(task['required_evidence']) <= {a['kind'] for a in artifacts if a.get('derivation_verified_by_controller') is True}, 'required evidence absent')
    require(output.get('method_id')==task['method_id'], 'method mismatch')
    artifact_binding = digest(artifacts)
    def review(r,lane):
        identity(r,lane)
        require(r['invocation_id'] != output['invocation_id'],'self-review')
        require(r.get('artifact_binding')==artifact_binding and r.get('locks')==ticket['locks'], 'stale review')
        require(r.get('verdict')=='pass' and r.get('coverage_verified_by_controller') is True,'review failed/unknown')
        require(not r.get('open_major_issues'), 'major issue open')
    review(haiku,'REVIEW')
    if task.get('expert_required') or task['lane']=='DIRECTOR':
        require(expert is not None,'expert review absent')
        review(expert,'EXPERT_REVIEW')
        require(expert['invocation_id']!=haiku['invocation_id'],'review invocation reused')
    return {'task_id':ticket['task_id'],'locks':ticket['locks'],'artifacts':artifacts,'accepted_by_controller':True}

def regression(rubric, verdicts, revision=True):
    """Rubric is locked before candidate generation; verdicts come from real reviewers."""
    require(set(verdicts)==set(rubric),'axis missing or added')
    require(all(v in ('better','same','worse','unknown') for v in verdicts.values()),'invalid verdict')
    require(not any(rubric[k]['protected'] and v=='worse' for k,v in verdicts.items()),'protected regression')
    require(not any(v=='unknown' for v in verdicts.values()),'unknown quality')
    if revision:
        require(any(rubric[k]['target'] and v=='better' for k,v in verdicts.items()),'no target improvement')
        require(not any(rubric[k]['target'] and v=='worse' for k,v in verdicts.items()),'target regression')
    return 'eligible_for_owner_review'

def authorize_promotion(root, plan, methods, baseline, candidate, master, review, final_event):
    """Authorizes pointer update only; controller implements atomic promotion after this."""
    binding=locks(plan,methods)
    actual(root,baseline); actual(root,candidate); actual(root,master)
    require(baseline['path']!=candidate['path'] and baseline['path']!=master['path'],'baseline overwrite')
    require(baseline['sha256']==plan['baseline_sha256'],'baseline changed')
    require(candidate['sha256']!=baseline['sha256'],'unchanged candidate')
    require(review.get('locks')==binding and review.get('candidate_sha256')==candidate['sha256'] and review.get('baseline_sha256')==baseline['sha256'],'stale regression')
    identity(review,'EXPERT_REVIEW')
    require(review.get('coverage_verified_by_controller') is True and review.get('technical_pass') is True and not review.get('open_major_issues'),'QC failed/unknown')
    require(review.get('author_invocation_id') and review['author_invocation_id']!=review['invocation_id'],'self-review or author absent')
    regression(plan['rubric'],review['verdicts'])
    owner_approval(final_event,'G15',{**binding,'candidate':candidate['sha256'],'render_manifest':review['render_manifest_sha256']})
    require(master.get('verified_content_of')==candidate['sha256'] and master.get('post_encode_verified_by_controller') is True,'master not verified against approved content')
    return {'approved_candidate':candidate['sha256'],'master':master['sha256'],'preserve_baseline':baseline['sha256']}
```

## Embedded: runtime/test_professional_gate.py
```python
import copy, tempfile, unittest
from pathlib import Path
from professional_gate import *

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.root=Path(self.tmp.name)
        def artifact(name,content,kind):
            p=self.root/name;p.write_bytes(content)
            return {'path':name,'sha256':filehash(p),'kind':kind,'derivation_verified_by_controller':True}
        self.a=artifact('a',b'baseline','baseline'); self.b=artifact('b',b'candidate','preview'); self.m=artifact('m',b'master','master')
        self.m.update(verified_content_of=self.b['sha256'],post_encode_verified_by_controller=True)
        self.plan={'roles':{'editor':['PRODUCTION']},'tasks':{'t':{'role':'editor','lane':'PRODUCTION','stage':'G07','deps':[],'method_id':'cut','required_evidence':['preview'],'expert_required':True}},'sources':[self.a], 'baseline_sha256':self.a['sha256'],'rubric':{'motion':{'protected':True,'target':True},'color':{'protected':True,'target':False}}}
        self.methods={'t':{'method_id':'cut','parameter':1}}
        self.bind=locks(self.plan,self.methods)
        def approval(g,b):return {'gate':g,'binding':b,'authenticated_owner_event':True,'event_id':'owner-'+g,'decision':'approve'}
        self.events={'G05':approval('G05',{'plan':self.bind['plan']}),'G06':approval('G06',self.bind),'G08':approval('G08',{**self.bind,'prototype':self.b['sha256']})}
        def ident(lane,i):return {'lane':lane,'effective_model':MODELS[lane],'effective_effort':'high','verified_by_host':True,'invocation_id':i}
        self.worker={**ident('PRODUCTION','w'),'task_id':'t','role':'editor'}
        self.ticket=self.dispatch()
        self.output={**self.ticket,'method_id':'cut','technical_verified_by_controller':True,'artifacts':[self.b]}
        self.h={**ident('REVIEW','h'),'locks':self.bind,'artifact_binding':digest([self.b]),'verdict':'pass','coverage_verified_by_controller':True}
        self.x={**ident('EXPERT_REVIEW','x'),'locks':self.bind,'artifact_binding':digest([self.b]),'verdict':'pass','coverage_verified_by_controller':True}
        self.review={**self.x,'baseline_sha256':self.a['sha256'],'candidate_sha256':self.b['sha256'],'technical_pass':True,'author_invocation_id':'w','render_manifest_sha256':'fixture-manifest','verdicts':{'motion':'better','color':'same'}}
        self.final=approval('G15',{**self.bind,'candidate':self.b['sha256'],'render_manifest':'fixture-manifest'})
    def dispatch(self):return authorize_dispatch('t',self.plan,self.methods,self.events,self.worker,self.root,{},self.b)
    def accept(self):return accept_task(self.root,self.ticket,self.plan['tasks']['t'],self.output,self.h,self.x)
    def promote(self):return authorize_promotion(self.root,self.plan,self.methods,self.a,self.b,self.m,self.review,self.final)
    def reject(self,func):
        with self.assertRaises(Rejected):func()
    def test_good_chain(self):self.accept();self.promote()
    def test_wrong_model(self):self.worker['effective_model']=MODELS['DIRECTOR'];self.reject(self.dispatch)
    def test_wrong_effort(self):self.worker['effective_effort']='medium';self.reject(self.dispatch)
    def test_wrong_role(self):self.worker['role']='color';self.reject(self.dispatch)
    def test_missing_plan(self):del self.events['G05'];self.reject(self.dispatch)
    def test_method_change(self):self.methods['t']['parameter']=2;self.reject(self.dispatch)
    def test_missing_prototype_approval(self):
        self.plan['tasks']['t']['stage']='G09';self.bind=locks(self.plan,self.methods)
        self.events['G05']['binding']={'plan':self.bind['plan']};self.events['G06']['binding']=self.bind
        del self.events['G08'];self.reject(self.dispatch)
    def test_missing_evidence(self):self.output['artifacts']=[];self.reject(self.accept)
    def test_self_review(self):self.h['invocation_id']='w';self.reject(self.accept)
    def test_tampered_artifact(self):(self.root/'b').write_bytes(b'wrong');self.reject(self.accept)
    def test_missing_expert(self):self.x=None;self.reject(self.accept)
    def test_protected_regression(self):self.review['verdicts']['color']='worse';self.reject(self.promote)
    def test_no_improvement(self):self.review['verdicts']['motion']='same';self.reject(self.promote)
    def test_unknown_quality(self):self.review['verdicts']['color']='unknown';self.reject(self.promote)
    def test_stale_final(self):self.final['binding']['candidate']='wrong';self.reject(self.promote)
    def test_untrusted_approval(self):self.final['authenticated_owner_event']=False;self.reject(self.promote)
    def test_baseline_changed(self):(self.root/'a').write_bytes(b'changed');self.reject(self.promote)
    def test_master_unverified(self):self.m['post_encode_verified_by_controller']=False;self.reject(self.promote)
    def test_dependency_missing(self):
        self.plan['tasks']['t']['deps']=['missing'];self.bind=locks(self.plan,self.methods)
        self.events['G05']['binding']={'plan':self.bind['plan']};self.events['G06']['binding']=self.bind;self.reject(self.dispatch)

if __name__=='__main__':unittest.main()
```

---

