"""V4 pha 2 bước 1 (chỉ đọc): kiểm kê bằng chứng hiện có cho R01–R29 theo trường role_dossier mục 13.4."""
import json, re, sqlite3
from pathlib import Path
R = Path(r'C:\Users\Admin\HDRE AI\Video Production Master')
rd = lambda p: (R / p).read_text(encoding='utf-8') if (R / p).exists() else ''
cards = rd('studio/AGENTS/Professional_Roles.md')
curr = rd('studio/AGENTS/Elite_Role_Curricula.md')
matrix = rd('studio/AGENTS/Role_Resource_And_Terminology_Matrix.md')
res = rd('shared-skills/hoang-dung-bds-video-doc/references/tai-nguyen-28-vai.md')
hoso = rd('shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md')

def expand(cell):
    ids = set()
    for a, b in re.findall(r'R(\d\d)\s*[–-]\s*R(\d\d)', cell):
        ids |= {f'R{i:02d}' for i in range(int(a), int(b) + 1)}
    ids |= set(re.findall(r'R\d\d', cell))
    return ids

krules = {}
for line in hoso.splitlines():
    m = re.match(r'\|\s*(K\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|', line)
    if m:
        k, _, vai, _, kiem = [x.strip() for x in m.groups()]
        for r in (expand(vai) or set()) | ({f'R{i:02d}' for i in range(1, 30)} if 'mọi vai' in vai else set()):
            krules.setdefault(r, []).append((k, kiem))

def section(text, rid):
    m = re.search(rf'^#+ .*\b{rid}\b.*$', text, re.M)
    if not m:
        return 0
    nxt = re.search(r'^#+ ', text[m.end():], re.M)
    return len(text[m.end(): m.end() + (nxt.start() if nxt else len(text))])

comp = R / 'studio/state/activation/A4_competency_method.json'
comp_txt = comp.read_text(encoding='utf-8') if comp.exists() else ''
rows = []
for i in range(1, 30):
    rid = f'R{i:02d}'
    ks = krules.get(rid, [])
    rows.append({
        'role': rid,
        'card_chars': section(cards, rid),
        'curriculum_chars': section(curr, rid),
        'matrix_mentions': len(re.findall(rf'\b{rid}\b', matrix)),
        'resource_mentions': len(expand(res) & {rid}) and len(re.findall(rf'\b{rid}\b', res)),
        'k_rules': [k for k, _ in ks],
        'k_machine': [k for k, c in ks if c and 'soát' not in c],
        'competency_mentions': len(re.findall(rf'\b{rid}\b', comp_txt)),
    })
db = sqlite3.connect(f'file:{R / "studio/state/ledger/studio.db"}?mode=ro', uri=True)
tables = [t for (t,) in db.execute("SELECT name FROM sqlite_master WHERE type='table'")]
ac = re.findall(r'\bAC\d\d\b', rd('studio/os/domains/D01_ACADEMY_KNOWLEDGE.md'))
out = {'roles': rows, 'studio_db_tables': tables, 'AC_ids_in_D01': sorted(set(ac)),
       'competency_file': str(comp.relative_to(R)) if comp.exists() else None,
       'competency_file_head': comp_txt[:600]}
print(json.dumps(out, ensure_ascii=False, indent=1))
