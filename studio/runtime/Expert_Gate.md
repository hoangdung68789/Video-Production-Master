> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: RUNTIME/Expert_Gate.md -->
# Expert and Pinterest-first record validator — seed
Trích hai Python blocks vào runtime cùng tám blocks cũ. Chạy `python -m unittest -v test_professional_gate test_orchestrator test_studio_runtime test_learning_gate test_expert_gate`. Không gọi từ worker. Controller xác minh thực tế trước khi cấp verified flags; expected lấy từ locked scope, không do worker tự đặt. Seed không xác minh nội dung web, chứng chỉ, visual/audio, hash file hay security; cần nối bridge X11 và B1.

## Embedded: runtime/expert_gate.py
```python
"""Trusted-controller record validator, not a browser, security sandbox or expert assessor."""
from learning_gate import check_learning

class ExpertRejected(ValueError):
    pass

ROLES = {f'R{i:02}' for i in range(1, 29)}
MODULES = {f'{prefix}{i:02}' for prefix, n in [('C',45),('E',14),('T',19),('M',26)] for i in range(1,n+1)}
OPS = {f'O{i:02}' for i in range(1,12)}
LEVEL_FIELDS = {1: {'verified_terms','principle_explanation'},
                2: {'fixture','negative_test'},
                3: {'representative_source','method_selection','acceptance'},
                4: {'root_cause','repair','regression'},
                5: {'alternatives','method_development','handoff_consumption'},
                6: {'transfer','cross_role_capstone','expert_critique','reproducibility','protected_axes'}}

def require(ok, reason):
    if not ok:
        raise ExpertRejected(reason)

def check_registry(role_ids, module_ids, op_ids):
    for got, expected, name in [(role_ids,ROLES,'role'),(module_ids,MODULES,'module'),(op_ids,OPS,'operation')]:
        require(set(got)==expected and len(got)==len(expected), name+' coverage mismatch')
    return True

def check_route(record, expected):
    require(record.get('controller_verified') is True, 'route not verified')
    for key in ('need_id','role_id','curriculum_hash'):
        require(bool(expected.get(key)) and record.get(key)==expected[key], 'route binding mismatch: '+key)
    require(record['role_id'] in ROLES, 'unknown role')
    require(set(record.get('module_ids',[]))==set(expected.get('module_ids',[])) and set(record.get('module_ids',[]))<=MODULES, 'route module scope mismatch')
    status=record.get('pinterest_status')
    require(status in ('ACCESSED','CACHE_REUSED','ACCESS_BLOCKED','NO_RELEVANT_RESULT','DIRECT_AUTHORITY','NOT_NEEDED'), 'unknown research route')
    needed=expected.get('learning_needed')
    require(isinstance(needed,bool), 'learning need missing')
    if status=='NOT_NEEDED':
        require(not needed, 'required learning skipped')
        return True
    require(needed, 'unrequested research route')
    require(bool(record.get('query_terms')), 'query terms absent')
    if status=='ACCESSED':
        require(bool(record.get('attempts')) and bool(record.get('pinterest_source_refs')), 'Pinterest access evidence missing')
    elif status=='CACHE_REUSED':
        require(record.get('cache_scope_verified') is True and bool(record.get('pinterest_lesson_refs')), 'stale or absent Pinterest lesson')
    else:
        require(bool(record.get('supplement_reason')), 'exception reason missing')
        if status!='DIRECT_AUTHORITY':
            require(bool(record.get('attempts')), 'research attempt missing')
        require(bool(record.get('supplement_source_refs') or record.get('limitation_refs')), 'exception lacks source or limitation')
    require(not record.get('unresolved_required_claims'), 'required knowledge unresolved')
    return True

def check_level(record, expected):
    require(record.get('controller_verified') is True, 'level not verified')
    for key in ('role_id','effective_model','effective_effort','backend_version','method_hash','source_type','curriculum_hash','scope_id'):
        require(bool(expected.get(key)) and record.get(key)==expected[key], 'level binding mismatch: '+key)
    require(record['role_id'] in ROLES and record['effective_effort']=='high', 'invalid role or effort')
    level=record.get('level'); minimum=expected.get('minimum_level')
    require(type(level) is int and type(minimum) is int and 1<=minimum<=level<=6, 'level insufficient or invalid')
    require(record.get('status')=='VERIFIED', 'level not current')
    require(record.get('producer_invocation') and record.get('reviewer_invocation') and record['producer_invocation']!=record['reviewer_invocation'], 'independent review absent')
    require(record.get('review_verified') is True, 'review unverified')
    evidence=record.get('level_evidence',{})
    for i in range(1,level+1):
        item=evidence.get(str(i),{})
        require(item.get('controller_verified') is True and item.get('verdict')=='pass', f'level {i} not verified')
        proofs=item.get('proofs',{})
        require(all(proofs.get(k) for k in LEVEL_FIELDS[i]), f'level {i} evidence missing')
    if level==6:
        contexts=record.get('transfer_context_ids',[])
        require(len(set(contexts))>=2 and all(contexts), 'Master transfer contexts absent')
        expert=record.get('expert_review_invocation')
        require(expert and expert not in (record['producer_invocation'],record['reviewer_invocation']) and record.get('expert_review_verified') is True, 'independent expert critique absent')
    return True

def check_expert_binding(route, level, learning, expected):
    """Call for active production tasks alongside P and broker checks. Expected comes from locked plan."""
    check_route(route,expected)
    check_level(level,expected)
    check_learning(learning,expected)
    require(set(expected.get('module_ids',[])) and set(expected['module_ids'])<=MODULES, 'active module binding absent')
    require(expected['minimum_level']>=3, 'production requires at least Professional target')
    return True
```

