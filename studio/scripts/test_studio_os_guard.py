import copy,importlib.util,json,tempfile,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('studio_guard_under_test',Path(__file__).with_name('studio_os_guard.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class GuardTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.project=self.root/'project';self.project.mkdir()
        (self.root/'knowledge.md').write_text('source evidence',encoding='utf-8')
        (self.project/'proof.json').write_text('{"actual":"fixture"}',encoding='utf-8')
        self.guard=m.Guard(self.root,self.project,prefs_reader=lambda root:[])
        artifact=self.guard.ref('proof.json');self.artifact=artifact
        self.packet={'schema':'studio-os.context/1','project':'project','sources':[{'path':'knowledge.md','sha256':m.sha(self.root/'knowledge.md')}],
                    'preferences':[],'roles':[{'id':r,'knowledge_ids':[r,'K13']} for r in m.ROLES],
                    'policy':{'banned_style_ids':['chatgpt_uniform_dark_rounded_info_card']}}
        self.save('packet.json',self.packet)
        reviews=[{'id':rid,'disposition':'active','reason':'Fixture decision with real evidence','executor':'fixture-main',
                 'knowledge_ids':[rid],'decisions':['Use the fixture source for the test'],
                 'evidence':[artifact],'inputs':[artifact],'outputs':[artifact],
                 'mastery_claimed':False,'review_kind':'self_review_separate_pass'} for rid in m.ROLES]
        self.work={'schema':'studio-os.coordination/1','packet_sha256':m.sha(self.project/'packet.json'),
                   'producer_executor':'fixture-main','roles':reviews,
                   'handoffs':[{'from':m.ROLES[i],'to':m.ROLES[i+1],'artifact':artifact} for i in range(27)],
                   'contract':{'mode':'TARGETED_REVISION','raw_request':'Change only typography',
                               'allowed_changes':['text'], 'protected':[{**artifact,'kind':'timeline'},{**artifact,'kind':'audio'}]},
                   'design':{'recipes':[{'knowledge_id':'K13','source':self.packet['sources'][0]}],
                             'evidence':[artifact],'elements':[{'knowledge_ids':['K13'],'style_id':'free_type'}]},
                   'stage':'PROTOTYPE_AUTHORIZED',
                   'qc':{'full_decode':True,'glyph_coverage':True,'protected_timeline_equal':True,'audio_unchanged':True,'actual_frame_review':True,'evidence':[artifact]}}

    def save(self,name,data):
        (self.project/name).write_text(json.dumps(data),encoding='utf-8')

    def check(self,phase='render'):
        self.save('roles.json',self.work)
        return self.guard.check('packet.json','roles.json',phase)

    def blocked(self):self.assertEqual(self.check()['status'],'BLOCKED')

    def test_complete_traceable_fixture_passes(self):self.assertEqual(self.check('delivery')['status'],'PASS')
    def test_listing_only_role_names_is_rejected(self):
        self.work['roles']=[{'id':r} for r in m.ROLES];self.blocked()
    def test_missing_or_duplicate_role_rejected(self):
        self.work['roles'][-1]=copy.deepcopy(self.work['roles'][0]);self.blocked()
    def test_stale_knowledge_rejected(self):
        (self.root/'knowledge.md').write_text('changed');self.blocked()
    def test_stale_artifact_rejected(self):
        (self.project/'proof.json').write_text('{"changed":true}');self.blocked()
    def test_unknown_knowledge_id_rejected(self):
        self.work['roles'][13]['knowledge_ids']=['K999'];self.blocked()
    def test_banned_visual_signature_rejected(self):
        self.work['design']['elements'][0].update(dark_rounded_card=True,tiny_uppercase_label=True,vertical_rule=True,large_italic_serif=True);self.blocked()
    def test_banned_template_id_rejected(self):
        self.work['design']['elements'][0]['style_id']='chatgpt_uniform_dark_rounded_info_card';self.blocked()
    def test_broken_handoff_hash_rejected(self):
        self.work['handoffs'][0]['artifact']={'path':'proof.json','sha256':'wrong'};self.blocked()
    def test_disconnected_integration_rejected(self):
        self.work['handoffs']=[];self.blocked()
    def test_self_review_cannot_claim_independence(self):
        self.work['roles'][25]['review_kind']='independent';self.blocked()
    def test_missing_lock_and_approval_rejected(self):
        self.work['contract']['protected']=[];self.work['stage']='WAITING_FOR_APPROVAL';self.blocked()
    def test_fake_knowledge_recipe_rejected(self):
        self.work['design']['recipes'][0]['source']['sha256']='fake';self.blocked()
    def test_delivery_missing_audio_comparison_rejected(self):
        self.work['qc']['audio_unchanged']=False
        self.assertEqual(self.check('delivery')['status'],'BLOCKED')
    def test_new_preference_invalidates_context(self):
        self.guard.prefs_reader=lambda root:[{'id':1,'text':'new OWNER decision'}];self.blocked()
    def test_context_cannot_cross_projects(self):
        self.packet['project']='another-project';self.save('packet.json',self.packet)
        self.work['packet_sha256']=m.sha(self.project/'packet.json');self.blocked()
    def test_path_escape_rejected(self):
        self.work['roles'][0]['evidence']=[{'path':'../outside','sha256':'fake'}]
        with self.assertRaises(ValueError):self.check()

if __name__=='__main__':unittest.main(verbosity=2)
