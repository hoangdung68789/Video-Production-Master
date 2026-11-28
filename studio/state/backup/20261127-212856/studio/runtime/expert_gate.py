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
