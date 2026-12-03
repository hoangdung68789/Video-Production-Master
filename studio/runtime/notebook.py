"""Persistent Session Notebook + Context Recovery (MIG-20261129-02, Dũng duyệt 29/11/2026).

Một store authoritative: SQLite `studio/state/ledger/studio.db` (WAL, synchronous FULL, BEGIN IMMEDIATE).
`studio/state/SESSION_NOTEBOOK.md` chỉ là bản render, sửa tay không đổi store.
Sổ phiên KHÔNG phải approval: approval vẫn chỉ đến từ transcript qua bridge.py.

CLI (chạy từ bất kỳ đâu, Python venv, -I -X utf8):
  notebook.py note <field> "<text>" [--evidence PATH] [--replace] [--task T --token N]
  notebook.py close <event_id> "<lý do>"
  notebook.py checkpoint [--strict] [--trigger TEN]
  notebook.py render
  notebook.py state [--session S]
  notebook.py prefs                           # Preference OWNER còn hiệu lực (ghi: note preferences "...")
  notebook.py recover [--session S]           # in context packet, chuyển RECOVERING
  notebook.py verify-recovery --ack <hash12> [--session S]
  notebook.py lease acquire|release <task> [--owner O]
  notebook.py handoff <task> --to <owner>
  notebook.py hook <user-prompt|session-start|pre-compact|post-compact|subagent-start|subagent-stop|stop|session-end>
"""
import hashlib, json, os, sqlite3, sys, time
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[1]
ROOT = STUDIO.parent
DB = Path(os.environ.get('VPM_NOTEBOOK_DB') or STUDIO / 'state' / 'ledger' / 'studio.db')
MD = Path(os.environ.get('VPM_NOTEBOOK_MD') or STUDIO / 'state' / 'SESSION_NOTEBOOK.md')
ERRLOG = DB.parent / 'notebook_errors.log'

# 24 trường theo yêu cầu nguyên văn của Dũng (mục 2), đúng thứ tự
FIELDS = [('objective', 'Mục tiêu tổng thể của dự án'),
          ('owner_requests', 'Yêu cầu nguyên văn của OWNER còn hiệu lực'),
          ('current_task', 'Nhiệm vụ hiện tại và mục đích'),
          ('in_progress', 'Công việc AI đang thực hiện'),
          ('progress', 'Tiến độ thực tế'),
          ('done', 'Đã hoàn thành + bằng chứng'),
          ('not_done', 'Chưa hoàn thành'),
          ('owner_decisions', 'Quyết định đã chốt với OWNER'),
          ('opus_decisions', 'Quyết định kỹ thuật giao quyền cho Opus'),
          ('approved_plan', 'Kế hoạch đã được phê duyệt'),
          ('method', 'Phương pháp đã thống nhất'),
          ('scope', 'Phạm vi thực thi và giới hạn quyền'),
          ('protected', 'Thành phần phải giữ nguyên'),
          ('unapproved', 'Hành động chưa được phê duyệt'),
          ('rejected', 'Phương án đã loại và lý do'),
          ('issues', 'Vấn đề, lỗi, blocker chưa giải quyết'),
          ('agents', 'Agent đang hoạt động, vai trò, nhiệm vụ, trạng thái'),
          ('modules', 'Module chuyên môn đã truy xuất'),
          ('resources', 'Tài nguyên, công cụ, phương pháp, backend đang dùng'),
          ('artifacts', 'File, timeline, artifact, log, kết quả kiểm thử'),
          ('baseline', 'Baseline, checkpoint, revision, hash, thông tin khôi phục'),
          ('next_action', 'Hành động cụ thể tiếp theo'),
          ('next_steps', 'Các bước tiếp theo và phụ thuộc'),
          ('preconditions', 'Điều kiện trước khi tiếp tục thực thi')]