## Embedded: runtime/test_expert_gate.py
```python
import copy, unittest
from expert_gate import *

class ExpertTests(unittest.TestCase):
    def setUp(self):
        self.expected=dict(need_id='need',role_id='R08',module_ids=['C14'],curriculum_hash='curriculum',learning_needed=True,effective_model='fixture-model',effective_effort='high',backend_version='fixture-1',method_hash='method',source_type='fixture',scope_id='scope',minimum_level=3)
        self.route=dict(self.expected,controller_verified=True,pinterest_status='ACCESSED',query_terms=['easing'],attempts=['fixture-attempt'],pinterest_source_refs=['fixture-pin'])
        self.level=dict(self.expected,controller_verified=True,level=3,status='VERIFIED',producer_invocation='p',reviewer_invocation='r',review_verified=True,level_evidence={str(i):{'controller_verified':True,'verdict':'pass','proofs':{k:'fixture-evidence' for k in LEVEL_FIELDS[i]}} for i in range(1,4)})
        self.learning=dict(self.expected,controller_verified=True,status='VERIFIED',practical_test_passed=True,actual_test_evidence_refs=['fixture'],review_verified=True,producer_invocation='p',reviewer_invocation='r')
    def test_registry(self): self.assertTrue(check_registry(list(ROLES),list(MODULES),list(OPS)))
    def test_missing_role(self):
        with self.assertRaises(ExpertRejected): check_registry(list(ROLES-{'R28'}),list(MODULES),list(OPS))
    def test_valid_binding(self): self.assertTrue(check_expert_binding(self.route,self.level,self.learning,self.expected))
    def test_missing_pinterest(self):
        self.route.pop('pinterest_source_refs')
        with self.assertRaises(ExpertRejected): check_route(self.route,self.expected)
    def test_blocked_with_reason(self):
        self.route.update(pinterest_status='ACCESS_BLOCKED',supplement_reason='fixture',supplement_source_refs=['docs'])
        self.assertTrue(check_route(self.route,self.expected))
    def test_blocked_no_attempt(self):
        self.route.update(pinterest_status='ACCESS_BLOCKED',supplement_reason='fixture',limitation_refs=['blocked'],attempts=[])
        with self.assertRaises(ExpertRejected): check_route(self.route,self.expected)
    def test_cache_stale(self):
        self.route.update(pinterest_status='CACHE_REUSED',pinterest_lesson_refs=['old'],cache_scope_verified=False)
        with self.assertRaises(ExpertRejected): check_route(self.route,self.expected)
    def test_direct_authority(self):
        self.route.update(pinterest_status='DIRECT_AUTHORITY',supplement_reason='exact API',supplement_source_refs=['docs'])
        self.assertTrue(check_route(self.route,self.expected))
    def test_skip_needed(self):
        self.route['pinterest_status']='NOT_NEEDED'
        with self.assertRaises(ExpertRejected): check_route(self.route,self.expected)
    def test_unresolved(self):
        self.route['unresolved_required_claims']=['unit']
        with self.assertRaises(ExpertRejected): check_route(self.route,self.expected)
    def test_wrong_module(self):
        self.route['module_ids']=['M11']
        with self.assertRaises(ExpertRejected): check_route(self.route,self.expected)
    def test_wrong_role(self):
        self.level['role_id']='R14'
        with self.assertRaises(ExpertRejected): check_level(self.level,self.expected)
    def test_stale_curriculum(self):
        self.level['curriculum_hash']='old'
        with self.assertRaises(ExpertRejected): check_level(self.level,self.expected)
    def test_wrong_effort(self):
        self.level['effective_effort']='low'
        with self.assertRaises(ExpertRejected): check_level(self.level,self.expected)
    def test_forged_review(self):
        self.level['reviewer_invocation']='p'
        with self.assertRaises(ExpertRejected): check_level(self.level,self.expected)
    def test_inflated_master(self):
        self.level['level']=6
        with self.assertRaises(ExpertRejected): check_level(self.level,self.expected)
    def test_master_transfer(self):
        self.level.update(level=6,level_evidence={str(i):{'controller_verified':True,'verdict':'pass','proofs':{k:'fixture' for k in LEVEL_FIELDS[i]}} for i in range(1,7)},transfer_context_ids=['a','b'],expert_review_invocation='x',expert_review_verified=True)
        self.assertTrue(check_level(self.level,self.expected))
        self.level['transfer_context_ids']=['a','a']
        with self.assertRaises(ExpertRejected): check_level(self.level,self.expected)
    def test_production_minimum(self):
        self.expected['minimum_level']=2
        with self.assertRaises(ExpertRejected): check_expert_binding(self.route,self.level,self.learning,self.expected)
    def test_learning_missing(self):
        self.learning['practical_test_passed']=False
        from learning_gate import LearningRejected
        with self.assertRaises(LearningRejected): check_expert_binding(self.route,self.level,self.learning,self.expected)
if __name__=='__main__': unittest.main()
```


---

# FINAL DIRECTIVE — EXECUTE, PROVE, REVIEW, PRESERVE
Bắt đầu ở CORE/Runtime_Implementation.md, L00–L09, X00–X11 và P00, không chạy bypass O-only; áp dụng bridge B1 và cả năm test suites. Mọi lần dispatch dùng role/method/plan đã khóa, model High đúng lane, artifact evidence và reviewer tách biệt. Chủ động đề xuất và thực thi trong scope, không tự bỏ gate hoặc duyệt thay user. Bàn giao sản phẩm thật và hình ảnh/đoạn video/đồ thị/âm thanh trích từ nguồn thật, không chỉ mô tả bằng chữ. Bản sửa không vượt rubric thì giữ baseline; không gọi candidate tệ hơn là nâng cấp. Khi không có tool/rights/host enforcement hoặc không thể xem/nghe thật, nói đúng giới hạn và không đánh dấu pass. Không hứa làm nền. Một file Markdown là nguồn bootstrap duy nhất; hệ thống thật chỉ được công nhận sau kiểm thử tại môi trường người dùng.
