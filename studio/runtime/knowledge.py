"""Pha 2 mục 11 (TC-20261129-03 Đ1–Đ3, Dũng duyệt 29/11/2026): role dossier, competency, gap, knowledge graph.

Cùng store authoritative `studio/state/ledger/studio.db` với sổ phiên (mục 5.1: không tạo DB thứ hai).
- Mọi bảng append-only. Đổi trạng thái = thêm bản ghi mới (`rev` tăng, hoặc `supersedes`), không sửa, không xoá.
- Dossier chỉ trỏ tới thẻ vai bằng đường dẫn + sha (Tri thức), không chép nội dung.
- Competency mặc định UNASSESSED. Nâng level phải có evidence và evaluator khác vai (mục 5.5: không tự chấm).

Lệnh: seed | coverage | role <Rxx>
"""
import hashlib, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import notebook as nb  # noqa: E402

ROOT = nb.ROOT
CARDS = 'studio/AGENTS/Professional_Roles.md'
HOSO = 'shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md'
COVERAGE_MD = ROOT / 'studio/knowledge/pha2/COVERAGE.md'
LEVELS = ['UNASSESSED', 'L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7']  # mục 5.5
NODE_TYPES = {'role', 'skill', 'concept', 'term', 'method', 'tool', 'resource', 'source', 'lesson', 'failure', 'lab',
              'evidence', 'competency', 'check'}  # mục 5.6 (+ check: mã máy kiểm của kiem_vai_tro.py)
EDGE_TYPES = {'REQUIRES', 'RELATED_TO', 'USED_BY', 'IMPLEMENTED_BY', 'VALIDATED_BY', 'CONFLICTS_WITH', 'FAILS_WHEN',
              'TRANSFERS_TO', 'AFFECTS', 'SUPERSEDES'}
DOSSIER_FIELDS = ['accountability', 'activation_predicates', 'exclusions', 'inputs', 'deliverables', 'academy_dimensions',
                  'knowledge_root_ids', 'supporting_role_ids', 'competency_record_ids', 'required_handoff_types',
                  'tool_capability_ids', 'resource_category_ids', 'known_failure_ids', 'source_ids', 'curriculum_gap_ids',
                  'test_fixture_ids', 'reviewer_route']  # mục 13.4

SCHEMA = '''
CREATE TABLE IF NOT EXISTS role_dossier(role_id TEXT NOT NULL, rev INTEGER NOT NULL, ts INTEGER NOT NULL, role_name TEXT NOT NULL,
    card_ref TEXT NOT NULL, card_sha TEXT NOT NULL, fields TEXT NOT NULL, status TEXT NOT NULL, source TEXT NOT NULL,
    PRIMARY KEY(role_id, rev));
CREATE TABLE IF NOT EXISTS competency(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, role_id TEXT NOT NULL,
    skill_id TEXT NOT NULL, level TEXT NOT NULL, target_level TEXT, evidence TEXT NOT NULL, evaluator TEXT, limitations TEXT,
    supersedes INTEGER REFERENCES competency(id), source TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS gap(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, gap_id TEXT NOT NULL, role_ids TEXT NOT NULL,
    trigger TEXT NOT NULL, required TEXT NOT NULL, observed TEXT NOT NULL, impact TEXT NOT NULL, status TEXT NOT NULL,
    evidence TEXT, supersedes INTEGER REFERENCES gap(id), source TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS kg_node(id TEXT PRIMARY KEY, ts INTEGER NOT NULL, type TEXT NOT NULL, label TEXT NOT NULL, ref TEXT,
    sha TEXT, status TEXT NOT NULL, provenance TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS kg_edge(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, src TEXT NOT NULL REFERENCES kg_node(id),
    type TEXT NOT NULL, dst TEXT NOT NULL REFERENCES kg_node(id), scope TEXT, confidence TEXT NOT NULL, status TEXT NOT NULL,
    provenance TEXT NOT NULL, UNIQUE(src, type, dst));
'''
for t in ('role_dossier', 'competency', 'gap', 'kg_node', 'kg_edge'):
    SCHEMA += (f"CREATE TRIGGER IF NOT EXISTS {t}_no_update BEFORE UPDATE ON {t} BEGIN SELECT RAISE(ABORT,'{t} append-only'); END;\n"
               f"CREATE TRIGGER IF NOT EXISTS {t}_no_delete BEFORE DELETE ON {t} BEGIN SELECT RAISE(ABORT,'{t} append-only'); END;\n")


