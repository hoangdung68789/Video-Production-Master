import copy, tempfile, unittest
from pathlib import Path
from professional_gate import *

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.root=Path(self.tmp.name)
        def artifact(name,content,kind):
            p=self.root/name;p.write_bytes(content)
            return {'path':name,'sha256':filehash(p),'kind':kind,'derivation_verified_by_controller':True}
        self.a=artifact('a',b'baseline','baseline'); self.b=artifact('b',b'candidate','preview'); self.m=artifact('m',b'master','master')
        self.m.update(verified_content_of=self.b['sha256'],post_encode_verified_by_controller=True)
        self.plan={'roles':{'editor':['PRODUCTION']},'tasks':{'t':{'role':'editor','lane':'PRODUCTION','stage':'G07','deps':[],'method_id':'cut','required_evidence':['preview'],'expert_required':True}},'sources':[self.a], 'baseline_sha256':self.a['sha256'],'rubric':{'motion':{'protected':True,'target':True},'color':{'protected':True,'target':False}}}
        self.methods={'t':{'method_id':'cut','parameter':1}}
        self.bind=locks(self.plan,self.methods)
        def approval(g,b):return {'gate':g,'binding':b,'authenticated_owner_event':True,'event_id':'owner-'+g,'decision':'approve'}
        self.events={'G05':approval('G05',{'plan':self.bind['plan']}),'G06':approval('G06',self.bind),'G08':approval('G08',{**self.bind,'prototype':self.b['sha256']})}
        def ident(lane,i):return {'lane':lane,'effective_model':MODELS[lane],'effective_effort':'high','verified_by_host':True,'invocation_id':i}
        self.worker={**ident('PRODUCTION','w'),'task_id':'t','role':'editor'}
        self.ticket=self.dispatch()
        self.output={**self.ticket,'method_id':'cut','technical_verified_by_controller':True,'artifacts':[self.b]}
        self.h={**ident('REVIEW','h'),'locks':self.bind,'artifact_binding':digest([self.b]),'verdict':'pass','coverage_verified_by_controller':True}
        self.x={**ident('EXPERT_REVIEW','x'),'locks':self.bind,'artifact_binding':digest([self.b]),'verdict':'pass','coverage_verified_by_controller':True}
        self.review={**self.x,'baseline_sha256':self.a['sha256'],'candidate_sha256':self.b['sha256'],'technical_pass':True,'author_invocation_id':'w','render_manifest_sha256':'fixture-manifest','verdicts':{'motion':'better','color':'same'}}
        self.final=approval('G15',{**self.bind,'candidate':self.b['sha256'],'render_manifest':'fixture-manifest'})
    def dispatch(self):return authorize_dispatch('t',self.plan,self.methods,self.events,self.worker,self.root,{},self.b)
    def accept(self):return accept_task(self.root,self.ticket,self.plan['tasks']['t'],self.output,self.h,self.x)
    def promote(self):return authorize_promotion(self.root,self.plan,self.methods,self.a,self.b,self.m,self.review,self.final)
    def reject(self,func):
        with self.assertRaises(Rejected):func()
    def test_good_chain(self):self.accept();self.promote()
    def test_wrong_model(self):self.worker['effective_model']=MODELS['DIRECTOR'];self.reject(self.dispatch)
    def test_wrong_effort(self):self.worker['effective_effort']='medium';self.reject(self.dispatch)
    def test_wrong_role(self):self.worker['role']='color';self.reject(self.dispatch)
    def test_missing_plan(self):del self.events['G05'];self.reject(self.dispatch)
    def test_method_change(self):self.methods['t']['parameter']=2;self.reject(self.dispatch)
    def test_missing_prototype_approval(self):
        self.plan['tasks']['t']['stage']='G09';self.bind=locks(self.plan,self.methods)
        self.events['G05']['binding']={'plan':self.bind['plan']};self.events['G06']['binding']=self.bind
        del self.events['G08'];self.reject(self.dispatch)
    def test_missing_evidence(self):self.output['artifacts']=[];self.reject(self.accept)
    def test_self_review(self):self.h['invocation_id']='w';self.reject(self.accept)
    def test_tampered_artifact(self):(self.root/'b').write_bytes(b'wrong');self.reject(self.accept)
    def test_missing_expert(self):self.x=None;self.reject(self.accept)
    def test_protected_regression(self):self.review['verdicts']['color']='worse';self.reject(self.promote)
    def test_no_improvement(self):self.review['verdicts']['motion']='same';self.reject(self.promote)
    def test_unknown_quality(self):self.review['verdicts']['color']='unknown';self.reject(self.promote)
    def test_stale_final(self):self.final['binding']['candidate']='wrong';self.reject(self.promote)
    def test_untrusted_approval(self):self.final['authenticated_owner_event']=False;self.reject(self.promote)
    def test_baseline_changed(self):(self.root/'a').write_bytes(b'changed');self.reject(self.promote)
    def test_master_unverified(self):self.m['post_encode_verified_by_controller']=False;self.reject(self.promote)
    def test_dependency_missing(self):
        self.plan['tasks']['t']['deps']=['missing'];self.bind=locks(self.plan,self.methods)
        self.events['G05']['binding']={'plan':self.bind['plan']};self.events['G06']['binding']=self.bind;self.reject(self.dispatch)

if __name__=='__main__':unittest.main()