KEYS = [k for k, _ in FIELDS]
# D1 (Dũng duyệt 29/11): góp ý/sở thích OWNER là record Preference trong store, SessionStart chèn; MEMORY.md chỉ là mục lục
PREF = 'preferences'
ALL = KEYS + [PREF]
# 7 trạng thái của Context Recovery Gate; ánh xạ vào controller có sẵn, không phải state machine thứ hai
STATES = {'CHECKPOINT_PENDING': None, 'CHECKPOINT_VERIFIED': None, 'RECOVERY_REQUIRED': 'BLOCKED',
          'RECOVERING': 'BLOCKED', 'RECOVERY_VERIFIED': None, 'RECOVERY_CONFLICT': 'STALE', 'RECOVERY_BLOCKED': 'BLOCKED'}
MUTATION_OK = {'CHECKPOINT_PENDING', 'CHECKPOINT_VERIFIED', 'RECOVERY_VERIFIED'}


class NotebookError(Exception):
    pass


def require(c, m):
    if not c:
        raise NotebookError(m)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def connect(db=None):
    db = Path(db or DB); db.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(db, timeout=15, isolation_level=None)
    c.execute('PRAGMA journal_mode=WAL'); c.execute('PRAGMA synchronous=FULL'); c.execute('PRAGMA foreign_keys=ON')
    c.executescript('''
    CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY, model TEXT, effort TEXT, source TEXT, started INTEGER, seen INTEGER);
    CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, session TEXT, field TEXT NOT NULL,
        text TEXT NOT NULL, text_sha TEXT NOT NULL, evidence TEXT, evidence_sha TEXT, task TEXT, source TEXT NOT NULL,
        closed_by INTEGER REFERENCES events(id));
    CREATE TABLE IF NOT EXISTS checkpoints(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, session TEXT, trigger TEXT,
        last_event INTEGER NOT NULL, snapshot TEXT NOT NULL, hash TEXT NOT NULL, missing TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS leases(task TEXT PRIMARY KEY, owner TEXT NOT NULL, token INTEGER NOT NULL, expires INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS recovery(session TEXT PRIMARY KEY, state TEXT NOT NULL, reason TEXT, ts INTEGER NOT NULL);
    CREATE TRIGGER IF NOT EXISTS events_append_only BEFORE UPDATE OF ts,session,field,text,text_sha,evidence,evidence_sha,task,source ON events
        BEGIN SELECT RAISE(ABORT,'events append-only'); END;
    CREATE TRIGGER IF NOT EXISTS events_no_delete BEFORE DELETE ON events BEGIN SELECT RAISE(ABORT,'events append-only'); END;
    CREATE TRIGGER IF NOT EXISTS ckpt_immutable BEFORE UPDATE ON checkpoints BEGIN SELECT RAISE(ABORT,'checkpoint immutable'); END;''')
    return c


def txn(c, fn):
    c.execute('BEGIN IMMEDIATE')
    try:
        v = fn(); c.execute('COMMIT'); return v
    except BaseException:
        c.execute('ROLLBACK'); raise


def now():
    return int(time.time())


def _file_sha(p):
    p = Path(p) if Path(p).is_absolute() else ROOT / p
    return sha(p.read_bytes()) if p.is_file() else None


def _set_state(c, session, state, reason):
    require(state in STATES, f'trạng thái lạ {state}')
    c.execute('INSERT INTO recovery VALUES(?,?,?,?) ON CONFLICT(session) DO UPDATE SET state=excluded.state,reason=excluded.reason,ts=excluded.ts',
              (session or '*', state, reason, now()))


def get_state(c, session):
    r = c.execute('SELECT state,reason FROM recovery WHERE session=?', (session or '*',)).fetchone()
    if r:
        return r
    # Sổ chưa có checkpoint nào = chưa có gì để khôi phục (tránh khóa chết lần đầu)
    if not c.execute('SELECT 1 FROM checkpoints LIMIT 1').fetchone():
        return ('CHECKPOINT_PENDING', 'sổ chưa có checkpoint')
    return ('RECOVERY_REQUIRED', 'phiên chưa đăng ký với sổ phiên')


def _check_lease(c, task, token):
    if not task:
        return
    r = c.execute('SELECT owner,token,expires FROM leases WHERE task=?', (task,)).fetchone()
    if r and r[2] > now():
        require(token is not None and int(token) == r[1], f'task {task} đang thuộc {r[0]}; fencing token sai hoặc thiếu')


