"""Studio OS preflight over the existing orchestrator; no new DB, permits or host sandbox.

compile PROJECT --out PATH: read real R01–R28, knowledge, OWNER preferences.
check PROJECT --packet PATH --coordination PATH [--phase render|delivery]
run PROJECT TASK --packet PATH --coordination PATH: check then existing Gate.
All output/evidence references are project-relative and content-hashed.
"""
import argparse
import contextlib
import hashlib
import importlib.util
import json
import os
import re
import sqlite3
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
ROLES=[f'R{i:02d}' for i in range(1,29)]
POLICY='studio/knowledge/policies/owner-video-style-20261201.json'

def sha(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def read(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def preferences(root):
    path=(Path(root)/'studio/state/ledger/studio.db').resolve()
    with contextlib.closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as c:
        c.execute('PRAGMA query_only=ON')
        return [{'id':r[0],'text':r[1]} for r in c.execute("SELECT id,text FROM events WHERE field='preferences' AND closed_by IS NULL AND source<>'close' ORDER BY id")]

class Guard:
    def __init__(self,root,project,prefs_reader=preferences):
        self.root=Path(root).resolve();self.project=Path(project).resolve();self.prefs_reader=prefs_reader
        if not self.project.is_relative_to(self.root):raise ValueError('Project ngoài workspace')

    def local(self,name,base=None):
        base=base or self.project
        p=(base/name).resolve()
        if not p.is_relative_to(base) or p==base:raise ValueError('Đường dẫn vượt scope: '+name)
        return p

    def ref(self,name):
        p=self.local(name)
        if not p.is_file():raise ValueError('Thiếu artifact: '+name)
        return {'path':name,'sha256':sha(p)}

    def compile(self,out):
        adapter=load_module('studio_guard_codex_adapter',self.root/'.codex/studio/codex_adapter.py').Adapter(self.root)
        canonical=adapter.canonical()
        cards=(self.root/'studio/AGENTS/Professional_Roles.md').read_text(encoding='utf-8')
        source_names=['studio/os/01_CORE.md','studio/os/00_INDEX.md','studio/os/domains/D03_WORKFLOW_APPROVAL_QC.md',
          'studio/os/domains/D01_ACADEMY_KNOWLEDGE.md','studio/AGENTS/Professional_Roles.md',
          'shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md',
          'shared-skills/hoang-dung-bds-video-doc/SKILL.md',
          'shared-skills/hoang-dung-bds-video-doc/references/nguon-pinterest-caption-mau-motion-2026-11-28.md',
          'shared-skills/hoang-dung-bds-video-doc/references/nguon-pinterest-typography-2026-11-28.md',POLICY]
        roles=[]
        for rid in ROLES:
            packet=adapter.role(rid)
            match=re.search(r'^## '+rid+r' — .*?(?=^## R\d\d — |\Z)',cards,re.M|re.S)
            if not match:raise ValueError('Thiếu thẻ '+rid)
            roles.append({'id':rid,'card_ref':packet['card_ref'],'card_sha':packet['card_sha'],'card_text':match[0],
                          'knowledge_ids':[rid]+[l['id'] for l in packet['lessons']]+[l['id'] for l in packet['reference_lessons']],
                          'lessons':packet['lessons'],'reference_lessons':packet['reference_lessons'],
                          'competency':packet['competency'],'mastery_claimed':False})
            for lesson in packet['lessons']+packet['reference_lessons']:
                if lesson.get('ref'):
                    name=lesson['ref'].split('#')[0]
                    if (self.root/name).is_file():source_names.append(name)
        sources=[{'path':n,'sha256':sha(self.local(n,self.root))} for n in sorted(set(source_names))]
        result={'schema':'studio-os.context/1','project':str(self.project.relative_to(self.root)).replace('\\','/'),
                'canonical_manifest_sha256':canonical,'sources':sources,'preferences':self.prefs_reader(self.root),
                'roles':roles,'policy':read(self.root/POLICY),
                'meaning':'Loaded real knowledge packets; this does not prove understanding, mastery or execution.'}
        target=self.local(out)
        if target.exists():raise ValueError('Context đã có; dùng revision mới')
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        return {'status':'COMPILED','roles':len(roles),'packet':out,'sha256':sha(target)}

    def check(self,packet_name,coord_name,phase='render'):
        errors=[]
        def must(value,message):
            if not value:errors.append(message)
        packet_path=self.local(packet_name); packet=read(packet_path); work=read(self.local(coord_name))
        must(packet.get('schema')=='studio-os.context/1','Sai schema context')
        must(packet.get('project')==str(self.project.relative_to(self.root)).replace('\\','/'),'Context thuộc dự án khác')
        must(work.get('schema')=='studio-os.coordination/1','Sai schema coordination')
        must(work.get('packet_sha256')==sha(packet_path),'Context packet stale hoặc không khớp')
        for source in packet.get('sources',[]):
            p=self.local(source['path'],self.root)
            must(p.is_file() and sha(p)==source['sha256'],'Nguồn tri thức đã đổi: '+source['path'])
        must(packet.get('preferences')==self.prefs_reader(self.root),'Preference OWNER đổi; phải compile lại')
        role_packets={r['id']:r for r in packet.get('roles',[])}
        must(set(role_packets)==set(ROLES),'Context chưa có đúng R01–R28')
        reviews=work.get('roles',[]); role_work={r.get('id'):r for r in reviews}
        must(len(reviews)==28 and set(role_work)==set(ROLES),'Chưa rà soát đủ 28 vai hoặc có vai trùng')
        for rid in ['R01','R23','R24','R26','R27','R28']:
            must(role_work.get(rid,{}).get('disposition')=='active',rid+': vai điều phối/tích hợp/render/review bắt buộc tham gia')
        def check_ref(ref):
            if not isinstance(ref,dict) or not ref.get('path') or not ref.get('sha256'):
                errors.append('Artifact chưa có path/hash thực');return None
            p=self.local(ref['path'])
            must(p.is_file() and sha(p)==ref['sha256'],'Artifact thiếu/stale: '+ref['path'])
            return ref['path']
        for rid,row in role_work.items():
            if rid not in role_packets:continue
            must(row.get('disposition') in ('active','consulted','not_applicable'),rid+': chưa quyết định vai trò')
            must(bool(row.get('reason')) and bool(row.get('executor')),rid+': thiếu lý do hoặc người thực hiện thật')
            refs=row.get('knowledge_ids',[])
            must(bool(refs) and set(refs)<=set(role_packets[rid]['knowledge_ids']),rid+': chưa liên hệ tri thức đúng vai')
            must(bool(row.get('decisions')),rid+': chỉ ghi tên vai, chưa có quyết định')
            must(bool(row.get('evidence')),rid+': chưa có bằng chứng cho quyết định')
            for artifact in row.get('evidence',[]):check_ref(artifact)
            for artifact in row.get('inputs',[])+row.get('outputs',[]):check_ref(artifact)
            if row.get('disposition')=='active':
                must(bool(row.get('inputs')) and bool(row.get('outputs')),rid+': chưa có input/output để bàn giao')
            must(not row.get('mastery_claimed'),rid+': không được tự nâng competency')
            if row.get('review_kind')=='independent':
                must(row.get('executor')!=work.get('producer_executor'),rid+': không được giả review độc lập')
        handoffs=work.get('handoffs',[])
        must(bool(handoffs),'Thiếu bàn giao liên vai')
        edges=set()
        for h in handoffs:
            src=h.get('from');dst=h.get('to');artifact=h.get('artifact')
            must(src in role_work and dst in role_work and src!=dst,'Bàn giao sai vai')
            check_ref(artifact)
            if src in role_work and dst in role_work:
                must(artifact in role_work[src].get('outputs',[]) and artifact in role_work[dst].get('inputs',[]),'Bàn giao không được producer/consumer đối chiếu cùng hash')
                edges.add((src,dst))
        # A connected path to Integration/Render/Review is necessary; listing 28 roles is insufficient.
        def reachable(start,end):
            seen={start}
            while True:
                new={b for a,b in edges if a in seen}-seen
                if not new:return end in seen
                seen|=new
        for end in ['R23','R24','R26','R27','R28']:
            must(reachable('R01',end),'Thiếu chuỗi bàn giao từ R01 tới '+end)
        contract=work.get('contract',{})
        must(bool(contract.get('raw_request')) and bool(contract.get('allowed_changes')),'Thiếu Task Contract/scope')
        must(contract.get('mode') in ('NEW_PRODUCTION','TARGETED_REVISION','AUTHORIZED_PROTOTYPE'),'Sai mode')
        if contract.get('mode')=='TARGETED_REVISION':
            must({'timeline','audio'}<={item.get('kind') for item in contract.get('protected',[])},'Revision thiếu khóa timeline hoặc audio')
        for lock in contract.get('protected',[]):
            current=self.local(lock['path']);must(current.is_file() and sha(current)==lock['sha256'],'Baseline được bảo vệ đã đổi: '+lock['path'])
        design=work.get('design',{})
        must(bool(design.get('recipes')),'Chưa có bố cục truy về kiến thức đã học')
        known={kid for r in role_packets.values() for kid in r.get('knowledge_ids',[])}
        source_hashes={r['path']:r['sha256'] for r in packet.get('sources',[])}
        for recipe in design.get('recipes',[]):
            must(isinstance(recipe,dict),'Recipe phải chỉ rõ tri thức và nguồn')
            if not isinstance(recipe,dict):continue
            must(recipe.get('knowledge_id') in known,'Recipe dùng tri thức không có trong context')
            source=recipe.get('source',{})
            must(bool(source.get('path')) and source_hashes.get(source.get('path'))==source.get('sha256'),'Recipe chưa truy về nguồn đã nạp/đã kiểm hash')
        for ref in design.get('evidence',[]):check_ref(ref)
        must(bool(design.get('evidence')),'Chưa có mẫu thiết kế thật để soát')
        for item in design.get('elements',[]):
            banned=item.get('style_id') in packet.get('policy',{}).get('banned_style_ids',[])
            signature=(item.get('dark_rounded_card') and item.get('tiny_uppercase_label') and item.get('vertical_rule') and item.get('large_italic_serif'))
            must(not (banned or signature),'Thiết kế dùng lại mẫu card AI bị OWNER cấm')
            must(bool(item.get('knowledge_ids')) and set(item['knowledge_ids'])<=known,'Thành phần thiết kế chưa chỉ rõ bài học hợp lệ')
        must(work.get('stage') in ('PROTOTYPE_AUTHORIZED','AUTHORIZED'),'Chưa ở giai đoạn được phép thực hiện')
        if phase=='delivery':
            qc=work.get('qc',{})
            for key in ['full_decode','glyph_coverage','protected_timeline_equal','audio_unchanged','actual_frame_review']:
                must(qc.get(key) is True,'Chưa kiểm '+key)
            for ref in qc.get('evidence',[]):check_ref(ref)
            must(bool(qc.get('evidence')),'Thiếu bằng chứng QC output thật')
        return {'status':'PASS' if not errors else 'BLOCKED','phase':phase,'roles_reviewed':len(role_work),
                'errors':errors,'limits':'Checks process/evidence in this route; does not prove artistic quality, comprehension, native trust or whole-host enforcement.'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['compile','check','run']);p.add_argument('project');p.add_argument('task',nargs='?')
    p.add_argument('--out');p.add_argument('--packet');p.add_argument('--coordination');p.add_argument('--phase',choices=['render','delivery'],default='render')
    a=p.parse_args();project=(ROOT/a.project).resolve();g=Guard(ROOT,project)
    if a.action=='compile':
        if not a.out:p.error('compile cần --out')
        result=g.compile(a.out)
    else:
        if not a.packet or not a.coordination:p.error('cần --packet và --coordination')
        result=g.check(a.packet,a.coordination,a.phase)
        if result['status']!='PASS':print(json.dumps(result,ensure_ascii=False,indent=2));return 2
        if a.action=='run':
            if not a.task:p.error('run cần TASK')
            # Reuse the existing orchestrator's DAG, freshness receipts and single-writer lock.
            cmd=[sys.executable,'-B','-X','utf8',str(ROOT/'studio/runtime/orchestrator.py'),str(project),'run',a.task]
            subprocess=__import__('subprocess');subprocess.run(cmd,check=True)
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0

if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,KeyError,OSError,sqlite3.Error) as e:
        print(json.dumps({'status':'BLOCKED','reason':str(e)},ensure_ascii=False),file=sys.stderr);sys.exit(2)
