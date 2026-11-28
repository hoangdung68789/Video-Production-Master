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