def note(c, field, text, session=None, evidence=None, replace=False, task=None, token=None, source='ai'):
    require(field in ALL, f'trường lạ {field}; hợp lệ: {", ".join(ALL)}')
    require(text and text.strip(), 'nội dung rỗng')
    if field == 'done':
        require(evidence, 'không được ghi "đã hoàn thành" khi chưa có bằng chứng (--evidence)')
    ev_sha = None
    if evidence:
        ev_sha = _file_sha(evidence)
        require(ev_sha or not (('/' in evidence or '\\' in evidence) and not evidence.startswith('cmd:')),
                f'không thấy file bằng chứng {evidence}')

    def op():
        _check_lease(c, task, token)
        cur = c.execute('INSERT INTO events(ts,session,field,text,text_sha,evidence,evidence_sha,task,source) VALUES(?,?,?,?,?,?,?,?,?)',
                        (now(), session, field, text, sha(text), evidence, ev_sha, task, source))
        nid = cur.lastrowid
        if replace:
            c.execute('UPDATE events SET closed_by=? WHERE field=? AND closed_by IS NULL AND id<>? AND (task IS ? OR ? IS NULL)',
                      (nid, field, nid, task, task))
        st, _ = get_state(c, session)
        if st == 'CHECKPOINT_VERIFIED':
            _set_state(c, session, 'CHECKPOINT_PENDING', f'sự kiện mới #{nid}')
        return nid
    return txn(c, op)


def close(c, eid, reason, session=None):
    def op():
        r = c.execute('SELECT field,closed_by FROM events WHERE id=?', (eid,)).fetchone()
        require(r and r[1] is None, f'sự kiện #{eid} không có hoặc đã đóng')
        cur = c.execute('INSERT INTO events(ts,session,field,text,text_sha,source) VALUES(?,?,?,?,?,?)',
                        (now(), session, r[0], f'[đóng #{eid}] {reason}', sha(reason), 'close'))
        c.execute('UPDATE events SET closed_by=? WHERE id=?', (cur.lastrowid, eid))
        return cur.lastrowid
    return txn(c, op)


def snapshot(c):
    snap = {k: [] for k in ALL}; ever = set()
    for i, ts, f, t, ev, evs, task, src, cb in c.execute(
            'SELECT id,ts,field,text,evidence,evidence_sha,task,source,closed_by FROM events ORDER BY id'):
        ever.add(f)
        if cb is None and src != 'close':
            snap[f].append({'id': i, 'ts': ts, 'text': t, 'evidence': ev, 'evidence_sha': evs, 'task': task})
    snap['agents'] += [{'lease': t, 'owner': o, 'token': tk, 'expires': e}
                       for t, o, tk, e in c.execute('SELECT task,owner,token,expires FROM leases WHERE expires>?', (now(),))]
    return snap, [k for k in KEYS if k not in ever]


def checkpoint(c, session=None, trigger='manual', strict=False):
    def op():
        snap, missing = snapshot(c)
        require(not (strict and missing), f'checkpoint thiếu trường: {", ".join(missing)}')
        last = c.execute('SELECT COALESCE(MAX(id),0) FROM events').fetchone()[0]
        body = json.dumps(snap, ensure_ascii=False, sort_keys=True)
        h = sha(body)
        cid = c.execute('INSERT INTO checkpoints(ts,session,trigger,last_event,snapshot,hash,missing) VALUES(?,?,?,?,?,?,?)',
                        (now(), session, trigger, last, body, h, json.dumps(missing))).lastrowid
        return cid, h, missing
    cid, h, missing = txn(c, op)
    # Kiểm khả năng đọc lại (yêu cầu mục 4): đọc qua kết nối mới, so hash
    c2 = connect(c.execute('PRAGMA database_list').fetchone()[2])
    try:
        body, h2 = c2.execute('SELECT snapshot,hash FROM checkpoints WHERE id=?', (cid,)).fetchone()
    finally:
        c2.close()
    require(h2 == h == sha(body), 'checkpoint đọc lại không khớp hash')
    # checkpoint KHÔNG gỡ được trạng thái khôi phục: chỉ recover + verify-recovery mới đưa về VERIFIED
    if get_state(c, session)[0] in MUTATION_OK:
        txn(c, lambda: _set_state(c, session, 'CHECKPOINT_VERIFIED' if not missing else 'CHECKPOINT_PENDING',
                                  f'checkpoint #{cid}' + (f', thiếu {len(missing)} trường' if missing else '')))
    return cid, h, missing