class KnowledgeError(Exception):
    pass


def connect(db=None):
    c = nb.connect(db)
    c.executescript(SCHEMA)
    return c


def sha(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def node(c, nid, typ, label, ref=None, h=None, status='verified', prov='seed'):
    if typ not in NODE_TYPES:
        raise KnowledgeError(f'node type lạ {typ}')
    c.execute('INSERT OR IGNORE INTO kg_node VALUES(?,?,?,?,?,?,?,?)', (nid, nb.now(), typ, label, ref, h, status, prov))


def edge(c, src, typ, dst, prov, scope=None, confidence='verified', status='verified'):
    if typ not in EDGE_TYPES:
        raise KnowledgeError(f'edge type lạ {typ}')
    c.execute('INSERT OR IGNORE INTO kg_edge(ts,src,type,dst,scope,confidence,status,provenance) VALUES(?,?,?,?,?,?,?,?)',
              (nb.now(), src, typ, dst, scope, confidence, status, prov))


def assess(c, role_id, skill_id, level, evidence, evaluator, target=None, limitations=None, supersedes=None, source='owner'):
    """Ghi competency. UNASSESSED không cần evidence; level thật cần evidence + evaluator khác chính vai (mục 5.5)."""
    if level not in LEVELS:
        raise KnowledgeError(f'level lạ {level}')
    if level != 'UNASSESSED' and (not evidence or not evaluator or evaluator == role_id):
        raise KnowledgeError('nâng level cần evidence và evaluator độc lập (không tự chấm)')
    return c.execute('INSERT INTO competency(ts,role_id,skill_id,level,target_level,evidence,evaluator,limitations,supersedes,source) '
                     'VALUES(?,?,?,?,?,?,?,?,?,?)', (nb.now(), role_id, skill_id, level, target, json.dumps(evidence or [], ensure_ascii=False),
                                                     evaluator, limitations, supersedes, source)).lastrowid


def parse_cards(text):
    """{Rxx: (tên, đoạn thẻ)} từ các heading `## Rxx — tên`."""
    out = {}
    parts = re.split(r'^## (R\d\d) — (.*)$', text, flags=re.M)
    for i in range(1, len(parts) - 2, 3):
        out[parts[i]] = (parts[i + 1].strip(), parts[i + 2].split('\n---')[0].strip())
    return out


def expand_roles(cell, all_roles):
    ids = set(re.findall(r'R\d\d', cell))
    for a, b in re.findall(r'R(\d\d)\s*[–-]\s*R(\d\d)', cell):
        ids |= {f'R{i:02d}' for i in range(int(a), int(b) + 1)}
    if 'mọi vai' in cell:
        ids |= set(all_roles)
    return sorted(ids & set(all_roles))


def parse_lessons(text):
    """[(K, luật, ô vai, [mã kiểm])] từ bảng bài học của hồ sơ K."""
    out = []
    for line in text.splitlines():
        m = re.match(r'\|\s*(K\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|', line)
        if m:
            k, rule, vai, _, kiem = (x.strip() for x in m.groups())
            codes = [] if 'soát' in kiem else re.findall(r'[A-Z]+\d+', kiem.replace('–', ','))
            if re.match(r'^[A-Z]+1–[A-Z]+3$', kiem.replace(' ', '')):  # "SUA1–SUA3"
                p = re.match(r'([A-Z]+)', kiem).group(1); codes = [f'{p}{i}' for i in (1, 2, 3)]
            out.append((k, rule, vai, codes))
    return out


GAPS_PHA2 = [  # AUDIT.md mục 3 (đo 29/11/2026)
    ('G2-01', '*', 'Chưa có store role_dossier có ID liên kết', 'thẻ là văn bản Tri thức, không có ID liên kết', 'Không truy xuất dossier theo task (mục 17)'),
    ('G2-02', '*', 'Competency record L1–L7', 'không có record nào', 'Giao việc theo chức danh, chưa theo năng lực đã kiểm (mục 6.1)'),
    ('G2-03', 'R01-R28', 'Curriculum theo thang L1–L7 canonical', 'seed ELITE dùng thang L1–L6 riêng', 'Không dùng seed làm level'),
    ('G2-04', '*', 'Knowledge graph node/edge', 'studio.db chỉ có bảng sổ phiên', 'Bài học chưa lan theo cạnh skill/method'),
    ('G2-05', 'R03,R11,R25,R26,R27,R29', 'Bài học riêng nghề có nguồn', 'chỉ có K05, K06, K36 chung', 'AI làm theo kiến thức chung, chưa có căn cứ đã học'),
    ('G2-06', 'R29', 'Learning unit FD01–FD16, tài nguyên', 'chưa có curriculum, tài nguyên', 'Chưa có bài kiểm năng lực R29'),
    ('G2-07', 'R17', 'Dòng tài nguyên trong tai-nguyen-28-vai.md', 'không có', 'Thiếu nguồn tài nguyên khi cần R17'),
    ('G2-08', '*', 'Gap record + dashboard coverage', 'không có', 'Dũng xem coverage từ store'),
]
# Đ1–Đ3 xử lý xong G2-01, G2-08; G2-04 mới làm một phần (còn mở, ghi quan sát mới)
GAP_UPDATES = [
    ('G2-01', 'closed', 'role_dossier 29 vai rev 1, trỏ thẻ bằng ref + sha'),
    ('G2-08', 'closed', 'gap record trong store + studio/knowledge/pha2/COVERAGE.md'),
    ('G2-04', 'open', 'đã có node role/lesson/check, cạnh USED_BY/VALIDATED_BY; chưa có skill/method/source/failure'),
]


def seed(c):
    """Idempotent: chỉ thêm bản ghi chưa có; dossier thêm rev mới khi sha thẻ đổi."""
    cards = parse_cards((ROOT / CARDS).read_text(encoding='utf-8'))
    lessons = parse_lessons((ROOT / HOSO).read_text(encoding='utf-8'))
    roles = sorted(cards)
    prov = 'TC-20261129-03'
    by_role = {r: [] for r in roles}
    for k, _, vai, codes in lessons:
        for r in expand_roles(vai, roles):
            by_role[r].append(k)
    stats = {'dossier_new': 0, 'gap_new': 0}

    def op():
        for r in roles:
            name, body = cards[r]; h = sha(body)
            node(c, r, 'role', name, CARDS, h, prov=prov)
            last = c.execute('SELECT rev,card_sha FROM role_dossier WHERE role_id=? ORDER BY rev DESC LIMIT 1', (r,)).fetchone()
            if not last or last[1] != h:
                f = {k: [] for k in DOSSIER_FIELDS}
                f.update(accountability=f'xem thẻ {CARDS}#{r}', academy_dimensions=[f'AC{i:02d}' for i in range(1, 25)],
                         knowledge_root_ids=by_role[r], reviewer_route='RESOLVE_FROM_REGISTRY')
                c.execute('INSERT INTO role_dossier VALUES(?,?,?,?,?,?,?,?,?)', (r, (last[0] + 1) if last else 1, nb.now(), name,
                          f'{CARDS}#{r}', h, json.dumps(f, ensure_ascii=False), 'UNASSESSED', prov))
                stats['dossier_new'] += 1
        for k, rule, vai, codes in lessons:
            node(c, k, 'lesson', rule, HOSO, sha(rule), prov=prov)
            for r in expand_roles(vai, roles):
                edge(c, k, 'USED_BY', r, prov)
            for code in codes:
                node(c, code, 'check', code, 'studio/scripts/kiem_vai_tro.py', prov=prov)
                edge(c, k, 'VALIDATED_BY', code, prov)
        for gid, rs, req, obs, imp in GAPS_PHA2:
            if not c.execute('SELECT 1 FROM gap WHERE gap_id=?', (gid,)).fetchone():
                c.execute('INSERT INTO gap(ts,gap_id,role_ids,trigger,required,observed,impact,status,evidence,source) VALUES(?,?,?,?,?,?,?,?,?,?)',
                          (nb.now(), gid, rs, 'audit pha 2', req, obs, imp, 'open', 'studio/knowledge/pha2/AUDIT.md', prov))
                stats['gap_new'] += 1
        for gid, status, obs in GAP_UPDATES:
            cur = c.execute('SELECT id,role_ids,trigger,required,impact,observed,status FROM gap g WHERE gap_id=? AND id NOT IN '
                            '(SELECT supersedes FROM gap WHERE supersedes IS NOT NULL) ORDER BY id DESC LIMIT 1', (gid,)).fetchone()
            if cur and (cur[5], cur[6]) != (obs, status):
                c.execute('INSERT INTO gap(ts,gap_id,role_ids,trigger,required,observed,impact,status,evidence,supersedes,source) '
                          'VALUES(?,?,?,?,?,?,?,?,?,?,?)', (nb.now(), gid, cur[1], cur[2], cur[3], obs, cur[4], status,
                                                         'studio/knowledge/pha2/COVERAGE.md', cur[0], prov))
    nb.txn(c, op)
    return stats


def latest_competency(c, role_id):
    return c.execute('SELECT skill_id,level,evaluator FROM competency c1 WHERE role_id=? AND id NOT IN '
                     '(SELECT supersedes FROM competency WHERE supersedes IS NOT NULL) ORDER BY skill_id', (role_id,)).fetchall()


def role_packet(c, role_id):
    """Gói ngữ cảnh tối thiểu cho một vai (mục 17): dossier mới nhất, bài học + mã kiểm, competency, gap mở."""
    d = c.execute('SELECT rev,role_name,card_ref,card_sha,status FROM role_dossier WHERE role_id=? ORDER BY rev DESC LIMIT 1', (role_id,)).fetchone()
    if not d:
        raise KnowledgeError(f'không có dossier {role_id}')
    lessons = c.execute("SELECT n.id,n.label FROM kg_edge e JOIN kg_node n ON n.id=e.src WHERE e.type='USED_BY' AND e.dst=? ORDER BY n.id",
                        (role_id,)).fetchall()
    checks = {k: [x for (x,) in c.execute("SELECT dst FROM kg_edge WHERE type='VALIDATED_BY' AND src=?", (k,))] for k, _ in lessons}
    gaps = [g for g in open_gaps(c) if g[1] == '*' or role_id in expand_roles(g[1], [role_id])]
    return {'role': role_id, 'name': d[1], 'rev': d[0], 'card': d[2], 'card_sha': d[3][:12], 'status': d[4],
            'lessons': [{'id': k, 'rule': t, 'checks': checks[k]} for k, t in lessons],
            'competency': latest_competency(c, role_id) or 'UNASSESSED', 'open_gaps': [g[0] for g in gaps]}


def open_gaps(c):
    return c.execute("SELECT gap_id,role_ids,required,observed,impact FROM gap g WHERE status='open' AND id NOT IN "
                     "(SELECT supersedes FROM gap WHERE supersedes IS NOT NULL) ORDER BY gap_id").fetchall()


def coverage(c, path=COVERAGE_MD):
    roles = [r for (r,) in c.execute("SELECT id FROM kg_node WHERE type='role' ORDER BY id")]
    out = ['# Coverage vai — bản render từ `studio/state/ledger/studio.db` (KHÔNG sửa tay; `knowledge.py coverage`)', '',
           '| Vai | Tên | Dossier rev | Bài học K | Có mã máy kiểm | Competency | Gap mở |', '|---|---|---|---|---|---|---|']
    for r in roles:
        p = role_packet(c, r)
        comp = p['competency'] if isinstance(p['competency'], str) else ', '.join(f'{s}={lv}' for s, lv, _ in p['competency'])
        out.append(f"| {r} | {p['name'][:48]} | {p['rev']} | {len(p['lessons'])} | {sum(1 for l in p['lessons'] if l['checks'])} | "
                   f"{comp} | {', '.join(p['open_gaps'])} |")
    out += ['', '## Gap đang mở', ''] + [f'- **{g}** ({rs}): cần {req}; hiện {obs}. Ảnh hưởng: {imp}' for g, rs, req, obs, imp in open_gaps(c)]
    n = {t: c.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0] for t in ('role_dossier', 'competency', 'gap', 'kg_node', 'kg_edge')}
    out += ['', '## Số bản ghi', '', ', '.join(f'{k}: {v}' for k, v in n.items()), '']
    text = '\n'.join(out)
    Path(path).parent.mkdir(parents=True, exist_ok=True); Path(path).write_text(text, encoding='utf-8')
    return text


def main(argv):
    c = connect()
    try:
        cmd = argv[0] if argv else ''
        if cmd == 'seed':
            print(json.dumps(seed(c), ensure_ascii=False)); coverage(c); print('COVERAGE', COVERAGE_MD)
        elif cmd == 'coverage':
            coverage(c); print('COVERAGE', COVERAGE_MD)
        elif cmd == 'role' and len(argv) > 1:
            print(json.dumps(role_packet(c, argv[1]), ensure_ascii=False, indent=1))
        else:
            print(__doc__); return 2
    finally:
        c.close()
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
