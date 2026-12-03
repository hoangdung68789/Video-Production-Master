"""Codex-only adapter over the existing Studio OS store; isolated Codex tables, no global checkpoint or permit minting.

Hooks are guardrails for covered tools, not an OS sandbox or authenticated approval broker.
All writable working state is isolated in codex_events/codex_leases in the same studio.db.
"""
import argparse
import contextlib
import hashlib
import json
import re
import shlex
import sqlite3
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIELDS = {'objective', 'owner_requests', 'current_task', 'in_progress', 'progress', 'done', 'not_done',
          'owner_decisions', 'approved_plan', 'method', 'scope', 'protected', 'unapproved', 'rejected',
          'issues', 'agents', 'modules', 'resources', 'artifacts', 'baseline', 'next_action', 'next_steps', 'preconditions'}
MODES = {
    'QUESTION': [], 'PROPOSAL': [], 'READ_ONLY_ANALYSIS': [],
    'SYSTEM_CHANGE': ['04_ARCHITECTURE_CONFIG_DEPLOYMENT.md', '03_ACCEPTANCE.md'],
    'NEW_PRODUCTION': ['domains/D03_WORKFLOW_APPROVAL_QC.md', 'domains/D04_RESEARCH_FOOTAGE_RESTORATION.md'],
    'TARGETED_REVISION': ['domains/D03_WORKFLOW_APPROVAL_QC.md', 'domains/D05_TIMELINE.md'],
    'AUTHORIZED_PROTOTYPE': ['domains/D03_WORKFLOW_APPROVAL_QC.md'],
    'KNOWLEDGE_MAINTENANCE': ['domains/D01_ACADEMY_KNOWLEDGE.md'],
    'CONTEXT_MAINTENANCE': ['domains/D01_ACADEMY_KNOWLEDGE.md']}


class Rejected(ValueError):
    pass


def require(condition, reason):
    if not condition:
        raise Rejected(reason)


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(value):
    return hashlib.sha256(encoded(value).encode()).hexdigest()


