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
