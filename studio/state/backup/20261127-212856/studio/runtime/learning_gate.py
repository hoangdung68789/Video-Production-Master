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