def latest(c):
    return c.execute('SELECT id,ts,session,trigger,last_event,snapshot,hash,missing FROM checkpoints ORDER BY id DESC LIMIT 1').fetchone()


def render(c, path=None):
    row = latest(c)
    st = c.execute('SELECT session,state,reason FROM recovery ORDER BY ts DESC LIMIT 5').fetchall()
    out = ['# SESSION NOTEBOOK — bản render từ `studio/state/ledger/studio.db` (KHÔNG sửa tay; không phải approval)', '']
    if not row:
        out.append('Chưa có checkpoint.')
    else:
        cid, ts, ses, trig, last, body, h, missing = row
        snap = json.loads(body)
        out += [f'Checkpoint #{cid} · {time.strftime("%d/%m/%Y %H:%M:%S", time.localtime(ts))} · trigger `{trig}` · '
                f'sự kiện tới #{last} · hash `{h[:12]}`', '']
        if json.loads(missing):
            out += [f'**Trường chưa từng ghi:** {", ".join(json.loads(missing))}', '']
        for k, label in FIELDS:
            out.append(f'## {KEYS.index(k) + 1}. {label}')
            items = snap.get(k, [])
            out += [f'- #{e.get("id", "-")} {e.get("text") or json.dumps(e, ensure_ascii=False)}'
                    + (f' — bằng chứng `{e["evidence"]}`' + (f' sha `{e["evidence_sha"][:12]}`' if e.get('evidence_sha') else '') if e.get('evidence') else '')
                    for e in items] or ['- (trống)']
            out.append('')
    out += ['## Preference của OWNER (record có phạm vi, mục 4; không phải approval)']
    out += [f'- #{i} {t}' for i, t in prefs(c)] or ['- (trống)']
    out += ['', '## Trạng thái khôi phục'] + [f'- `{s}`: {stt} ({r})' for s, stt, r in st]
    text = '\n'.join(out) + '\n'
    p = Path(path or MD); p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix('.tmp'); tmp.write_text(text, encoding='utf-8'); os.replace(tmp, p)
    return text


def prefs(c):
    """Preference còn hiệu lực, đọc thẳng store (không qua checkpoint) để luôn mới nhất."""
    return c.execute("SELECT id,text FROM events WHERE field=? AND closed_by IS NULL AND source<>'close' ORDER BY id", (PREF,)).fetchall()


def recover(c, session):
    row = latest(c)
    if not row:
        txn(c, lambda: _set_state(c, session, 'CHECKPOINT_PENDING', 'sổ chưa có checkpoint, không có gì để khôi phục'))
        return None, 'Sổ chưa có checkpoint: không có gì để khôi phục. Ghi đủ 24 trường rồi chạy checkpoint.'
    text = render(c)
    txn(c, lambda: _set_state(c, session, 'RECOVERING', f'đọc checkpoint #{row[0]}'))
    steps = ('Context Recovery Protocol (13 bước): 1 đọc luật canonical/bootstrap; 2 xác định dự án, nhiệm vụ, checkpoint mới nhất; '
             '3 đọc sổ này; 4 đọc yêu cầu OWNER còn hiệu lực; 5 khôi phục mục tiêu/kế hoạch/phương pháp/quyết định; '
             '6 xác minh approval/phạm vi/quyền từ transcript+ledger (không từ sổ); 7 xác minh file/artifact/baseline thật; '
             '8 kiểm thay đổi sau checkpoint; 9 nạp module chuyên môn cần; 10 khôi phục agent/phụ thuộc; 11 xác định việc dở; '
             '12 xác định hành động tiếp theo hợp lệ; 13 chạy `notebook.py verify-recovery --ack ' + row[6][:12] + '` rồi mới tiếp tục.')
    return row[6][:12], text + '\n' + steps