def filehash(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def ident(value):
    require(isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_.-]{1,128}', value), 'ID không hợp lệ')
    return 'codex:' + value


class Adapter:
    def __init__(self, root=ROOT, db=None):
        self.root = Path(root).resolve()
        self.db = Path(db or self.root / 'studio/state/ledger/studio.db').resolve()

    @contextlib.contextmanager
    def connection(self, write=False):
        require(self.db.is_file(), 'Không có store chung; adapter không tự tạo DB')
        c = sqlite3.connect(self.db.as_uri() + ('?mode=rw' if write else '?mode=ro'), uri=True, timeout=15, isolation_level=None)
        try:
            c.row_factory = sqlite3.Row
            c.execute('PRAGMA foreign_keys=ON')
            if not write:
                c.execute('PRAGMA query_only=ON')
            require({'events', 'leases'} <= {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}, 'Schema store không tương thích')
            if write:
                require(self.has_state(c), 'Chưa khởi tạo bảng Codex; cần init-state theo contract P0')
                c.execute('BEGIN IMMEDIATE')
            yield c
            if write:
                c.execute('COMMIT')
        except BaseException:
            if write and c.in_transaction:
                c.execute('ROLLBACK')
            raise
        finally:
            c.close()

    def has_state(self, c):
        return {'codex_events','codex_leases'} <= {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}

    def init_state(self):
        """Add only Codex-owned tables; never alter existing table definitions or rows."""
        require(self.db.is_file(), 'Không có store chung; không tạo DB mới')
        with contextlib.closing(sqlite3.connect(self.db.as_uri()+'?mode=rw', uri=True, timeout=15, isolation_level=None)) as c:
            c.execute('PRAGMA foreign_keys=ON')
            require({'events','leases'} <= {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}, 'Store chung không tương thích')
            c.execute('BEGIN IMMEDIATE')
            try:
                c.execute("""CREATE TABLE IF NOT EXISTS codex_events(
                    id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL,
                    session TEXT NOT NULL CHECK(session LIKE 'codex:%'),
                    field TEXT NOT NULL, text TEXT NOT NULL, text_sha TEXT NOT NULL,
                    evidence TEXT, evidence_sha TEXT,
                    task TEXT NOT NULL CHECK(task LIKE 'codex:%'),
                    source TEXT NOT NULL CHECK(source LIKE 'codex:%'),
                    closed_by INTEGER REFERENCES codex_events(id))""")
                c.execute("""CREATE TABLE IF NOT EXISTS codex_leases(
                    task TEXT PRIMARY KEY CHECK(task LIKE 'codex:%'),
                    owner TEXT NOT NULL CHECK(owner LIKE 'codex:%'),
                    token INTEGER NOT NULL, expires INTEGER NOT NULL)""")
                c.execute("CREATE TRIGGER IF NOT EXISTS codex_events_no_update BEFORE UPDATE ON codex_events BEGIN SELECT RAISE(ABORT,'codex_events append-only'); END")
                c.execute("CREATE TRIGGER IF NOT EXISTS codex_events_no_delete BEFORE DELETE ON codex_events BEGIN SELECT RAISE(ABORT,'codex_events append-only'); END")
                c.execute('COMMIT')
            except BaseException:
                c.execute('ROLLBACK')
                raise
        return {'tables':['codex_events','codex_leases'], 'existing_tables_altered':False, 'new_database_created':False}

    def canonical(self):
        base = self.root / 'studio/os'
        manifest = base / 'MANIFEST.json'
        data = json.loads(manifest.read_text(encoding='utf-8'))
        for item in data['files']:
            p = (base / item['path']).resolve()
            require(p.is_relative_to(base.resolve()) and p.is_file(), 'Module thiếu/ngoài canonical')
            h = hashlib.sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest()
            require(h == item['sha256'], 'Canonical lệch hash: ' + item['path'])
        return hashlib.sha256(manifest.read_bytes().replace(b'\r\n', b'\n')).hexdigest()

    def _insert(self, c, task, session, field, value, kind, evidence=None):
        require(task.startswith('codex:') and session.startswith('codex:') and field in FIELDS, 'Sai namespace/trường')
        body = encoded(value)
        ep = str(evidence) if evidence else None
        eh = filehash(Path(ep)) if ep else None
        return c.execute('INSERT INTO codex_events(ts,session,field,text,text_sha,evidence,evidence_sha,task,source) VALUES(?,?,?,?,?,?,?,?,?)',
                         (int(time.time()), session, field, body, hashlib.sha256(body.encode()).hexdigest(), ep, eh, task, 'codex:' + kind)).lastrowid

    def _owner(self, c, task, session, token=None):
        row = c.execute('SELECT owner,token,expires FROM codex_leases WHERE task=?', (task,)).fetchone()
        require(row and row['owner'] == session and row['expires'] > int(time.time()), 'Task không có lease còn hiệu lực của phiên Codex này')
        if token is not None:
            require(row['token'] == int(token), 'Fencing token đã cũ')
        return row['token']

    def _binding(self, c, session):
        if not self.has_state(c):
            return None
        row = c.execute("SELECT * FROM codex_events WHERE session=? AND source='codex:binding' ORDER BY id DESC LIMIT 1", (session,)).fetchone()
        if row:
            lease = c.execute('SELECT * FROM codex_leases WHERE task=?', (row['task'],)).fetchone()
            if lease and lease['owner'] == session and lease['expires'] > int(time.time()) and lease['token'] == json.loads(row['text'])['token']:
                return row
        return None

    def bind(self, task, session, ttl=3600):
        task, session = ident(task), ident(session)
        require(0 < ttl <= 3600, 'TTL không hợp lệ')
        with self.connection(True) as c:
            old = c.execute('SELECT * FROM codex_leases WHERE task=?', (task,)).fetchone()
            require(not old or old['owner'] == session or old['expires'] <= int(time.time()), 'Task đang thuộc phiên khác; cần handoff')
            token = (old['token'] if old else 0) + 1
            c.execute('INSERT INTO codex_leases(task,owner,token,expires) VALUES(?,?,?,?) ON CONFLICT(task) DO UPDATE SET owner=excluded.owner,token=excluded.token,expires=excluded.expires',
                      (task, session, token, int(time.time()) + ttl))
            self._insert(c, task, session, 'current_task', {'task': task, 'token': token}, 'binding')
        return {'task': task, 'session': session, 'token': token, 'permission': 'working-state only; not production approval'}

    def release(self, task, session, token=None):
        task, session = ident(task), ident(session)
        with self.connection(True) as c:
            self._owner(c, task, session, token)
            c.execute('UPDATE codex_leases SET expires=0 WHERE task=? AND owner=?', (task, session))
            self._insert(c, task, session, 'agents', {'action': 'release'}, 'lease')

    def handoff(self, task, session, to, token):
        task, session, to = ident(task), ident(session), ident(to)
        require(session != to, 'Không handoff về cùng phiên')
        with self.connection(True) as c:
            old = self._owner(c, task, session, token)
            c.execute('UPDATE codex_leases SET owner=?,token=?,expires=? WHERE task=?', (to, old + 1, int(time.time()) + 3600, task))
            self._insert(c, task, to, 'current_task', {'task': task, 'token': old + 1, 'from': session}, 'binding')
            self._insert(c, task, to, 'preconditions', {'state': 'RECOVERY_REQUIRED', 'reason': 'handoff'}, 'recovery')
        return {'task': task, 'owner': to, 'token': old + 1}

    def note(self, task, session, field, value, token=None, evidence=None):
        require(field in FIELDS, 'Không ghi preference/policy hoặc trường ngoài contract')
        ep = self.path(evidence) if evidence else None
        require(field != 'done' or (ep and ep.is_file()), 'Ghi done cần file bằng chứng')
        with self.connection(True) as c:
            task, session = ident(task), ident(session)
            self._owner(c, task, session, token)
            return self._insert(c, task, session, field, value, 'note', ep)

    def path(self, name):
        p = (self.root / name).resolve()
        require(p.is_relative_to(self.root) and p != self.root, 'Đường dẫn nằm ngoài workspace')
        return p

    def _notes(self, c, task):
        rows = c.execute("SELECT * FROM codex_events WHERE task=? AND source='codex:note' ORDER BY id", (task,)).fetchall()
        fields = {}
        for row in rows:
            require(hashlib.sha256(row['text'].encode()).hexdigest() == row['text_sha'], 'Event hỏng hash')
            fields[row['field']] = {'event_id': row['id'], 'value': json.loads(row['text']), 'evidence': row['evidence'], 'evidence_sha': row['evidence_sha']}
        return fields, rows

    def checkpoint(self, task, session, trigger='manual', token=None):
        ch = self.canonical()
        task, session = ident(task), ident(session)
        with self.connection(True) as c:
            tok = self._owner(c, task, session, token)
            fields, rows = self._notes(c, task)
            require({'objective', 'in_progress', 'next_action'} <= fields.keys(), 'Cần objective, in_progress, next_action trước checkpoint')
            parent = c.execute("SELECT id FROM codex_events WHERE task=? AND source='codex:checkpoint' ORDER BY id DESC LIMIT 1", (task,)).fetchone()
            snap = {'schema': 'studio.codex.checkpoint/1', 'task': task, 'session': session, 'canonical_sha256': ch,
                    'fields': fields, 'covered_note_id': max((row['id'] for row in rows), default=0), 'parent_event': parent[0] if parent else None,
                    'fencing_token': tok, 'trigger': trigger}
            value = {'snapshot': snap, 'sha256': digest(snap)}
            eid = self._insert(c, task, session, 'progress', value, 'checkpoint')
        with self.connection() as c:
            check = json.loads(c.execute('SELECT text FROM codex_events WHERE id=?', (eid,)).fetchone()[0])
            require(check['sha256'] == digest(check['snapshot']), 'Checkpoint read-back không khớp')
        return {'event_id': eid, 'ack': value['sha256'], 'snapshot': snap}

    def recover(self, task):
        task = ident(task)
        with self.connection() as c:
            row = c.execute("SELECT * FROM codex_events WHERE task=? AND source='codex:checkpoint' ORDER BY id DESC LIMIT 1", (task,)).fetchone()
            require(row is not None, 'Task Codex chưa có checkpoint')
            checkpoint_id = row['id']
            require(hashlib.sha256(row['text'].encode()).hexdigest() == row['text_sha'], 'Event checkpoint hỏng hash')
            value = json.loads(row['text'])
            require(value['sha256'] == digest(value['snapshot']), 'Checkpoint hỏng hash')
            snap = value['snapshot']
            require(snap['task'] == task and snap['canonical_sha256'] == self.canonical(), 'Task/canonical lệch checkpoint')
            fields, rows = self._notes(c, task)
            require(not any(row['id'] > snap['covered_note_id'] for row in rows), 'Có note mới sau checkpoint; đối chiếu rồi checkpoint lại')
            for field in snap['fields'].values():
                if field['evidence']:
                    ep = self.path(field['evidence'])
                    require(ep.is_file() and filehash(ep) == field['evidence_sha'], 'Bằng chứng đã đổi hoặc mất')
        return {'event_id': checkpoint_id,
                'ack': value['sha256'], 'snapshot': snap, 'verified_files': True, 'approval_granted': False}

    def verify_recovery(self, task, session, ack, token=None):
        result = self.recover(task)
        require(ack == result['ack'], 'Ack không khớp checkpoint')
        with self.connection(True) as c:
            self._owner(c, ident(task), ident(session), token)
            latest = c.execute("SELECT text FROM codex_events WHERE task=? AND source='codex:checkpoint' ORDER BY id DESC LIMIT 1", (ident(task),)).fetchone()
            require(json.loads(latest[0])['sha256'] == ack, 'Checkpoint đã đổi trong khi verify')
            covered = json.loads(latest[0])['snapshot']['covered_note_id']
            newest = c.execute("SELECT COALESCE(MAX(id),0) FROM codex_events WHERE task=? AND source='codex:note'", (ident(task),)).fetchone()[0]
            require(newest <= covered, 'Note đã đổi trong khi verify')
            self._insert(c, ident(task), ident(session), 'preconditions', {'state': 'RECOVERY_VERIFIED', 'ack': ack}, 'recovery')
        return {'state': 'RECOVERY_VERIFIED', 'ack': ack, 'approval_granted': False}

    def require_recovery(self, session, reason):
        session = ident(session)
        with self.connection(True) as c:
            row = self._binding(c, session)
            if row:
                self._owner(c, row['task'], session)
                self._insert(c, row['task'], session, 'preconditions', {'state': 'RECOVERY_REQUIRED', 'reason': reason}, 'recovery')

    def prefs(self):
        with self.connection() as c:
            return [dict(r) for r in c.execute("SELECT id,text FROM events WHERE field='preferences' AND closed_by IS NULL AND source<>'close' ORDER BY id")]

    def role(self, role_id):
        require(re.fullmatch(r'R\d\d', role_id), 'Role ID không hợp lệ')
        with self.connection() as c:
            dossier = c.execute('SELECT * FROM role_dossier WHERE role_id=? ORDER BY rev DESC LIMIT 1', (role_id,)).fetchone()
            require(dossier is not None, 'Role không có trong registry')
            lessons = [dict(r) for r in c.execute("SELECT n.id,n.label,n.ref,n.status FROM kg_edge e JOIN kg_node n ON n.id=e.src WHERE e.type='USED_BY' AND e.dst=? AND e.status='verified' AND n.status='verified' AND e.scope IS NULL ORDER BY n.id", (role_id,))]
            # Approved reference knowledge stays separate from verified lessons.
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
            comp = [dict(r) for r in c.execute('SELECT skill_id,level,evaluator FROM competency WHERE role_id=? AND id NOT IN (SELECT supersedes FROM competency WHERE supersedes IS NOT NULL)', (role_id,))]
            card = self.path(dossier['card_ref'].split('#')[0]).read_text(encoding='utf-8')
            m = re.search(r'^## ' + role_id + r' — .*?\n(.*?)(?=^## R\d\d — |\Z)', card, re.M | re.S)
            require(m is not None, 'Không resolve được thẻ vai')
            body = m[1].split('\n---')[0].strip()
            require(hashlib.sha256(body.encode()).hexdigest() == dossier['card_sha'], 'Thẻ vai đã đổi; cần revalidation')
            return {'role': role_id, 'card_ref': dossier['card_ref'], 'card_sha': dossier['card_sha'], 'status': dossier['status'], 'lessons': lessons, 'reference_lessons': reference_lessons, 'competency': comp or 'UNASSESSED', 'mastery_claimed': False}

    def context(self, session=None):
        result = {'canonical': 'studio/os/01_CORE.md', 'index': 'studio/os/00_INDEX.md', 'manifest_sha256': self.canonical(),
                  'codex_entrypoint': '.codex/STUDIO_CODEX.md', 'routing_skill': '.codex/skills/studio-os-codex/SKILL.md',
                  'preferences': self.prefs(), 'shared_notebook': 'studio/state/SESSION_NOTEBOOK.md (read-only projection; check shared newer events)', 'codex_state_tables': ['codex_events','codex_leases'],
                  'enforcement': 'guardrail; no production or authenticated approval claim'}
        if session:
            with self.connection() as c:
                row = self._binding(c, ident(session))
                if row:
                    result['task'] = row['task']
                    result['fields'] = self._notes(c, row['task'])[0]
        return result

    def _write_scope(self, session):
        with self.connection() as c:
            owner = ident(session)
            row = self._binding(c, owner)
            require(row is not None, 'Chưa bind task; chỉ đọc')
            self._owner(c, row['task'], owner, json.loads(row['text'])['token'])
            rr = c.execute("SELECT text FROM codex_events WHERE session=? AND task=? AND source='codex:recovery' ORDER BY id DESC LIMIT 1", (owner, row['task'])).fetchone()
            require(not rr or json.loads(rr[0])['state'] == 'RECOVERY_VERIFIED', 'Cần recover và verify-recovery trước ghi')
            fields, _ = self._notes(c, row['task'])
            scope = fields.get('scope', {}).get('value')
            require(isinstance(scope, dict) and scope.get('mode') == 'SYSTEM_CHANGE' and scope.get('allowed_paths') == ['.codex/**'], 'P0 chỉ cho bảo trì .codex theo scope đã ghi')
            require('owner_decisions' in fields, 'Thiếu tham chiếu OWNER đã duyệt; adapter không tự cấp approval')
        self.canonical()

    def guard(self, event):
        tool = event.get('tool_name', '')
        inp = event.get('tool_input') or {}
        sid = event.get('session_id', '')
        cwd = Path(event.get('cwd') or self.root).resolve()
        require(cwd == self.root or cwd.is_relative_to(self.root), 'Hook chỉ áp dụng workspace đã cài')
        if tool in {'Read', 'Glob', 'Grep', 'read_file', 'view_image', 'functions.view_image', 'update_plan', 'clock__curr_time', 'mcp__codex_app__update_running_summary'}:
            return 'read-only observation'
        if tool in {'apply_patch', 'Write', 'Edit', 'MultiEdit', 'NotebookEdit'}:
            self._write_scope(sid)
            if tool == 'apply_patch':
                patch = inp.get('command') or inp.get('patch') or ''
                names = re.findall(r'^\*\*\* (?:Add File|Update File|Delete File|Move to): (.+)$', patch, re.M)
                require(names, 'Không resolve được đường dẫn patch')
            else:
                names = [inp.get('file_path') or inp.get('notebook_path') or '']
            for name in names:
                require(name and self.path(name).is_relative_to(self.root / '.codex'), 'Codex P0 không được sửa tệp của host khác hoặc runtime chung')
            return 'scoped .codex edit; host permissions still apply'
        if tool in {'Bash', 'PowerShell', 'exec_command', 'functions.exec_command'}:
            cmd = inp.get('command') or inp.get('cmd') or ''
            require(isinstance(cmd, str) and not re.search(r'[;&`<>\n\r$]', cmd), 'Lệnh shell ghép/động không thuộc đường đã kiểm')
            for part in cmd.split('|'):
                words = shlex.split(part.strip(), posix=False)
                require(words, 'Lệnh rỗng')
                exe = words[0].strip('"\'').replace('\\', '/').rsplit('/', 1)[-1].lower()
                if exe in {'python', 'python.exe'}:
                    clean = [w.strip('"\'') for w in words]
                    scripts = [i for i, w in enumerate(clean) if w.lower().endswith('.py')]
                    require(len(scripts) == 1 and '-c' not in clean and '-m' not in clean, 'Chỉ cho shell Python qua adapter')
                    i = scripts[0]
                    require(all(w in {'-B', '-X', 'utf8', '-I'} for w in clean[1:i]), 'Cờ Python ngoài allowlist')
                    script = self.path(clean[i]); tail = clean[i+1:]
                    if script == self.root / '.codex/studio/codex_adapter.py':
                        require(tail and tail[0] in {'context','prefs','role','route','status','bind','note','checkpoint','recover','verify-recovery','handoff','release','verify-preview'}, 'Thao tác adapter không được phép')
                    elif script == self.root / '.codex/studio/isolation.py':
                        require(tail == ['verify'], 'Chỉ đọc isolation verify; không tự đổi baseline')
                    elif script == self.root / '.codex/studio/test_codex_adapter.py':
                        require(not tail, 'Chỉ chạy fixture đã kiểm; không thêm tham số')
                    elif script == self.root / 'studio/os/tools/verify_studio_os.py':
                        require(tail and tail[0] in {'verify','bootstrap'}, 'Không cho reconstruct ghi nguồn qua hook')
                    else:
                        raise Rejected('Python script ngoài adapter/diagnostics đã kiểm')
                elif exe == 'git':
                    require(len(words) > 1 and words[1] in {'status','diff','log','show','ls-files'}, 'Git mutation bị chặn')
                    require(not any(x.startswith(('--output', '--ext-diff', '--textconv', '--exec-path')) for x in words), 'Git side effect bị chặn')
                elif exe in {'rg', 'rg.exe'}:
                    require(not any(x.startswith(('--pre', '--hostname-bin')) for x in words), 'rg external command không được phép')
                else:
                    require(exe in {'get-content','get-item','get-childitem','get-filehash','test-path','select-object','select-string'}, 'Shell chưa có adapter xác minh; không suy ra chỉ-đọc')
            return 'known read/adapter command'
        raise Rejected('Tool chưa có coverage trong adapter Codex; không dùng để ghi hoặc sửa qua host khác')


def hook(adapter, event):
    name = event.get('hook_event_name', '')
    sid = event.get('session_id', '')
    # A linked worktree may discover the main checkout hook; never mutate or govern it implicitly.
    cwd = Path(event.get('cwd') or adapter.root).resolve()
    if not (cwd == adapter.root or cwd.is_relative_to(adapter.root)) or cwd.is_relative_to(adapter.root / '.claude'):
        return {}
    if name == 'PreToolUse':
        try:
            why = adapter.guard(event)
            return {'hookSpecificOutput': {'hookEventName': name, 'additionalContext': 'Codex Studio: ' + why}}
        except Exception as e:
            return {'hookSpecificOutput': {'hookEventName': name, 'permissionDecision': 'deny', 'permissionDecisionReason': str(e)}}
    if name in {'SessionStart', 'UserPromptSubmit', 'SubagentStart'}:
        if name == 'SessionStart' and event.get('source', 'startup') != 'startup':
            adapter.require_recovery(sid, event.get('source'))
        ctx = adapter.context(sid)
        prefs = '\n'.join('#' + str(p['id']) + ' ' + ' '.join(p['text'].split())[:150] for p in ctx['preferences'])
        text = ('STUDIO OS / CODEX ONLY. Đọc .codex/STUDIO_CODEX.md và .codex/skills/studio-os-codex/SKILL.md; '
                'đọc thật studio/os/01_CORE.md, tra studio/os/00_INDEX.md. Không sửa AGENTS.md, .claude, .agents, '
                'CLAUDE.md, GEMINI.md hoặc runtime chung. Một store studio.db; note/checkpoint của Codex ở bảng codex_events, khóa ở codex_leases, '
                'không phải global checkpoints. Bản ghi/memory không cấp approval. Model từ hook: ' + str(event.get('model', 'UNVERIFIED')) +
                '; effort hiệu lực: UNVERIFIED nếu host không cấp receipt. Session: ' + sid + '.\n'
                'Preference bên dưới được rút gọn; đọc đủ bằng python -B -X utf8 .codex/studio/codex_adapter.py prefs.\n' + prefs)
        if 'task' in ctx:
            text += '\nTask đang bind: ' + ctx['task'] + '. Đọc context/recover để lấy objective, decisions, next_action mới nhất.'
        else:
            text += '\nPhiên chưa bind task: mặc định chỉ đọc. Không tự resume job của Claude/Antigravity.'
        return {'hookSpecificOutput': {'hookEventName': name, 'additionalContext': text}}
    if name == 'PostCompact':
        adapter.require_recovery(sid, 'PostCompact')
    if name in {'PreCompact', 'Stop', 'PostToolUse', 'SubagentStop'}:
        with adapter.connection() as c:
            row = adapter._binding(c, ident(sid))
        if row:
            task = row['task'].removeprefix('codex:')
            try:
                adapter.checkpoint(task, sid, name)
            except Exception:
                adapter.require_recovery(sid, 'checkpoint failed: ' + name)
                raise
    return {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    for action in ['context','status','prefs','role','route','bind','note','checkpoint','recover','verify-recovery','handoff','release','verify-preview','hook','init-state']:
        p = sub.add_parser(action)
        if action == 'role': p.add_argument('role_id')
        elif action == 'route': p.add_argument('mode', choices=MODES)
        elif action == 'verify-preview': p.add_argument('path')
        elif action in {'hook','init-state'}: pass
        elif action == 'prefs': pass
        else:
            p.add_argument('--session', required=action not in {'context','status','recover'})
            if action not in {'context','status'}: p.add_argument('--task', required=True)
            if action in {'note','checkpoint','verify-recovery','handoff','release'}: p.add_argument('--token', type=int, required=True)
            if action == 'note':
                p.add_argument('--field', required=True, choices=sorted(FIELDS)); p.add_argument('--text', required=True); p.add_argument('--json', action='store_true'); p.add_argument('--evidence')
            if action == 'verify-recovery': p.add_argument('--ack', required=True)
            if action == 'handoff': p.add_argument('--to', required=True)
    args = parser.parse_args()
    adapter = Adapter()
    try:
        if args.action == 'hook':
            event = json.loads(sys.stdin.buffer.read().decode('utf-8'))
            try:
                result = hook(adapter, event)
            except Exception as e:
                if event.get('hook_event_name') in {'PreCompact','PostCompact','SessionStart'}:
                    result = {'continue': False, 'stopReason': str(e)}
                else:
                    result = {'systemMessage': 'Codex Studio: ' + str(e)}
        elif args.action == 'init-state': result = adapter.init_state()
        elif args.action in {'context','status'}: result = adapter.context(args.session)
        elif args.action == 'prefs': result = adapter.prefs()
        elif args.action == 'role': result = adapter.role(args.role_id)
        elif args.action == 'route': result = ['studio/os/01_CORE.md', 'studio/os/00_INDEX.md'] + ['studio/os/' + n for n in MODES[args.mode]]
        elif args.action == 'bind': result = adapter.bind(args.task, args.session)
        elif args.action == 'note': result = {'event_id': adapter.note(args.task, args.session, args.field, json.loads(args.text) if args.json else args.text, args.token, args.evidence)}
        elif args.action == 'checkpoint': result = adapter.checkpoint(args.task, args.session, token=args.token)
        elif args.action == 'recover': result = adapter.recover(args.task)
        elif args.action == 'verify-recovery': result = adapter.verify_recovery(args.task, args.session, args.ack, args.token)
        elif args.action == 'handoff': result = adapter.handoff(args.task, args.session, args.to, args.token)
        elif args.action == 'release': result = adapter.release(args.task, args.session, args.token)
        elif args.action == 'verify-preview':
            import runpy
            check = runpy.run_path(str(adapter.root / 'studio/scripts/hook_luat.py'), run_name='codex_readonly_qc')['ly_do']
            target = adapter.path(args.path)
            require(target.is_file(), 'Không có preview')
            reason = check(str(target))
            require(reason is None, reason)
            result = {'status': 'PASS', 'scope': 'existing role/QC freshness check only; not aesthetic or listening acceptance', 'sha256': filehash(target)}
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (Rejected, ValueError, OSError, sqlite3.Error, KeyError) as e:
        print(json.dumps({'status': 'BLOCKED', 'reason': str(e)}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
