> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: RUNTIME/Learning_Gate.md -->
# Executable learning and response gate — seed
Trích xuất đúng hai Python blocks dưới thành `runtime/learning_gate.py` và `runtime/test_learning_gate.py`. Seed learning gốc: chạy cùng ba suite kế thừa (với Elite, chạy thêm test_expert_gate theo X11): `python -m unittest -v test_professional_gate test_orchestrator test_studio_runtime test_learning_gate` trong runtime directory. Đây là validator record tổng hợp; không tự xác thực rights, ngôn ngữ, chất lượng video, source access, review hoặc host identity. Trusted controller phải xác minh semantic evidence, quyền và file/hash trước khi gọi; không cho worker tự set verified flags. Không dùng các record tổng hợp trong test làm chứng cứ đã học hoặc đã dựng.

## Embedded: runtime/learning_gate.py
```python
"""Record checks for the trusted controller, not a rights verifier or media inspector."""

class LearningRejected(ValueError):
    pass

def require(ok, reason):
    if not ok:
        raise LearningRejected(reason)

def check_resource(record, use):
    require(record.get('controller_verified') is True, 'unverified resource record')
    require(bool(record.get('resource_id')) and bool(record.get('origin')), 'resource identity absent')
    status = record.get('rights_status')
    require(status in ('OWNER_ATTESTED', 'LICENSE_VERIFIED', 'REFERENCE_ONLY'), 'resource rights unresolved')
    require(use in record.get('allowed_uses', []), 'resource use out of scope')
    if status == 'REFERENCE_ONLY':
        require(use in ('research', 'analysis', 'link'), 'reference-only resource cannot be incorporated')
    if status == 'OWNER_ATTESTED':
        require(bool(record.get('owner_attestation_ref')), 'owner attestation absent')
    if status == 'LICENSE_VERIFIED':
        require(bool(record.get('license_ref')), 'license reference absent')
    return True

def check_term(record):
    require(record.get('controller_verified') is True, 'term not verified by controller')
    require(record.get('status') == 'VERIFIED', 'term not verified as professional terminology')
    for key in ('term_id', 'canonical_en', 'vietnamese_explanation', 'definition', 'source_ref', 'checked_date', 'context'):
        require(bool(record.get(key)), 'missing term field: ' + key)
    require(record.get('source_access_verified') is True, 'terminology source not accessed')
    return True

def check_learning(record, expected):
    require(record.get('controller_verified') is True, 'unverified competency record')
    for key in ('role_id', 'effective_model', 'effective_effort', 'backend_version', 'method_hash', 'source_type'):
        require(bool(expected.get(key)) and record.get(key) == expected[key], 'competency mismatch: ' + key)
    require(record['effective_effort'] == 'high', 'wrong effort')
    require(record.get('status') == 'VERIFIED' and record.get('practical_test_passed') is True, 'practical test absent or failed')
    require(bool(record.get('actual_test_evidence_refs')), 'actual test evidence absent')
    require(record.get('review_verified') is True, 'review missing')
    require(bool(record.get('producer_invocation')) and bool(record.get('reviewer_invocation')) and record['producer_invocation'] != record['reviewer_invocation'], 'review not separated')
    if expected.get('creative_required'):
        require(record.get('creative_review') == 'pass', 'creative review missing or failed')
    return True

def check_response(record):
    require(record.get('controller_verified') is True, 'unverified report record')
    require(record.get('language') == 'vi' and record.get('language_review_verified') is True, 'Vietnamese report review missing')
    require(bool(record.get('claims')), 'claim list absent')
    for claim in record['claims']:
        mode = claim.get('kind')
        require(mode in ('research', 'proposal', 'execution', 'measurement', 'explanation', 'limitation'), 'unknown claim type')
        ev = claim.get('evidence', [])
        require(bool(ev), 'claim lacks evidence or explicit limitation')
        for item in ev:
            require(item.get('kind') in ('SOURCE_REFERENCE', 'SCHEMATIC', 'FIXTURE', 'ACTUAL_ARTIFACT', 'MEASUREMENT', 'LIMITATION'), 'unknown evidence kind')
            require(bool(item.get('ref')) and item.get('controller_verified') is True, 'evidence reference unverified')
        kinds = {e['kind'] for e in ev}
        if mode == 'execution':
            require('ACTUAL_ARTIFACT' in kinds, 'execution claim lacks actual artifact')
        if mode == 'measurement':
            require('MEASUREMENT' in kinds, 'measurement claim lacks measured data')
        if mode == 'research':
            require('SOURCE_REFERENCE' in kinds, 'research claim lacks inspected source')
        if mode == 'limitation':
            require('LIMITATION' in kinds, 'limitation not explicit')
    return True
```

## Embedded: runtime/test_learning_gate.py
```python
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
```

---

