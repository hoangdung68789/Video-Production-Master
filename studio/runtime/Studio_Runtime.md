> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: RUNTIME/Studio_Runtime.md -->
# Reference runtime extension — SQLite ledger, permits, method and competency validation, media probe

Trích hai blocks mới cùng bốn blocks gốc vào một thư mục runtime; Python 3.9+. Chạy `python -m unittest -v` từ thư mục này. Đây là seed controller-side, không phải bridge native, sandbox, user authenticator hay bộ dựng video đầy đủ. Không expose mutation API cho worker. Các test dùng record tổng hợp. Ledger kiểm thứ tự gate, hash, approval binding và permit một lần; không tự xác minh semantic evidence, all-task completion, model/owner identity hay master promotion. Tuân thủ B1 để kết nối host thật.

## Embedded: runtime/studio_runtime.py
```python
"""Reference controller-side implementation. NOT a host authenticator or sandbox.
Only a separately protected controller may invoke mutation APIs or attest records.
"""
import json, sqlite3, time, hashlib, subprocess, shutil
from pathlib import Path
from professional_gate import actual, digest, require, identity, owner_approval, locks, regression

GATES = tuple('G%02d' % i for i in range(1,16))
OWNER = {'G05','G06','G08','G15'}
REQUIRED = {
 'G01':{'brief','source_manifest','capabilities','rights'}, 'G02':{'source_analysis'},
 'G03':{'diagnosis'}, 'G04':{'treatment','method_trials'}, 'G05':{'plan'},
 'G06':{'methods'}, 'G07':{'prototype'}, 'G08':{'prototype_review'},
 'G09':{'task_receipts'}, 'G10':{'timeline','consumption_map'},
 'G11':{'technical_report'}, 'G12':{'creative_report'}, 'G13':{'regression_report'},
 'G14':{'refinement_report'}, 'G15':{'master','render_manifest','final_review'}}
METHOD_FIELDS = {'method_id','role_id','purpose','use_when','avoid_when','prerequisites','alternatives','steps','parameter_schema','backend','backend_version','known_failure_modes','probe','measurable_acceptance','artistic_acceptance','evidence_types','consumers','rollback','source_reference','verified_date','implementation','test_evidence'}

def validate_method(root, card, role, backend, version):
    require(METHOD_FIELDS <= card.keys(), 'method fields missing')
    require(all(card[k] not in (None,'',[],{}) for k in METHOD_FIELDS), 'empty method field')
    require((card['role_id'],card['backend'],card['backend_version']) == (role,backend,version),'method applicability mismatch')
    actual(root,card['implementation'])
    for rec in card['test_evidence']: actual(root,rec)
    return digest(card)

def competency(root, record, role, lane, backend, version, method_hash):
    identity(record['worker'],lane)
    identity(record['reviewer'],'REVIEW')
    require(record['worker']['invocation_id'] != record['reviewer']['invocation_id'],'self review')
    require((record['role'],record['backend'],record['backend_version'],record['method_hash']) == (role,backend,version,method_hash),'competency scope mismatch')
    require(record.get('controller_verified') is True and record.get('verdict')=='pass','competency not verified')
    require(record.get('artifacts') and record.get('checks') and all(v=='pass' for v in record['checks'].values()),'competency evidence incomplete')
    for a in record['artifacts']: actual(root,a)
    return digest(record)

class Ledger:
    """Single protected controller; serial SQLite transactions, immutable event history.
    Gate records require trusted verification upstream; DB alone does not authenticate.
    """
    def __init__(self, db, root):
        self.root=Path(root).resolve(); self.db=sqlite3.connect(db,timeout=10,isolation_level=None)
        self.db.execute('PRAGMA foreign_keys=ON'); self.db.execute('PRAGMA journal_mode=WAL'); self.db.execute('PRAGMA synchronous=FULL')
        self.db.executescript('''CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, revision INTEGER NOT NULL, binding TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY AUTOINCREMENT, job TEXT NOT NULL REFERENCES jobs(id), revision INTEGER NOT NULL, gate TEXT NOT NULL, payload TEXT NOT NULL, created INTEGER NOT NULL, UNIQUE(job,revision,gate));
        CREATE TABLE IF NOT EXISTS permits(id TEXT PRIMARY KEY, job TEXT NOT NULL REFERENCES jobs(id), revision INTEGER NOT NULL, task TEXT NOT NULL, binding TEXT NOT NULL, expires INTEGER NOT NULL, used INTEGER NOT NULL DEFAULT 0);''')
    def close(self): self.db.close()
    def txn(self, fn):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            v=fn(); self.db.execute('COMMIT'); return v
        except BaseException:
            self.db.execute('ROLLBACK'); raise
    def start(self, job, binding):
        require(bool(job) and bool(binding),'empty job/binding')
        self.db.execute('INSERT INTO jobs VALUES(?,1,?)',(job,digest(binding)))
    def current(self, job):
        row=self.db.execute('SELECT revision,binding FROM jobs WHERE id=?',(job,)).fetchone(); require(row is not None,'unknown job'); return row
    def records(self, job, revision):
        return {k:json.loads(v) for k,v in self.db.execute('SELECT gate,payload FROM events WHERE job=? AND revision=? ORDER BY seq',(job,revision))}
    def restart_revision(self, job, binding):
        # Conservative full invalidation: reuse data only through fresh verification.
        def op():
            rev,_=self.current(job); self.db.execute('UPDATE jobs SET revision=?,binding=? WHERE id=?',(rev+1,digest(binding),job)); return rev+1
        return self.txn(op)
    def check_records(self, records):
        for r in records.values():
            for a in r['artifacts']: actual(self.root,a)
    def advance(self, job, gate, record):
        def op():
            rev,binding=self.current(job); records=self.records(job,rev); self.check_records(records)
            require(gate in GATES and len(records)<len(GATES) and gate==GATES[len(records)],'gate out of order')
            require(record.get('job_binding')==binding and record.get('controller_verified') is True,'unverified/stale gate')
            arts=record.get('artifacts',[]); kinds={a['kind'] for a in arts}
            require(REQUIRED[gate] <= kinds,'required gate artifacts absent')
            for a in arts: actual(self.root,a)
            require(record.get('verdict')=='pass' and not record.get('major_issues'),'gate not passed')
            if gate in OWNER:
                # Host must obtain real owner event with exact gate content binding;
                # P05 additional plan/method/prototype/final bindings still required.
                owner_approval(record.get('approval',{}),gate,{'job':job,'revision':rev,'content':digest(arts),'job_binding':binding})
            self.db.execute('INSERT INTO events(job,revision,gate,payload,created) VALUES(?,?,?,?,?)',(job,rev,gate,json.dumps(record,sort_keys=True),time.time_ns()))
        return self.txn(op)
    def issue(self, job, ticket, ttl=120):
        # Ticket MUST already pass professional_gate.authorize_dispatch and host checks.
        import secrets
        def op():
            rev,binding=self.current(job); records=self.records(job,rev); self.check_records(records)
            require(ticket.get('job_binding')==binding and ticket.get('controller_authorized') is True,'untrusted ticket')
            stage=ticket.get('stage'); require(stage in ('G07','G09','G10','G14'),'bad stage')
            require(len(records)==GATES.index(stage),'wrong dispatch stage')
            require(0<ttl<=3600 and ticket.get('task_id') and ticket.get('invocation_id'),'invalid permit scope')
            token=secrets.token_hex(32); self.db.execute('INSERT INTO permits(id,job,revision,task,binding,expires) VALUES(?,?,?,?,?,?)',(token,job,rev,ticket['task_id'],digest(ticket),int(time.time())+ttl)); return token
        return self.txn(op)
    def consume(self, job, token, ticket):
        def op():
            rev,binding=self.current(job); records=self.records(job,rev); self.check_records(records)
            row=self.db.execute('SELECT job,revision,task,binding,expires,used FROM permits WHERE id=?',(token,)).fetchone()
            require(row is not None and row[:4]==(job,rev,ticket.get('task_id'),digest(ticket)) and row[4]>int(time.time()) and row[5]==0,'permit invalid, stale, expired or reused')
            require(ticket.get('job_binding')==binding and len(records)==GATES.index(ticket['stage']),'stale stage')
            self.db.execute('UPDATE permits SET used=1 WHERE id=?',(token,))
        return self.txn(op)
    def status(self,job):
        rev,binding=self.current(job); records=self.records(job,rev); self.check_records(records)
        return {'revision':rev,'binding':binding,'passed':list(records),'next':GATES[len(records)] if len(records)<len(GATES) else None}


def probe_media(path):
    """Real basic FFmpeg decode/probe. No claim of artistic or audio listening review."""
    require(shutil.which('ffmpeg') and shutil.which('ffprobe'),'ffmpeg/ffprobe unavailable')
    p=Path(path).resolve(); require(p.is_file() and p.stat().st_size>0,'media missing')
    result=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)],capture_output=True,text=True,check=True,timeout=60)
    data=json.loads(result.stdout); require(bool(data.get('streams')),'no streams')
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:v?','-map','0:a?','-f','null','-'],capture_output=True,check=True,timeout=300)
    return {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'streams':data['streams'],'format':data['format'],'decode':'pass','creative_review':'UNVERIFIED'}
```

