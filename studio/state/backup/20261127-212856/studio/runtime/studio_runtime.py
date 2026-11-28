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
