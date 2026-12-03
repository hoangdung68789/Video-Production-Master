import concurrent.futures
import importlib.util
import json
import sqlite3
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('codex_adapter', HERE / 'codex_adapter.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        base = self.root / 'studio/os'; base.mkdir(parents=True)
        (base / '01_CORE.md').write_bytes(b'canonical fixture\n')
        (base / 'MANIFEST.json').write_text(json.dumps({'files': [{'path': '01_CORE.md', 'sha256': mod.filehash(base / '01_CORE.md')}]}), encoding='utf-8')
        db = self.root / 'studio/state/ledger/studio.db'; db.parent.mkdir(parents=True)
        # Existing schema is initialized only inside an isolated fixture.
        nspec = importlib.util.spec_from_file_location('fixture_notebook', HERE.parents[1] / 'studio/runtime/notebook.py')
        nb = importlib.util.module_from_spec(nspec); nspec.loader.exec_module(nb)
        c = nb.connect(db)
        c.execute("INSERT INTO sessions VALUES('claude-session','claude',NULL,'fixture',1,1)")
        c.execute("INSERT INTO recovery VALUES('claude-session','RECOVERY_VERIFIED','do not change',1)")
        c.execute("INSERT INTO checkpoints(ts,session,trigger,last_event,snapshot,hash,missing) VALUES(1,'claude-session','fixture',0,'{}',?,'[]')",(mod.digest({}),))
        c.execute("INSERT INTO events(ts,session,field,text,text_sha,task,source) VALUES(1,'claude-session','preferences','existing OWNER preference','h','claude-job','owner')")
        c.execute("INSERT INTO leases VALUES('claude-job','claude-session',7,9999999999)")
        c.close()
        self.nb=nb
        self.a = mod.Adapter(self.root)
        self.a.init_state()
        self.token = self.a.bind('job', 'alice')['token']

    def event(self, name, **extra):
        return {'hook_event_name': name, 'session_id': 'alice', 'cwd': str(self.root), **extra}

    def note(self, field, value, **extra):
        return self.a.note('job', 'alice', field, value, self.token, **extra)

    def state(self):
        self.note('objective', 'Complete the scoped fixture')
        self.note('in_progress', 'Reviewing output')
        self.note('next_action', 'Return the verified result')

    def scope(self):
        self.note('scope', {'mode': 'SYSTEM_CHANGE', 'allowed_paths': ['.codex/**']})
        self.note('owner_decisions', {'source': 'OWNER chat', 'quote': 'approved fixture', 'authenticated_by_adapter': False})

    def test_shared_schema_and_other_host_state_unchanged(self):
        with self.a.connection() as c:
            schema = [tuple(r) for r in c.execute('SELECT * FROM sqlite_master ORDER BY name')]
        self.state(); self.a.checkpoint('job','alice',token=self.token)
        with self.a.connection() as c:
            self.assertEqual(schema,[tuple(r) for r in c.execute('SELECT * FROM sqlite_master ORDER BY name')])
            self.assertEqual(c.execute('SELECT COUNT(*) FROM checkpoints').fetchone()[0],1)
            self.assertEqual(c.execute('SELECT COUNT(*) FROM sessions').fetchone()[0],1)
            self.assertEqual(c.execute('SELECT reason FROM recovery').fetchone()[0],'do not change')
            self.assertEqual(c.execute("SELECT owner,token FROM leases WHERE task='claude-job'").fetchone()[:],('claude-session',7))
            self.assertEqual(c.execute('SELECT closed_by FROM events WHERE id=1').fetchone()[0],None)
            self.assertEqual(c.execute('SELECT COUNT(*) FROM events').fetchone()[0],1)
            self.assertEqual(c.execute('SELECT COUNT(*) FROM leases').fetchone()[0],1)
            own=c.execute('SELECT * FROM codex_events').fetchall()
            self.assertGreater(len(own),0)
            self.assertTrue(all(r['task'].startswith('codex:') and r['source'].startswith('codex:') for r in own))

    def test_missing_store_never_creates_database(self):
        p = self.root/'missing.db'
        with self.assertRaises(mod.Rejected): mod.Adapter(self.root,p).prefs()
        self.assertFalse(p.exists())

    def test_read_only_queries_cannot_write(self):
        with self.a.connection() as c:
            with self.assertRaises(sqlite3.OperationalError): c.execute("DELETE FROM leases")

    def test_other_writer_cannot_take_live_task(self):
        with self.assertRaises(mod.Rejected): self.a.bind('job','bob')

    def test_concurrent_claim_has_one_winner(self):
        def claim(owner):
            try: self.a.bind('race',owner); return True
            except mod.Rejected: return False
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            self.assertEqual(sum(pool.map(claim,['writer-a','writer-b'])),1)

    def test_stale_fencing_token_is_rejected(self):
        self.a.bind('job','alice')
        with self.assertRaises(mod.Rejected): self.note('progress','stale')

    def test_expired_lease_blocks_note(self):
        with self.a.connection(True) as c: c.execute("UPDATE codex_leases SET expires=0 WHERE task='codex:job'")
        with self.assertRaises(mod.Rejected): self.note('progress','expired')

    def test_handoff_is_atomic_and_fences_old_writer(self):
        self.state(); cp=self.a.checkpoint('job','alice',token=self.token)
        out=self.a.handoff('job','alice','bob',self.token)
        with self.assertRaises(mod.Rejected): self.note('progress','old writer')
        self.assertEqual(out['token'],self.token+1)
        self.a.verify_recovery('job','bob',cp['ack'],out['token'])
        self.a.note('job','bob','progress','new writer',out['token'])

    def test_handoff_rolls_back_on_event_failure(self):
        original = self.a._insert
        def fail(*args,**kwargs): raise RuntimeError('crash fixture')
        self.a._insert=fail
        with self.assertRaises(RuntimeError): self.a.handoff('job','alice','bob',self.token)
        self.a._insert=original
        self.note('progress','original writer still owns task')

    def test_checkpoint_recovers_exact_goal_decision_next_action(self):
        self.state(); self.note('owner_decisions','Keep protected footage')
        cp=self.a.checkpoint('job','alice',token=self.token)
        recovered=self.a.recover('job')
        self.assertEqual(recovered['event_id'],cp['event_id'])
        self.assertEqual(recovered['snapshot']['fields']['owner_decisions']['value'],'Keep protected footage')
        self.assertEqual(recovered['ack'],cp['ack'])
        self.assertFalse(recovered['approval_granted'])

    def test_wrong_ack_cannot_clear_recovery(self):
        self.state(); self.a.checkpoint('job','alice',token=self.token)
        self.a.require_recovery('alice','compact')
        with self.assertRaises(mod.Rejected): self.a.verify_recovery('job','alice','wrong',self.token)

    def test_note_after_checkpoint_requires_reconciliation(self):
        self.state(); self.a.checkpoint('job','alice',token=self.token)
        self.note('owner_decisions','New OWNER correction')
        with self.assertRaises(mod.Rejected): self.a.recover('job')

    def test_unrelated_host_event_does_not_invalidate_scoped_recovery(self):
        self.state(); self.a.checkpoint('job','alice',token=self.token)
        with self.a.connection(True) as c:
            c.execute("INSERT INTO events(ts,session,field,text,text_sha,source) VALUES(1,'other','progress','other work','h','antigravity')")
        self.assertTrue(self.a.recover('job')['verified_files'])

    def test_canonical_drift_is_rejected(self):
        self.state(); self.a.checkpoint('job','alice',token=self.token)
        (self.root/'studio/os/01_CORE.md').write_text('changed')
        with self.assertRaises(mod.Rejected): self.a.recover('job')

    def test_evidence_drift_is_rejected(self):
        f=self.root/'proof.txt'; f.write_text('before')
        self.state(); self.note('done','completed',evidence='proof.txt'); self.a.checkpoint('job','alice',token=self.token)
        f.write_text('after')
        with self.assertRaises(mod.Rejected): self.a.recover('job')

    def test_done_without_evidence_is_rejected(self):
        with self.assertRaises(mod.Rejected): self.note('done','self assertion')

    def test_global_preference_write_is_rejected(self):
        with self.assertRaises(mod.Rejected): self.note('preferences','global rule')

    def test_path_escape_and_symlink_are_rejected(self):
        with self.assertRaises(mod.Rejected): self.a.path('../escape')
        link=self.root/'link'
        try: link.symlink_to(self.root.parent,target_is_directory=True)
        except OSError: return  # Traversal coverage remains mandatory on Windows without symlink privilege.
        with self.assertRaises(mod.Rejected): self.a.path('link/escape')

    def test_patch_to_other_host_is_rejected_even_with_scope(self):
        self.scope()
        for path in ['CLAUDE.md','AGENTS.md','.agents/hooks.json','.claude/settings.json','studio/runtime/notebook.py','studio/os/01_CORE.md']:
            with self.subTest(path=path), self.assertRaises(mod.Rejected):
                self.a.guard(self.event('PreToolUse',tool_name='apply_patch',tool_input={'command':'*** Update File: '+path+'\n'}))

    def test_multi_file_patch_cannot_hide_protected_target(self):
        self.scope()
        with self.assertRaises(mod.Rejected):
            self.a.guard(self.event('PreToolUse',tool_name='apply_patch',tool_input={'command':'*** Add File: .codex/ok.txt\n*** Update File: GEMINI.md\n'}))

    def test_unbound_session_cannot_patch(self):
        with self.assertRaises(mod.Rejected): self.a.guard(self.event('PreToolUse',session_id='new',tool_name='apply_patch',tool_input={'command':'*** Add File: .codex/x\n'}))

    def test_own_scoped_patch_allowed_without_granting_host_permission(self):
        self.scope()
        self.assertIn('host permissions',self.a.guard(self.event('PreToolUse',tool_name='apply_patch',tool_input={'command':'*** Add File: .codex/ok.txt\n'})))

    def test_production_scope_is_not_opened_by_adapter(self):
        self.note('scope',{'mode':'NEW_PRODUCTION','allowed_paths':['studio/projects/**']}); self.note('owner_decisions','approved')
        with self.assertRaises(mod.Rejected): self.a._write_scope('alice')

    def test_compact_requires_recovery_before_write(self):
        self.scope(); self.state(); cp=self.a.checkpoint('job','alice',token=self.token)
        mod.hook(self.a,self.event('PostCompact'))
        with self.assertRaises(mod.Rejected): self.a._write_scope('alice')
        self.a.verify_recovery('job','alice',cp['ack'],self.token)
        self.a._write_scope('alice')

    def test_checkpoint_does_not_auto_clear_recovery(self):
        self.scope(); self.state(); self.a.require_recovery('alice','resume')
        self.a.checkpoint('job','alice',token=self.token)
        with self.assertRaises(mod.Rejected): self.a._write_scope('alice')

    def test_hook_denial_has_native_codex_shape(self):
        out=mod.hook(self.a,self.event('PreToolUse',tool_name='apply_patch',tool_input={'command':'*** Update File: CLAUDE.md\n'}))
        self.assertEqual(out['hookSpecificOutput']['permissionDecision'],'deny')
        self.assertNotIn('continue',out)

    def test_unknown_mcp_write_is_denied(self):
        out=mod.hook(self.a,self.event('PreToolUse',tool_name='mcp__unknown__update',tool_input={}))
        self.assertEqual(out['hookSpecificOutput']['permissionDecision'],'deny')

    def test_shell_injection_python_and_git_mutation_are_denied(self):
        for cmd in ['Get-Content x; Remove-Item CLAUDE.md','python -c "open(\'CLAUDE.md\',\'w\')"','git reset --hard','rg --pre evil x','Get-Content $(evil)']:
            with self.subTest(cmd=cmd), self.assertRaises(mod.Rejected): self.a.guard(self.event('PreToolUse',tool_name='Bash',tool_input={'command':cmd}))

    def test_read_shell_allowed(self):
        self.a.guard(self.event('PreToolUse',tool_name='Bash',tool_input={'command':'Get-Content studio/os/01_CORE.md | Select-Object -First 5'}))

    def test_startup_context_reads_real_prefs_without_writing(self):
        with self.a.connection() as c: before=c.execute('SELECT COUNT(*) FROM events').fetchone()[0]
        out=mod.hook(self.a,self.event('SessionStart',source='startup',model='fixture-model'))
        self.assertIn('existing OWNER preference',out['hookSpecificOutput']['additionalContext'])
        with self.a.connection() as c: self.assertEqual(before,c.execute('SELECT COUNT(*) FROM events').fetchone()[0])

    def test_stop_and_precompact_checkpoint_only_codex_events(self):
        self.state()
        mod.hook(self.a,self.event('PreCompact',trigger='manual'))
        mod.hook(self.a,self.event('Stop'))
        with self.a.connection() as c:
            self.assertEqual(c.execute('SELECT COUNT(*) FROM checkpoints').fetchone()[0],1)
            self.assertEqual(c.execute("SELECT COUNT(*) FROM codex_events WHERE source='codex:checkpoint'").fetchone()[0],2)

    def test_foreign_workspace_hook_is_inert(self):
        out=mod.hook(self.a,self.event('SessionStart',cwd=str(self.root.parent),source='resume'))
        self.assertEqual(out,{})

    def test_release_stops_automatic_checkpointing(self):
        self.a.release('job','alice',self.token)
        self.assertEqual(mod.hook(self.a,self.event('PreCompact')), {})

    def test_readonly_isolation_helper_allowed_but_rebaseline_denied(self):
        self.a.guard(self.event('PreToolUse',tool_name='Bash',tool_input={'command':'python -B .codex/studio/isolation.py verify'}))
        with self.assertRaises(mod.Rejected): self.a.guard(self.event('PreToolUse',tool_name='Bash',tool_input={'command':'python .codex/studio/isolation.py capture-concurrent'}))

    def test_canonical_reconstruct_cannot_write_via_read_allowlist(self):
        self.a.guard(self.event('PreToolUse',tool_name='Bash',tool_input={'command':'python -B studio/os/tools/verify_studio_os.py verify studio/os'}))
        with self.assertRaises(mod.Rejected): self.a.guard(self.event('PreToolUse',tool_name='Bash',tool_input={'command':'python studio/os/tools/verify_studio_os.py reconstruct studio/os --out CLAUDE.md'}))

    def test_rg_external_hostname_command_is_denied(self):
        with self.assertRaises(mod.Rejected): self.a.guard(self.event('PreToolUse',tool_name='Bash',tool_input={'command':'rg --hostname-bin=evil x'}))

    def test_checkpoint_failure_requires_recovery(self):
        self.scope(); self.state()
        original=self.a.checkpoint
        def fail(*args,**kwargs): raise OSError('checkpoint fixture failure')
        self.a.checkpoint=fail
        with self.assertRaises(OSError): mod.hook(self.a,self.event('PostToolUse'))
        self.a.checkpoint=original
        with self.assertRaises(mod.Rejected): self.a._write_scope('alice')

    def test_codex_notes_do_not_trigger_claude_recovery_conflict(self):
        self.state(); self.a.checkpoint('job','alice',token=self.token)
        c=self.nb.connect(self.a.db)
        try:
            c.execute("UPDATE recovery SET state='RECOVERING' WHERE session='claude-session'")
            state,_=self.nb.verify_recovery(c,'claude-session',mod.digest({})[:12])
            self.assertEqual(state,'RECOVERY_VERIFIED')
        finally:
            c.close()

    def test_codex_event_tables_enforce_append_only(self):
        with self.a.connection(True) as c:
            with self.assertRaises(sqlite3.IntegrityError): c.execute('DELETE FROM codex_events')
            with self.assertRaises(sqlite3.IntegrityError): c.execute("UPDATE codex_events SET text='tamper'")


    def test_conditional_reference_lessons_do_not_become_verified_or_cross_project(self):
        # Knowledge schema is created only in this disposable fixture database.
        kspec=importlib.util.spec_from_file_location('reference_knowledge_fixture', HERE.parents[1]/'studio/runtime/knowledge.py')
        kg=importlib.util.module_from_spec(kspec); kspec.loader.exec_module(kg)
        card=self.root/'cards.md'
        card.write_text('## R14 — Typography\nfixture body\n',encoding='utf-8')
        scope={'schema':'studio.knowledge.reference/1','project':'Video Production Master',
               'usage':'REFERENCE_ONLY','owner_approval':'OWNER_APPROVED','application_validation':'NOT_TESTED'}
        # Fixture setup uses its own direct connection, never the live shared store.
        with mod.contextlib.closing(sqlite3.connect(self.a.db)) as c:
            c.executescript(kg.SCHEMA)
            c.execute('INSERT INTO role_dossier VALUES(?,?,?,?,?,?,?,?,?)',
                      ('R14',1,1,'Typography','cards.md#R14',kg.sha('fixture body'),'{}','UNASSESSED','fixture'))
            kg.node(c,'R14','role','Typography',prov='fixture')
            cases=[
                ('K37','conditional',json.dumps(scope)),
                ('PROPOSED','proposed',json.dumps(scope)),
                ('OTHER_PROJECT','conditional',json.dumps({**scope,'project':'another project'})),
                ('UNAPPROVED','conditional',json.dumps({**scope,'owner_approval':'PROPOSED'})),
                ('BAD_JSON','conditional','{broken'),
                ('BAD_SHAPE','conditional','[]'),
                ('WRONG_USAGE','conditional',json.dumps({**scope,'usage':'PRODUCTION'})),
                ('LEGACY_VERIFIED','verified',None),
            ]
            for kid,status,edge_scope in cases:
                kg.node(c,kid,'lesson','fixture reference','cards.md',status=status,prov='fixture')
                kg.edge(c,kid,'USED_BY','R14','fixture',scope=edge_scope)
            c.commit()
        result=self.a.role('R14')
        self.assertEqual([l['id'] for l in result['lessons']],['LEGACY_VERIFIED'])
        self.assertEqual([l['id'] for l in result['reference_lessons']],['K37'])
        self.assertEqual(result['reference_lessons'][0]['scope']['application_validation'],'NOT_TESTED')
        self.assertEqual(result['competency'],'UNASSESSED')
        self.assertFalse(result['mastery_claimed'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