## Embedded: runtime/test_studio_runtime.py
```python
import tempfile, unittest, copy
from pathlib import Path
from studio_runtime import *
from professional_gate import filehash, Rejected

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.root=Path(self.tmp.name)
        self.db=self.root/'ledger.sqlite'; self.l=Ledger(self.db,self.root); self.addCleanup(self.l.close); self.l.start('job',{'brief':'fixture'})
    def artifact(self,kind):
        p=self.root/(kind+'.txt'); p.write_text(kind); return {'path':p.name,'kind':kind,'sha256':filehash(p)}
    def record(self,g):
        rev,b=self.l.current('job'); arts=[self.artifact(k) for k in sorted(REQUIRED[g])]; r={'job_binding':b,'controller_verified':True,'artifacts':arts,'verdict':'pass'}
        if g in OWNER: r['approval']={'authenticated_owner_event':True,'event_id':'fixture-'+g,'gate':g,'decision':'approve','binding':{'job':'job','revision':rev,'content':digest(arts),'job_binding':b}}
        return r
    def advance(self,n):
        for g in GATES[:n]: self.l.advance('job',g,self.record(g))
    def ticket(self): return {'task_id':'t','invocation_id':'fixture','stage':'G07','job_binding':self.l.current('job')[1],'controller_authorized':True}
    def test_full_fixture(self): self.advance(15); self.assertIsNone(self.l.status('job')['next'])
    def test_out_of_order(self):
        with self.assertRaises(Rejected): self.l.advance('job','G02',self.record('G02'))
    def test_untrusted(self):
        r=self.record('G01'); r['controller_verified']=False
        with self.assertRaises(Rejected): self.l.advance('job','G01',r)
    def test_missing_artifact(self):
        r=self.record('G01'); r['artifacts'].pop()
        with self.assertRaises(Rejected): self.l.advance('job','G01',r)
    def test_approval(self):
        self.advance(4); r=self.record('G05'); r['approval']['authenticated_owner_event']=False
        with self.assertRaises(Rejected): self.l.advance('job','G05',r)
    def test_permit_once(self):
        self.advance(6); t=self.ticket(); p=self.l.issue('job',t); self.l.consume('job',p,t)
        with self.assertRaises(Rejected): self.l.consume('job',p,t)
    def test_permit_early(self):
        with self.assertRaises(Rejected): self.l.issue('job',self.ticket())
    def test_revision(self):
        self.advance(6); t=self.ticket(); p=self.l.issue('job',t); self.l.restart_revision('job',{'brief':'changed'})
        with self.assertRaises(Rejected): self.l.consume('job',p,t)
        self.assertEqual(self.l.status('job')['next'],'G01')
    def test_tamper(self):
        self.advance(1); (self.root/'brief.txt').write_text('changed')
        with self.assertRaises(Rejected): self.l.status('job')
    def test_reopen(self):
        self.advance(2); other=Ledger(self.db,self.root)
        try: self.assertEqual(other.status('job')['next'],'G03')
        finally: other.close()
    def test_changed_ticket(self):
        self.advance(6); t=self.ticket(); p=self.l.issue('job',t); t['invocation_id']='other'
        with self.assertRaises(Rejected): self.l.consume('job',p,t)
    def test_method_missing(self):
        with self.assertRaises(Rejected): validate_method(self.root,{},'R08','ffmpeg','test')
    def test_competency_wrong_scope(self):
        from professional_gate import MODELS
        def ident(lane,i):return {'lane':lane,'effective_model':MODELS[lane],'effective_effort':'high','verified_by_host':True,'invocation_id':i}
        r={'worker':ident('PRODUCTION','w'),'reviewer':ident('REVIEW','r'),'role':'R08','backend':'ffmpeg','backend_version':'1','method_hash':'m','controller_verified':True,'verdict':'pass','artifacts':[self.artifact('clip')],'checks':{'curve':'pass'}}
        competency(self.root,r,'R08','PRODUCTION','ffmpeg','1','m')
        with self.assertRaises(Rejected): competency(self.root,r,'R08','PRODUCTION','ffmpeg','2','m')
if __name__=='__main__': unittest.main()
```

## Kết quả kiểm chứng lịch sử của seed runtime gốc (không phải máy người dùng)
- 39 unit tests: PASS (19 professional gate, 7 orchestrator, 13 runtime extension). Các test sử dụng fixture records, không xác thực Claude Code.
- Media smoke tối thiểu: FFmpeg tạo clip testsrc2 320×568, 30 fps, 3 giây, H.264 + AAC sine 48 kHz; FFprobe đọc 2 streams, full decode pass. Không kiểm chữ Việt, curve thực tế, mix, thẩm mỹ hay footage khách.
- Chưa chạy model/effort thật, native agent bridge, permissions adversarial, NLE adapters, full production hoặc user approval. Các capability này phải kiểm lại tại máy owner.

---