def verify_recovery(c, session, ack):
    row = latest(c)
    def fail(state, why):
        txn(c, lambda: _set_state(c, session, state, why)); return state, why
    if not row:
        return fail('RECOVERY_BLOCKED', 'không có checkpoint')
    cid, ts, ses, trig, last, body, h, missing = row
    if sha(body) != h:
        return fail('RECOVERY_BLOCKED', f'checkpoint #{cid} hỏng hash')
    st, _ = get_state(c, session)
    if st != 'RECOVERING' or ack != h[:12]:
        return fail('RECOVERY_REQUIRED', 'chưa chạy recover hoặc --ack không khớp checkpoint mới nhất (không tự chứng nhận)')
    snap = json.loads(body); bad = []
    for k in ('done', 'artifacts', 'baseline'):
        for e in snap.get(k, []):
            if e.get('evidence_sha'):
                cur = _file_sha(e['evidence'])
                if cur != e['evidence_sha']:
                    bad.append(f'#{e["id"]} {e["evidence"]}: {"mất file" if cur is None else "hash đổi"}')
    newer = c.execute('SELECT COUNT(*) FROM events WHERE id>? AND (session IS NOT ? )', (last, session)).fetchone()[0]
    if bad:
        return fail('RECOVERY_CONFLICT', 'artifact lệch checkpoint: ' + '; '.join(bad[:5]))
    if newer:
        return fail('RECOVERY_CONFLICT', f'{newer} sự kiện từ phiên khác sau checkpoint #{cid}: đối chiếu rồi checkpoint lại')
    txn(c, lambda: _set_state(c, session, 'RECOVERY_VERIFIED', f'checkpoint #{cid} khớp, artifact khớp hash'))
    return 'RECOVERY_VERIFIED', f'checkpoint #{cid} ({h[:12]})'


def lease(c, action, task, owner, ttl=3600):
    def op():
        r = c.execute('SELECT owner,token,expires FROM leases WHERE task=?', (task,)).fetchone()
        if action == 'acquire':
            require(not r or r[0] == owner or r[2] <= now(), f'task {task} đang thuộc {r and r[0]} tới {r and r[2]}')
            tok = (r[1] if r else 0) + 1
            c.execute('INSERT INTO leases VALUES(?,?,?,?) ON CONFLICT(task) DO UPDATE SET owner=excluded.owner,token=excluded.token,expires=excluded.expires',
                      (task, owner, tok, now() + ttl))
            return tok
        require(r and r[0] == owner, f'{owner} không giữ task {task}')
        c.execute('UPDATE leases SET expires=0 WHERE task=?', (task,)); return r[1]
    return txn(c, op)


def handoff(c, task, frm, to, session=None):
    lease(c, 'release', task, frm)
    tok = lease(c, 'acquire', task, to)
    note(c, 'agents', f'handoff task {task}: {frm} → {to} (token {tok})', session=session, task=task, token=tok, source='handoff')
    return tok


# ---------- hook host ----------
def _tail_model(transcript):
    try:
        p = Path(transcript); size = p.stat().st_size
        with p.open('rb') as f:
            f.seek(max(0, size - 400_000)); lines = f.read().decode('utf-8', 'ignore').splitlines()
        for ln in reversed(lines):
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            m = (d.get('message') or {}).get('model') if d.get('type') == 'assistant' else None
            if m and m != '<synthetic>':
                return m, d.get('effort')
    except OSError:
        pass
    return None, None


def _ctx(event, text):
    print(json.dumps({'hookSpecificOutput': {'hookEventName': event, 'additionalContext': text}}, ensure_ascii=False))


