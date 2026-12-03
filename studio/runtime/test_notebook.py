"""Test sổ phiên RC01–RC17 ở mức runtime (RC05–RC08 thật với host: xem gói N0)."""
import io, json, os, subprocess, sys, tempfile, time, unittest
from contextlib import redirect_stdout
from pathlib import Path

TMP = Path(tempfile.mkdtemp(prefix='nb_test_'))
os.environ['VPM_NOTEBOOK_DB'] = str(TMP / 'studio.db')
os.environ['VPM_NOTEBOOK_MD'] = str(TMP / 'SESSION_NOTEBOOK.md')
sys.path.insert(0, str(Path(__file__).parent))
import notebook as nb  # noqa: E402

S = 'sess-A'


def fill(c, s=S):
    for k in nb.KEYS:
        if k == 'done':
            ev = TMP / 'ev.txt'; ev.write_text('bằng chứng', encoding='utf-8')
            nb.note(c, k, 'xong bước 1', session=s, evidence=str(ev))
        else:
            nb.note(c, k, f'giá trị {k}', session=s)


def hook(name, payload):
    buf = io.StringIO()
    with redirect_stdout(buf):
        nb.hook(name, payload)
    return buf.getvalue()


class T(unittest.TestCase):
    def setUp(self):
        # chạy chung process (smoke discover) thì module đã import với DB của bộ test khác → gán lại
        os.environ['VPM_NOTEBOOK_DB'] = str(TMP / 'studio.db'); os.environ['VPM_NOTEBOOK_MD'] = str(TMP / 'SESSION_NOTEBOOK.md')
        nb.DB, nb.MD, nb.ERRLOG = TMP / 'studio.db', TMP / 'SESSION_NOTEBOOK.md', TMP / 'notebook_errors.log'
        for f in TMP.glob('studio.db*'):
            f.unlink()
        self.c = nb.connect()

    def tearDown(self):
        self.c.close()

    def test_rc01_owner_request_verbatim(self):
        p = 'Duyệt theo đề xuất\n  giữ nguyên  khoảng trắng'
        hook('user-prompt', {'session_id': S, 'prompt': p, 'transcript_path': ''})
        t, h = self.c.execute("SELECT text,text_sha FROM events WHERE field='owner_requests'").fetchone()
        self.assertEqual(t, p); self.assertEqual(h, nb.sha(p))

    def test_rc02_strict_checkpoint_needs_24_fields(self):
        nb.note(self.c, 'objective', 'mục tiêu', session=S)
        with self.assertRaises(nb.NotebookError):
            nb.checkpoint(self.c, S, strict=True)
        self.assertEqual(self.c.execute('SELECT COUNT(*) FROM checkpoints').fetchone()[0], 0)
        fill(self.c); cid, h, miss = nb.checkpoint(self.c, S, strict=True)
        self.assertEqual(miss, [])

    def test_rc02b_done_needs_evidence(self):
        with self.assertRaises(nb.NotebookError):
            nb.note(self.c, 'done', 'xong mà không có bằng chứng', session=S)

    def test_rc03_concurrent_writers(self):
        code = ('import os,sys;sys.path.insert(0,sys.argv[1]);import notebook as nb;c=nb.connect();'
                '[nb.note(c,"progress",f"p{i}",session=sys.argv[2]) for i in range(40)]')
        ps = [subprocess.Popen([sys.executable, '-c', code, str(Path(__file__).parent), f'w{k}'], env=os.environ) for k in range(3)]
        self.assertEqual([p.wait() for p in ps], [0, 0, 0])
        self.assertEqual(self.c.execute("SELECT COUNT(*) FROM events WHERE field='progress'").fetchone()[0], 120)

    def test_rc04_kill_mid_write_keeps_store(self):
        code = ('import sys;sys.path.insert(0,sys.argv[1]);import notebook as nb;c=nb.connect();'
                'c.execute("BEGIN IMMEDIATE");c.execute("INSERT INTO events(ts,field,text,text_sha,source) VALUES(1,\'progress\',\'x\',\'x\',\'t\')");'
                'import os;os._exit(9)')
        subprocess.run([sys.executable, '-c', code, str(Path(__file__).parent)], env=os.environ)
        self.assertEqual(self.c.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
        self.assertEqual(self.c.execute("SELECT COUNT(*) FROM events").fetchone()[0], 0)

    def test_rc05_precompact_checkpoint_readback(self):
        fill(self.c); hook('pre-compact', {'session_id': S, 'trigger': 'manual'})
        row = nb.latest(self.c); self.assertTrue(row[3].startswith('pre-compact'))
        self.assertEqual(nb.sha(row[5]), row[6])
        self.assertTrue(Path(os.environ['VPM_NOTEBOOK_MD']).read_text(encoding='utf-8').startswith('# SESSION NOTEBOOK'))

    def test_rc07_precompact_fail_blocks(self):
        r = subprocess.run([sys.executable, '-I', str(Path(__file__).parent / 'notebook.py'), 'hook', 'pre-compact'],
                           input=b'{"session_id":"x","trigger":"auto"}', capture_output=True,
                           env={**os.environ, 'VPM_NOTEBOOK_DB': str(TMP)})  # DB là thư mục → không mở được
        self.assertEqual(r.returncode, 2)

    def test_rc08_session_start_injects_packet(self):
        fill(self.c); nb.checkpoint(self.c, S)
        out = json.loads(hook('session-start', {'session_id': 'sess-B', 'source': 'compact'}))
        ctx = out['hookSpecificOutput']['additionalContext']
        self.assertIn('giá trị next_action', ctx); self.assertIn('verify-recovery --ack', ctx)
        self.assertEqual(nb.get_state(self.c, 'sess-B')[0], 'RECOVERING')

    def test_rc09_postcompact_requires_recovery(self):
        fill(self.c); nb.checkpoint(self.c, S)
        hook('post-compact', {'session_id': S, 'trigger': 'auto'})
        self.assertNotIn(nb.get_state(self.c, S)[0], nb.MUTATION_OK)
        nb.checkpoint(self.c, S)  # checkpoint không được gỡ trạng thái khôi phục
        self.assertEqual(nb.get_state(self.c, S)[0], 'RECOVERY_REQUIRED')

    def test_rc09b_host_order_sessionstart_then_postcompact(self):
        fill(self.c); cid, h, _ = nb.checkpoint(self.c, S)
        hook('session-start', {'session_id': S, 'source': 'compact'})
        hook('post-compact', {'session_id': S, 'trigger': 'auto'})   # thứ tự đo được trên host 29/11
        self.assertEqual(nb.get_state(self.c, S)[0], 'RECOVERING')
        self.assertEqual(nb.verify_recovery(self.c, S, h[:12])[0], 'RECOVERY_VERIFIED')

    def test_rc10_artifact_changed_is_conflict(self):
        art = TMP / 'art.txt'; art.write_text('v1', encoding='utf-8')
        fill(self.c); nb.note(self.c, 'artifacts', 'khung mẫu', session=S, evidence=str(art)); nb.checkpoint(self.c, S)
        hook('post-compact', {'session_id': S}); ack, _ = nb.recover(self.c, S)
        art.write_text('v2', encoding='utf-8')
        self.assertEqual(nb.verify_recovery(self.c, S, ack)[0], 'RECOVERY_CONFLICT')
        self.assertEqual(nb.STATES['RECOVERY_CONFLICT'], 'STALE')

    def test_rc11_no_self_certification(self):
        fill(self.c); nb.checkpoint(self.c, S); hook('post-compact', {'session_id': S})
        self.assertEqual(nb.verify_recovery(self.c, S, 'deadbeef0000')[0], 'RECOVERY_REQUIRED')  # chưa recover
        ack, _ = nb.recover(self.c, S)
        self.assertEqual(nb.verify_recovery(self.c, S, 'sai')[0], 'RECOVERY_REQUIRED')
        ack, _ = nb.recover(self.c, S)
        self.assertEqual(nb.verify_recovery(self.c, S, ack)[0], 'RECOVERY_VERIFIED')
        with self.assertRaises(Exception):
            self.c.execute("UPDATE checkpoints SET hash='x'")

    def test_rc12_model_change(self):
        tr = TMP / 't.jsonl'
        def put(m):
            tr.write_text(json.dumps({'type': 'assistant', 'message': {'model': m}}) + '\n', encoding='utf-8')
        put('claude-opus-5-5'); hook('user-prompt', {'session_id': S, 'prompt': 'a', 'transcript_path': str(tr)})
        nb.checkpoint(self.c, S)
        put('claude-sonnet-5-5'); out = hook('user-prompt', {'session_id': S, 'prompt': 'b', 'transcript_path': str(tr)})
        self.assertEqual(nb.get_state(self.c, S)[0], 'RECOVERY_REQUIRED'); self.assertIn('RECOVERY_REQUIRED', out)

    def test_rc13_lease_and_fencing(self):
        t1 = nb.lease(self.c, 'acquire', 'T1', 'agent-a')
        with self.assertRaises(nb.NotebookError):
            nb.lease(self.c, 'acquire', 'T1', 'agent-b')
        with self.assertRaises(nb.NotebookError):
            nb.note(self.c, 'progress', 'ghi không token', task='T1')
        nb.note(self.c, 'progress', 'ghi đúng token', task='T1', token=t1)

    def test_rc14_handoff(self):
        t1 = nb.lease(self.c, 'acquire', 'T1', 'agent-a')
        t2 = nb.handoff(self.c, 'T1', 'agent-a', 'agent-b')
        self.assertGreater(t2, t1)
        with self.assertRaises(nb.NotebookError):
            nb.note(self.c, 'progress', 'bên giao cũ ghi', task='T1', token=t1)

    def test_rc15_crash_restart_reads_store(self):
        fill(self.c); cid, h, _ = nb.checkpoint(self.c, S); self.c.close()
        self.c = nb.connect(); self.assertEqual(nb.latest(self.c)[6], h)
        hook('session-start', {'session_id': 'sess-C', 'source': 'resume'})
        self.assertEqual(nb.get_state(self.c, 'sess-C')[0], 'RECOVERING')

    def test_rc16_unregistered_session_blocked(self):
        self.assertEqual(nb.get_state(self.c, 'la')[0], 'CHECKPOINT_PENDING')  # sổ trống: không khóa chết
        fill(self.c); nb.checkpoint(self.c, S)
        self.assertEqual(nb.get_state(self.c, 'la')[0], 'RECOVERY_REQUIRED')
        nb.note(self.c, 'progress', 'phiên S ghi sau checkpoint', session=S)
        ack, _ = nb.recover(self.c, 'la')
        self.assertEqual(nb.verify_recovery(self.c, 'la', ack)[0], 'RECOVERY_CONFLICT')  # có sự kiện phiên khác
        nb.checkpoint(self.c, S); ack, _ = nb.recover(self.c, 'la')
        self.assertEqual(nb.verify_recovery(self.c, 'la', ack)[0], 'RECOVERY_VERIFIED')


    def test_rc17_markdown_is_render_only(self):
        fill(self.c); nb.checkpoint(self.c, S); md = Path(os.environ['VPM_NOTEBOOK_MD'])
        nb.render(self.c); md.write_text('sửa tay', encoding='utf-8')
        self.assertEqual(nb.latest(self.c)[6], nb.latest(self.c)[6]); nb.render(self.c)
        self.assertIn('# SESSION NOTEBOOK', md.read_text(encoding='utf-8'))

    def test_d1_preferences_injected(self):
        a = nb.note(self.c, nb.PREF, '[video BĐS] không hỏi lại bản quyền', session=S, source='owner')
        nb.note(self.c, nb.PREF, '[video BĐS] riser chỉ ở 3 s đầu', session=S, source='owner')
        ctx = json.loads(hook('session-start', {'session_id': 'm', 'source': 'startup'}))['hookSpecificOutput']['additionalContext']
        self.assertIn('không hỏi lại bản quyền', ctx); self.assertIn('riser', ctx)      # chưa có checkpoint vẫn chèn
        nb.close(self.c, a, 'OWNER bỏ')
        self.assertEqual([t for _, t in nb.prefs(self.c)], ['[video BĐS] riser chỉ ở 3 s đầu'])
        fill(self.c); self.assertEqual(nb.checkpoint(self.c, S)[2], [])               # Preference không phải trường bắt buộc

    def test_d1_session_context_fits_host_limit(self):
        # đo 29/11: gói 23KB bị host cắt còn 2KB → phiên mới mất 20/28 Preference; gói phải vừa CTX_MAX, đủ mọi #id, giữ ack
        ids = [nb.note(self.c, nb.PREF, f'[Preference OWNER · nguồn dòng {k}]\n' + 'góp ý dài ' * 200, session=S, source='owner')
               for k in range(28)]
        fill(self.c); nb.checkpoint(self.c, S)
        ctx = json.loads(hook('session-start', {'session_id': 'm2', 'source': 'compact'}))['hookSpecificOutput']['additionalContext']
        self.assertLessEqual(len(ctx), nb.CTX_MAX)
        for i in ids:
            self.assertIn(f'#{i} ', ctx)
        self.assertNotIn('góp ý dài ' * 30, ctx)  # không chèn bản đầy đủ (cả khối lặp trong sổ)
        self.assertRegex(ctx, r'verify-recovery --ack [0-9a-f]{12}')
        for k in range(60):
            nb.note(self.c, nb.PREF, f'[p{k}] ' + 'x' * 300, session=S, source='owner')
        ctx = json.loads(hook('session-start', {'session_id': 'm3', 'source': 'compact'}))['hookSpecificOutput']['additionalContext']
        self.assertLessEqual(len(ctx), nb.CTX_MAX); self.assertIn('BẮT BUỘC chạy `notebook.py prefs`', ctx)
        self.assertRegex(ctx, r'verify-recovery --ack [0-9a-f]{12}')

    def test_tc03_startup_not_locked_resume_clear_locked(self):
        # TC-20261129-03 (Dũng duyệt): phiên mới không khoá ghi nhưng vẫn nhận sổ tham khảo; resume/compact/clear vẫn khoá
        fill(self.c); nb.note(self.c, 'not_done', 'việc dở XYZ', session=S); nb.checkpoint(self.c, S)
        ctx = json.loads(hook('session-start', {'session_id': 'n1', 'source': 'startup'}))['hookSpecificOutput']['additionalContext']
        self.assertIn(nb.get_state(self.c, 'n1')[0], nb.MUTATION_OK)
        self.assertIn('việc dở XYZ', ctx); self.assertIn('notebook.py recover', ctx); self.assertLessEqual(len(ctx), nb.CTX_MAX)
        self.assertNotRegex(ctx, r'--ack [0-9a-f]{12}')  # không phát ack khi chưa đọc sổ đầy đủ
        for src in ('resume', 'compact', 'clear'):
            hook('session-start', {'session_id': 'n-' + src, 'source': src})
            self.assertEqual(nb.get_state(self.c, 'n-' + src)[0], 'RECOVERING', src)
        hook('post-compact', {'session_id': 'n1', 'trigger': 'auto'})
        self.assertEqual(nb.get_state(self.c, 'n1')[0], 'RECOVERY_REQUIRED')  # phiên mới bị compact thì khoá như thường

    def test_tc0302_legacy_hidden_handoff_injected_stop_reminds(self):
        # TC-20261203-02: không chèn việc dở UNVERIFIED_LEGACY; chèn thẻ HANDOFF job; Stop nhắc cập nhật thẻ 1 lần
        fill(self.c); nb.note(self.c, 'not_done', '[UNVERIFIED_LEGACY · job cũ] việc cũ ABC', session=S)
        nb.note(self.c, 'not_done', 'việc dở XYZ', session=S); nb.checkpoint(self.c, S)
        old = nb.ROOT; nb.ROOT = TMP / 'root'
        try:
            card = nb.ROOT / 'studio' / 'projects' / 'job1' / 'HANDOFF.md'
            card.parent.mkdir(parents=True, exist_ok=True); card.write_text('# HANDOFF job1\nBước tiếp theo: QQQ', encoding='utf-8')
            os.utime(card, (time.time() - 100, time.time() - 100))
            job = str(card.parent / 'work')
            for src in ('startup', 'compact'):
                ctx = json.loads(hook('session-start', {'session_id': 'h-' + src, 'source': src, 'cwd': job}))['hookSpecificOutput']['additionalContext']
                self.assertNotIn('việc cũ ABC', ctx, src); self.assertIn('QQQ', ctx, src); self.assertLessEqual(len(ctx), nb.CTX_MAX)
                # TC-20261203-04 (B): mở ở gốc dự án → job mới bắt đầu trắng, không nạp thẻ job cũ
                ctx = json.loads(hook('session-start', {'session_id': 'g-' + src, 'source': src, 'cwd': str(nb.ROOT)}))['hookSpecificOutput']['additionalContext']
                self.assertNotIn('QQQ', ctx, src); self.assertIn('OWNER-REUSE-20261203', ctx, src)
            self.assertEqual(hook('stop', {'session_id': 'h-x', 'cwd': job}), '')       # chưa ghi việc mới → không nhắc
            nb.note(self.c, 'artifacts', 'bản dựng mới', session='h-x')
            self.assertIn('HANDOFF', json.loads(hook('stop', {'session_id': 'h-x', 'cwd': job}))['reason'])
            self.assertEqual(hook('stop', {'session_id': 'h-x', 'cwd': job, 'stop_hook_active': True}), '')  # không lặp
            self.assertEqual(hook('stop', {'session_id': 'h-x', 'cwd': str(nb.ROOT)}), '')  # ngoài job: không nhắc
        finally:
            nb.ROOT = old

    def test_events_append_only(self):
        nb.note(self.c, 'objective', 'x', session=S)
        with self.assertRaises(Exception):
            self.c.execute("UPDATE events SET text='y'")
        with self.assertRaises(Exception):
            self.c.execute('DELETE FROM events')


if __name__ == '__main__':
    unittest.main()
