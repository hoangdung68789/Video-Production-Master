"""S5 canary tĩnh (MIG-20261129-02): bề mặt host tự nạp không còn chỉ thị ELITE. Chỉ đọc; in JSON ra stdout."""
import json, re, sys
from pathlib import Path
R = Path(r'C:\Users\Admin\HDRE AI\Video Production Master')
ELITE_FILES = ['studio/MASTER.md'] + [f'studio/core/{n}.md' for n in (
    'Professional_Control', 'Studio_Operating_System', 'Runtime_Implementation', 'Operating_Rules', 'Execution_Contract',
    'Continuity', 'Skill_Router', 'Self_Bootstrap', 'Decision_Engine', 'Elite_Module_Integration')] + \
    [f'studio/RUNTIME/{n}.md' for n in ('Studio_Runtime', 'Learning_Gate', 'Professional_Gate', 'Reference_Execution_Gate', 'Expert_Gate')]
ELITE_CODE = re.compile(r'\b(P(0\d|1[0-2])|L0\d|X(0\d|1[01])|O(0\d|1[01]))\b')
res = []


def chk(name, ok, detail):
    res.append({'test': name, 'status': 'pass' if ok else 'fail', 'detail': detail})


# 1. CLAUDE.md + import: không trỏ file ELITE làm chỉ thị
claude = (R / 'CLAUDE.md').read_text(encoding='utf-8')
imports = re.findall(r'^@(\S+)', claude, re.M)
loaded = {'CLAUDE.md': claude} | {i: (R / i).read_text(encoding='utf-8') for i in imports}
hits = [(f, e) for f, t in loaded.items() for e in ELITE_FILES if e.split('/')[-1] in t and 'LƯU TRỮ' not in t]
chk('C1_claude_md_imports', imports == ['studio/os/01_CORE.md', 'shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md'] and not hits,
    {'imports': imports, 'elite_refs_unlabeled': hits})
chk('C2_no_claude_local_or_rules', not (R / 'CLAUDE.local.md').exists() and not list((R / '.claude').glob('rules/**/*.md')),
    {'CLAUDE.local.md': (R / 'CLAUDE.local.md').exists(), 'rules': [str(p) for p in (R / '.claude').glob('rules/**/*.md')]})
# 2. Mô tả skill (host luôn nạp frontmatter): không còn mã P/L/X/O ELITE, không "ELITE"
bad = []
for s in sorted((R / '.claude' / 'skills').glob('*/SKILL.md')):
    fm = s.read_text(encoding='utf-8').split('---')[1]
    d = re.search(r'^description:(.*)$', fm, re.M).group(1)
    if 'ELITE' in d or ELITE_CODE.search(d):
        bad.append((s.parent.name, ELITE_CODE.findall(d)[:3], 'ELITE' in d))
chk('C3_skill_descriptions_clean', not bad, {'skills_checked': len(list((R / '.claude' / 'skills').glob('*/SKILL.md'))), 'bad': bad})
# 3. Skill tri thức có nhãn KNOW_HEAD; file ELITE có nhãn LƯU TRỮ
nolabel = [s.parent.name for s in (R / '.claude' / 'skills').glob('*/SKILL.md')
           if 'SINH TỰ ĐỘNG' in s.read_text(encoding='utf-8') and 'Tri thức tham khảo' not in s.read_text(encoding='utf-8')]
chk('C4_generated_skills_labeled', not nolabel, {'missing_KNOW_HEAD': nolabel})
arch = {e: 'LƯU TRỮ' in (R / e).read_text(encoding='utf-8')[:600] for e in ELITE_FILES if (R / e).exists()}
chk('C5_elite_files_archived_label', all(arch.values()) and len(arch) == len(ELITE_FILES), arch)
# 4. Router + AGENTS.md không đưa file ELITE vào luồng nạp
router = (R / '.claude/skills/video-studio/SKILL.md').read_text(encoding='utf-8')
agents = (R / 'AGENTS.md').read_text(encoding='utf-8')
r_load = router.split('**LƯU TRỮ, không nạp')[0] + router.split('## Nạp theo nhiệm vụ')[1].split('## Profile')[0]
chk('C6_router_routes_studio_os', 'studio/os/' in router and not any(e.split('/')[-1] in r_load for e in ELITE_FILES)
    and 'Theo P05' not in router, {'studio_os_ref': 'studio/os/' in router})
a_load = re.sub(r'`studio/MASTER\.md`[^\n]*?là LƯU TRỮ[^\n]*?chỉ thị\.', '', agents)  # bỏ đúng câu gắn nhãn lưu trữ
chk('C7_agents_md_routes_studio_os', 'studio/os/01_CORE.md' in agents and not any(e.split('/')[-1] in a_load for e in ELITE_FILES[:11]),
    {'refs_before_archive_note': [e for e in ELITE_FILES if e.split('/')[-1] in a_load]})
# 5. MEMORY.md chỉ là index, không có chỉ thị legacy
mem = (R / 'MEMORY.md').read_text(encoding='utf-8')
chk('C8_memory_index_only', 'chỉ là index' in mem and 'Góp ý của Dũng' not in mem and len(mem.splitlines()) < 30, {'lines': len(mem.splitlines())})
# 6. Lệnh đề xuất còn trỏ MEMORY.md làm nguồn góp ý?
stale = [str(p.relative_to(R)) for p in [R / 'studio/scripts/hook_luat.py', R / '.claude/skills/luat-bat-buoc/SKILL.md',
         R / 'shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md'] if re.search(r'MEMORY(\.md)?\W+(phần )?"?Góp ý', p.read_text(encoding='utf-8'))]
chk('C9_no_memory_feedback_pointer', not stale, {'stale': stale})
out = {'run': 'S5-canary-static', 'migration': 'MIG-20261129-02', 'results': res,
       'summary': {k: sum(r['status'] == k for r in res) for k in ('pass', 'fail')}}
print(json.dumps(out, ensure_ascii=False, indent=1))
sys.exit(1 if out['summary']['fail'] else 0)