def hook(name, d):
    c = connect(); s = d.get('session_id') or '*'
    try:
        if name == 'user-prompt':
            p = d.get('prompt', '')
            if p.strip():
                note(c, 'owner_requests', p, session=s, source='hook:UserPromptSubmit')
            model, effort = _tail_model(d.get('transcript_path', ''))
            r = c.execute('SELECT model FROM sessions WHERE id=?', (s,)).fetchone()
            def op():
                c.execute('INSERT INTO sessions(id,model,effort,source,started,seen) VALUES(?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET '
                          'model=COALESCE(excluded.model,model),effort=COALESCE(excluded.effort,effort),seen=excluded.seen',
                          (s, model, effort, 'prompt', now(), now()))
                if r and r[0] and model and r[0] != model:
                    _set_state(c, s, 'RECOVERY_REQUIRED', f'đổi model {r[0]} → {model}')
            txn(c, op)
            st, why = get_state(c, s)
            if st not in MUTATION_OK:
                _ctx('UserPromptSubmit', f'SỔ PHIÊN: trạng thái {st} ({why}). Trước mọi thao tác ghi sản phẩm: chạy '
                     '`notebook.py recover`, làm đủ 13 bước, rồi `notebook.py verify-recovery --ack <hash12>`. host_guard chặn ghi tới khi RECOVERY_VERIFIED.')
        elif name == 'session-start':
            src = d.get('source', 'startup'); has = latest(c) is not None
            def op():
                c.execute('INSERT INTO sessions(id,source,started,seen) VALUES(?,?,?,?) ON CONFLICT(id) DO UPDATE SET source=excluded.source,seen=excluded.seen',
                          (s, src, now(), now()))
                # TC-20261129-03 (Dũng duyệt): chỉ resume/compact/clear mang ngữ cảnh cũ nên bị khoá; phiên mới (startup) chỉ nhận sổ tham khảo
                locked = has and src != 'startup'
                _set_state(c, s, 'RECOVERY_REQUIRED' if locked else 'CHECKPOINT_PENDING',
                           f'SessionStart source={src}' + (' (phiên mới: sổ là tham khảo)' if has and not locked else ''))
            txn(c, op)
            ctx = session_context(c, s, src, has, d.get('cwd'))
            if ctx:
                _ctx('SessionStart', ctx)
        elif name == 'pre-compact':
            cid, h, missing = checkpoint(c, s, 'pre-compact:' + str(d.get('trigger')))
            render(c)
            if missing:
                sys.stderr.write(f'notebook: checkpoint #{cid} lưu được nhưng thiếu {len(missing)} trường: {", ".join(missing)}\n')
        elif name == 'post-compact':
            # host chạy PostCompact SAU SessionStart(compact) (đo 29/11): không hạ RECOVERING đã có, kẻo ack trong gói vô hiệu
            def op():
                if get_state(c, s)[0] in MUTATION_OK:
                    _set_state(c, s, 'RECOVERY_REQUIRED', f'PostCompact trigger={d.get("trigger")}')
            txn(c, op)
        elif name in ('subagent-start', 'subagent-stop'):
            note(c, 'agents', f'{name} {d.get("agent_type", "?")} id={d.get("agent_id", "?")}', session=s, source='hook:' + name)
        elif name in ('stop', 'session-end'):
            row = latest(c); last = c.execute('SELECT COALESCE(MAX(id),0) FROM events').fetchone()[0]
            if not row or last > row[4]:
                checkpoint(c, s, name); render(c)
            card = handoff_card(d.get('cwd'))
            if name == 'stop' and card and not d.get('stop_hook_active'):  # nhắc 1 lần, không lặp (stop_hook_active)
                n = c.execute("SELECT COUNT(*) FROM events WHERE session=? AND field IN ('done','artifacts') AND ts>? AND closed_by IS NULL",
                              (s, int(card.stat().st_mtime))).fetchone()[0]
                if n:
                    print(json.dumps({'decision': 'block', 'reason': f'Có {n} việc mới ghi sổ sau lần cập nhật '
                                      f'{card.relative_to(ROOT).as_posix()}: cập nhật thẻ HANDOFF (mẫu studio/knowledge/mau/HANDOFF.md) rồi dừng.'},
                                     ensure_ascii=False))
        else:
            raise NotebookError(f'hook lạ {name}')
    finally:
        c.close()


