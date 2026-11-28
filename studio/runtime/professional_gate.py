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
