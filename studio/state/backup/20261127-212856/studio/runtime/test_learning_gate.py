import unittest
from learning_gate import check_resource, check_term, check_learning, check_response, LearningRejected

class LearningTests(unittest.TestCase):
    def setUp(self):
        self.resource = dict(controller_verified=True, resource_id='r', origin='owner', rights_status='OWNER_ATTESTED', owner_attestation_ref='event', allowed_uses=['analysis','render'])
        self.term = dict(controller_verified=True, status='VERIFIED', term_id='t', canonical_en='kerning', vietnamese_explanation='khoang cach cap', definition='pair spacing', source_ref='doc', checked_date='2026-11-27', context='typography', source_access_verified=True)
        self.expected = dict(role_id='R14', effective_model='model', effective_effort='high', backend_version='test', method_hash='hash', source_type='fixture', creative_required=True)
        self.learning = dict(self.expected, controller_verified=True, status='VERIFIED', practical_test_passed=True, actual_test_evidence_refs=['test'], review_verified=True, producer_invocation='p', reviewer_invocation='r', creative_review='pass')
    def report(self, kind, evidence):
        return dict(controller_verified=True, language='vi', language_review_verified=True, claims=[dict(kind=kind, evidence=[dict(kind=evidence, ref='fixture-ref', controller_verified=True)])])
    def test_owner_resource(self): self.assertTrue(check_resource(self.resource,'render'))
    def test_outside_scope(self):
        with self.assertRaises(LearningRejected): check_resource(self.resource,'redistribute')
    def test_reference_only(self):
        r=dict(self.resource,rights_status='REFERENCE_ONLY',allowed_uses=['research','render'])
        self.assertTrue(check_resource(r,'research'))
        with self.assertRaises(LearningRejected): check_resource(r,'render')
    def test_unverified_resource(self):
        with self.assertRaises(LearningRejected): check_resource(dict(self.resource,controller_verified=False),'analysis')
    def test_no_attestation(self):
        with self.assertRaises(LearningRejected): check_resource(dict(self.resource,owner_attestation_ref=''),'render')
    def test_term(self): self.assertTrue(check_term(self.term))
    def test_term_unknown(self):
        with self.assertRaises(LearningRejected): check_term(dict(self.term,status='UNVERIFIED'))
    def test_term_source_not_accessed(self):
        with self.assertRaises(LearningRejected): check_term(dict(self.term,source_access_verified=False))
    def test_learning(self): self.assertTrue(check_learning(self.learning,self.expected))
    def test_reading_is_not_practice(self):
        with self.assertRaises(LearningRejected): check_learning(dict(self.learning,practical_test_passed=False),self.expected)
    def test_stale_method(self):
        with self.assertRaises(LearningRejected): check_learning(dict(self.learning,method_hash='old'),self.expected)
    def test_self_review(self):
        with self.assertRaises(LearningRejected): check_learning(dict(self.learning,reviewer_invocation='p'),self.expected)
    def test_creative_unknown(self):
        with self.assertRaises(LearningRejected): check_learning(dict(self.learning,creative_review='unknown'),self.expected)
    def test_explanation(self): self.assertTrue(check_response(self.report('explanation','SCHEMATIC')))
    def test_execution(self): self.assertTrue(check_response(self.report('execution','ACTUAL_ARTIFACT')))
    def test_fixture_not_execution(self):
        with self.assertRaises(LearningRejected): check_response(self.report('execution','FIXTURE'))
    def test_research_not_schematic(self):
        with self.assertRaises(LearningRejected): check_response(self.report('research','SCHEMATIC'))
    def test_measurement(self):
        with self.assertRaises(LearningRejected): check_response(self.report('measurement','SCHEMATIC'))
    def test_language(self):
        with self.assertRaises(LearningRejected): check_response(dict(self.report('explanation','SCHEMATIC'),language='en'))

if __name__ == '__main__': unittest.main()