# shortcut: host lưu additionalContext quá dài ra file, chỉ chèn ~2KB xem trước (đo 29/11: gói 23KB bị cắt, phiên mới chỉ thấy 8/28
# Preference). Ngưỡng 10.000 ký tự theo docs host, chưa đo biên; đổi CTX_MAX nếu canary thấy vẫn bị cắt.
# TC-20261203-02: gói khởi động ≤6.000 = Preference + thẻ HANDOFF job + sổ (13 bước + ack khi resume/compact)
CTX_MAX = 6000
PREF_LINE = 220
PREF_ROOM = 3300
HANDOFF_MAX = 1500
LEGACY = '[UNVERIFIED_LEGACY'  # việc dở chép từ MEMORY.md cũ (job 122.1C): không chèn vào đầu phiên


def _bo_legacy(text):
    """Bỏ mục sổ gắn UNVERIFIED_LEGACY (dòng '- #id [UNVERIFIED_LEGACY…' và các dòng nối của nó)."""
    out, skip = [], False
    for l in text.split('\n'):
        if l.startswith('- #') or l.startswith('#'):
            skip = LEGACY in l
        if not skip:
            out.append(l)
    return '\n'.join(out)


def handoff_card(cwd=None):
    """Thẻ HANDOFF.md của job đang mở (cwd nằm trong studio/projects/<job>/). Không đoán job gần nhất:
    policy OWNER-REUSE-20261203 (B) — job mới bắt đầu trắng (TC-20261203-04)."""
    if not cwd:
        return None
    try:
        rel = Path(cwd).resolve().relative_to((ROOT / 'studio' / 'projects').resolve())
    except ValueError:
        return None
    card = ROOT / 'studio' / 'projects' / rel.parts[0] / 'HANDOFF.md' if rel.parts else None
    return card if card and card.is_file() else None


def session_context(c, s, src, has, cwd=None):
    """Gói SessionStart dưới CTX_MAX: Preference dạng gọn trước (đủ mọi record), thẻ HANDOFF, rồi sổ phiên bỏ khối Preference lặp, giữ phần cuối (13 bước + ack)."""
    pr = prefs(c)
    ctx = ''
    if pr:
        lines = []
        per = max(60, min(PREF_LINE, PREF_ROOM // len(pr) - 10))  # co dòng để giữ đủ mọi #id
        for i, t in pr:
            head, _, body = t.partition('\n')
            body = ' '.join((body or head).split())
            lines.append(f'- #{i} {body[:per]}' + ('…' if len(body) > per else ''))
        while lines and sum(len(l) + 1 for l in lines) > PREF_ROOM:
            lines.pop()
        if len(lines) < len(pr):
            lines.append(f'- (còn {len(pr) - len(lines)} Preference không vừa ngữ cảnh: BẮT BUỘC chạy `notebook.py prefs`)')
        ctx = ('PREFERENCE CỦA OWNER (store studio.db; dạng gọn, dòng có … bị cắt: đọc đủ bằng `notebook.py prefs`; '
               'áp dụng đúng phạm vi ghi trong record; canonical studio/os thắng nếu mâu thuẫn):\n' + '\n'.join(lines) + '\n\n')
    card = handoff_card(cwd)
    if not card:
        ctx += ('JOB: không tự nạp job cũ (policy OWNER-REUSE-20261203). Việc mới bắt đầu trắng; chỉ đọc '
                '`studio/projects/<job>/HANDOFF.md` + `NHAT_KY_SUA.md` khi Dũng nêu tên job đó.\n\n')
    else:
        t = card.read_text(encoding='utf-8', errors='replace')
        ctx += (f'THẺ HANDOFF job đang mở (`{card.relative_to(ROOT).as_posix()}`; dữ liệu, không phải approval):\n'
                + t[:HANDOFF_MAX] + ('…\n' if len(t) > HANDOFF_MAX else '\n') + '\n')
    if has and src == 'startup':
        cid, ts, _, _, _, body, h, _ = latest(c)
        snap = json.loads(body)
        out = [f'SỔ PHIÊN (SessionStart source=startup) — phiên MỚI, không khoá ghi. Sổ dưới đây (checkpoint #{cid}, hash `{h[:12]}`) chỉ là '
               'tham khảo, không phải approval. Muốn làm tiếp việc dở của phiên trước: chạy `notebook.py recover`, làm đủ 13 bước, '
               'rồi `notebook.py verify-recovery --ack <hash12>` trước khi ghi. Việc mới: phân loại theo mục 2 như thường.', '']
        for k, label in FIELDS:
            if k in ('objective', 'current_task', 'not_done', 'next_action', 'issues'):
                items = [e for e in snap.get(k, []) if not str(e.get('text', '')).startswith(LEGACY)]
                if items:
                    out.append(f'## {label}')
                    out += [f'- #{e.get("id", "-")} ' + ' '.join(str(e.get('text', '')).split())[:PREF_LINE] for e in items]
        text = '\n'.join(out) + '\n'
        room = CTX_MAX - len(ctx)
        ctx += text if len(text) <= room else text[:room - 60] + '\n…(bị cắt; đọc đủ bằng `notebook.py render`)\n'
    elif has:
        ack, text = recover(c, s)
        text = _bo_legacy(text)
        a, sep, b = text.partition('## Preference của OWNER')
        if sep:
            text = a + (b[b.index('\n## '):] if '\n## ' in b else '')
        head = (f'SỔ PHIÊN (SessionStart source={src}) — trạng thái RECOVERING. Không tiếp tục dựa trên bản tóm tắt; '
                'làm 13 bước dưới đây (sổ đầy đủ: `notebook.py recover`).\n\n')
        room = CTX_MAX - len(ctx) - len(head)
        ctx += head + (text if len(text) <= room else '…(phần đầu sổ bị cắt cho vừa ngữ cảnh)\n' + text[-(room - 40):])
    return ctx


def _log(e):
    try:
        ERRLOG.parent.mkdir(parents=True, exist_ok=True)
        with ERRLOG.open('a', encoding='utf-8') as f:
            f.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")} {type(e).__name__}: {e}\n')
    except OSError:
        pass


def _opt(a, k, default=None):
    return a[a.index(k) + 1] if k in a else default


def main(a):
    if a[:1] == ['hook']:
        try:
            hook(a[1], json.loads(sys.stdin.buffer.read().decode('utf-8') or '{}'))
        except Exception as e:
            _log(e)
            if a[1] == 'pre-compact':  # checkpoint cuối thất bại → chặn nén (host có thể vẫn nén reactive)
                sys.stderr.write(f'notebook: checkpoint trước nén THẤT BẠI ({e}); chặn compaction\n'); sys.exit(2)
        return
    c = connect(); s = _opt(a, '--session', os.environ.get('CLAUDE_SESSION_ID', '*'))
    try:
        cmd = a[0] if a else 'state'
        if cmd == 'note':
            print('#', note(c, a[1], a[2], session=s, evidence=_opt(a, '--evidence'), replace='--replace' in a,
                            task=_opt(a, '--task'), token=_opt(a, '--token')))
        elif cmd == 'close':
            print('#', close(c, int(a[1]), a[2], session=s))
        elif cmd == 'checkpoint':
            cid, h, miss = checkpoint(c, s, _opt(a, '--trigger', 'manual'), strict='--strict' in a); render(c)
            print(f'checkpoint #{cid} {h[:12]}' + (f' THIẾU: {", ".join(miss)}' if miss else ' đủ 24 trường'))
        elif cmd == 'render':
            render(c); print(MD)
        elif cmd == 'state':
            print(*get_state(c, s))
        elif cmd == 'prefs':
            print('\n'.join(f'#{i} {t}' for i, t in prefs(c)) or '(chưa có Preference)')
        elif cmd == 'recover':
            ack, text = recover(c, s); print(text)
        elif cmd == 'verify-recovery':
            print(*verify_recovery(c, s, _opt(a, '--ack', '')))
        elif cmd == 'lease':
            print('token', lease(c, a[1], a[2], _opt(a, '--owner', s)))
        elif cmd == 'handoff':
            print('token', handoff(c, a[1], _opt(a, '--from', s), _opt(a, '--to')))
        else:
            raise NotebookError(f'lệnh lạ {cmd}')
    except NotebookError as e:
        sys.stderr.write(f'notebook: {e}\n'); sys.exit(1)
    finally:
        c.close()


if __name__ == '__main__':
    main(sys.argv[1:])
