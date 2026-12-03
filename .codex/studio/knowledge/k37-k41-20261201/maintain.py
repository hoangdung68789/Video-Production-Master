"""OWNER-approved K37–K41 knowledge maintenance. No shared runtime/schema mutations."""
import hashlib
import importlib.util
import json
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PREFIX = 'shared-skills/hoang-dung-bds-video-doc/'
SOURCE = PREFIX + 'references/nguon-pinterest-da-the-loai-2026-12-01.md'
HOSO = PREFIX + 'HO_SO_KIEN_THUC.md'
SKILL = PREFIX + 'SKILL.md'
FILES = [HOSO, SKILL, SOURCE]
TASK = 'KNOWLEDGE-K37-K41-20261201'
ROLES = {'K37':['R12','R14','R09'], 'K38':['R07','R08','R10'],
         'K39':['R02','R09','R13','R15'], 'K40':['R02','R15','R10'], 'K41':['R14','R02','R13']}
RULES = {
'K37':'Chữ sau chủ thể: cân nhắc từ khóa ngắn khi cần chiều sâu và có vùng đặt chữ phù hợp; kiểm mask qua chuyển động, độ đọc và dấu tiếng Việt.',
'K38':'Match cut: khi muốn giữ điểm nhìn qua điểm nối, chọn neo hình/vị trí/hướng chuyển động hoặc ý nghĩa phù hợp; xem chuỗi trước–sau, không ép nối vì hình giống.',
'K39':'Explainer: có thể phân chương bằng đổi nền và giữ trục đồ họa; hệ ký hiệu/màu trạng thái nhất quán trong cùng video, vẫn hiểu được khi không dựa riêng vào màu.',
'K40':'Sản phẩm: chọn màu và ánh sáng theo nhận diện, chất liệu và footage; một màu chủ đạo, rim light hoặc macro-to-reveal là phương án, không là chuẩn cao cấp bắt buộc.',
'K41':'Thẻ kết: phân cấp thông tin, độ đọc và thời gian đọc theo mục tiêu; ba tầng là ví dụ, không giới hạn cứng; chỉ thêm CTA hoặc thẻ kết khi brief cần.'
}
CRITERIA = {
'K37':('R12 + R14/R09',
       'Footage có biên tách và nền đủ khoảng trống; chữ tạo chiều sâu mà vẫn đọc được; từ khóa ngắn là lựa chọn ưu tiên, không giới hạn số từ cố định.',
       'Mask rách/halo, tóc hoặc vai che mất ý hay dấu tiếng Việt, nền quá chật; đổi bố cục hoặc dùng chữ phía trước khi không giữ được độ đọc.',
       'Xem toàn đoạn chuyển động và các khung có biên mask khó nhất; kiểm đủ dấu tiếng Việt, vùng an toàn theo đích xuất, khả năng đọc ở kích thước phát thật.'),
'K38':('R07 + R08/R10',
       'Điểm nối cần duy trì chú ý hoặc nối ý giữa cảnh; có neo hình, vị trí, hướng, hành động hoặc ý nghĩa phù hợp.',
       'Nối giống hình nhưng sai nội dung, phá không gian/thời gian hoặc nhịp cần giữ; đổi phương án cắt. Thay đổi trục có chủ đích không tự động là lỗi.',
       'Phát đoạn liên tục trước–sau điểm nối ở tốc độ thật; xem đường đi của mắt, hướng chuyển động, nhịp và nghĩa. Hai khung kề nhau chỉ là kiểm bổ sung.'),
'K39':('R02 + R09/R13/R15',
       'Đồ họa giải thích cần giúp người xem nhận ra chương và theo dõi cấu trúc; đổi nền/giữ trục là các phương án được chọn theo nội dung.',
       'Đổi nền làm mất liên tục cần thiết, thiếu tương phản hoặc gây nhầm nghĩa trạng thái; không dùng một bảng màu mặc định cho mọi video.',
       'So các chương và toàn bộ lần xuất hiện cùng trạng thái; đối chiếu nghĩa của ký hiệu, màu và nhãn; kiểm độ đọc khi không dựa riêng vào màu. MAU2/MAU3 không tự chứng minh tính nhất quán trạng thái.'),
'K40':('R02 + R15/R10',
       'Brief, nhận diện và chất liệu sản phẩm phù hợp tương phản màu/ánh sáng; macro-to-reveal có điểm nối và mục đích rõ.',
       'Làm sai màu thật/chi tiết sản phẩm, dìm mất nhãn hoặc thiếu footage phù hợp; không ép một màu, vignette hay rim light lên mọi quảng cáo.',
       'Đối chiếu với hình sản phẩm/baseline và brief; xem vùng tối, nhãn, chất liệu và chuyển động reveal. Không kết luận ít thoại/không thoại từ nguồn chưa nghe âm thanh.'),
'K41':('R14 + R02/R13',
       'Brief cần nhận diện hoặc hành động cuối video và có đủ thời gian đọc; chọn phân cấp theo lượng thông tin thực.',
       'Thẻ kết phá loop/kết mở, chữ quá dày hoặc CTA không thuộc mục tiêu; có thể bỏ thẻ kết. Ba tầng chỉ là một ví dụ quan sát.',
       'Đọc ở kích thước và tốc độ phát thật; kiểm thứ tự nhìn, nội dung cần có, khoảng cách/spacing, thời gian đọc và vùng an toàn theo đích xuất. CHU4 chỉ kiểm vị trí chữ, không đếm tầng hay đánh giá thẩm mỹ.')
}
BT = chr(96)

def sha(value):
    return hashlib.sha256(value).hexdigest()

def enc(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def read_json(name):
    return json.loads((HERE / 'artifacts' / name).read_text(encoding='utf-8-sig'))

def save(name, value):
    p = HERE / 'artifacts' / name
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        raise ValueError('Refuse overwrite: ' + str(p))
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def connect(write=False):
    p = ROOT / 'studio/state/ledger/studio.db'
    c = sqlite3.connect(p.as_uri() + ('?mode=rw' if write else '?mode=ro'), uri=True, isolation_level=None)
    c.execute('PRAGMA foreign_keys=ON')
    if not write:
        c.execute('PRAGMA query_only=ON')
    return c

def tables(c):
    names = [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")]
    return {t:c.execute('SELECT * FROM "' + t + '" ORDER BY rowid').fetchall()
            for t in names if t not in {'codex_events','codex_leases','sqlite_sequence'}}

def protected():
    raw = subprocess.run(['git','ls-files','-z'], cwd=ROOT, capture_output=True, check=True).stdout
    names = {n.decode('utf-8') for n in raw.split(b'\0') if n}
    for directory in ['.agents','studio/runtime/antigravity']:
        names.update(str(p.relative_to(ROOT)).replace('\\','/') for p in (ROOT/directory).rglob('*')
                     if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc')
    names.update(['GEMINI.md','studio/runtime/agy_session_start.py'])
    return {n:sha((ROOT/n).read_bytes()) if (ROOT/n).is_file() else None for n in sorted(names)
            if n not in FILES and n != 'studio/state/ledger/studio.db' and not n.startswith('.codex/')}

def load_kg():
    spec = importlib.util.spec_from_file_location('knowledge_k37', ROOT/'studio/runtime/knowledge.py')
    kg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kg)
    return kg

def lessons():
    kg = load_kg()
    all_roles = sorted({r for rs in ROLES.values() for r in rs})
    return {k:{'rule':rule,'roles':kg.expand_roles(roles,all_roles),'checks':checks}
            for k,rule,roles,checks in kg.parse_lessons((ROOT/HOSO).read_text(encoding='utf-8')) if k in RULES}

def baseline():
    c = connect()
    try:
        before = tables(c)
        schema = c.execute('SELECT type,name,tbl_name,sql FROM sqlite_master ORDER BY type,name').fetchall()
        backup = HERE/'backups'
        backup.mkdir(exist_ok=True)
        with sqlite3.connect(backup/'studio-before.sqlite') as evidence:
            c.backup(evidence)
    finally:
        c.close()
    hashes = {}
    for n in FILES:
        raw = (ROOT/n).read_bytes()
        (backup/n.replace('/','__')).write_bytes(raw)
        hashes[n] = sha(raw)
    save('baseline.json', {'files':hashes,'protected':protected(),'schema':schema,
                          'table_hashes':{t:sha(enc(rows).encode()) for t,rows in before.items()},
                          'nodes':before['kg_node'],'edges':before['kg_edge']})

def docs():
    assert all(sha((ROOT/n).read_bytes()) == h for n,h in read_json('baseline.json')['files'].items()), 'Source changed'
    text = (ROOT/SOURCE).read_text(encoding='utf-8')
    text = text.replace('**Trạng thái:** '+BT+'PROPOSED'+BT+' (chưa duyệt thành luật chính thức trong '+BT+'HO_SO_KIEN_THUC.md'+BT+').',
                        '**Tiếp nhận:** OWNER_APPROVED (Dũng duyệt 01/12/2026). **Tri thức:** CONDITIONAL / REFERENCE_ONLY. **Thực hành đích:** NOT_TESTED; không phải permit production.')
    text = text.replace('**Cơ chế được xác nhận lại trên đa thể loại:**',
                        '**Các điểm tương đồng thị giác được ghi nhận; chưa xác nhận hiệu quả hay toàn bộ quy tắc K:**')
    text = text.replace('**K19–K20** (icon kể đúng ý lời nói',
                        '**K19–K20** (icon gợi ý đúng chủ đề thị giác; chưa đối chiếu lời nói vì không nghe được audio')
    text = text.replace('cho video sản phẩm không lời thoại (Pin 2)', 'cho video sản phẩm (Pin 2; chưa nghe audio nên chưa biết lượng lời thoại)')
    text = text.replace('từ khóa ngắn (1–3 từ)', 'ưu tiên từ khóa ngắn nếu giữ được nghĩa và độ đọc')
    text = text.replace('dấu tiếng Việt chạm mép 14%', 'dấu tiếng Việt bị cắt hoặc nằm ngoài vùng an toàn của đích xuất')
    text = text.replace('Vị trí chủ thể lệch trục quá lớn gây nhảy hình (jump cut lỗi); phá continuity bắt buộc của bài',
                        'Đổi trục ngoài ý đồ gây mất điểm nhìn; nối giống hình nhưng sai nội dung hoặc phá continuity cần giữ')
    text = text.replace('mỗi màn tối đa 1 cụm ý', 'lượng thông tin và thời gian đọc phù hợp từng màn')
    text = text.replace('logo/brand film ít thoại', 'logo/brand film theo brief (nguồn chưa cho phép kết luận ít thoại)')
    text = text.replace('**Thẻ kết 3 tầng tối giản ('+BT+'end card'+BT+')**',
                        '**Thẻ kết phân cấp rõ (3 tầng là ví dụ quan sát)**')
    text = text.replace('**Cấu trúc thẻ kết ('+BT+'end card'+BT+') 3 tầng tối giản, thoáng tracking** áp dụng chung đa thể loại',
                        '**Thẻ kết phân cấp thông tin; bố cục 3 tầng và tracking thoáng là ví dụ cần thử theo brief, không là giới hạn chung**')
    marker = '## 4. Đề xuất mã K mới'
    assert text.count(marker) == 1
    text = text.split(marker)[0]
    text += '## 4. K37–K41 đã được OWNER duyệt tiếp nhận (01/12/2026)\n\n'
    text += ('Nguồn quyết định trong chat: “cập nhật đi, tôi duyệt các kiến thức đã học”, sau phần rà soát điều kiện áp dụng. '
             'OWNER_APPROVED xác nhận tiếp nhận kiến thức tham khảo. Trạng thái graph là CONDITIONAL; thực hành trên footage đích NOT_TESTED. '
             'Không tự nâng competency, kích hoạt TRANSFERS_TO hoặc coi đây là approval cho một bản dựng.\n\n')
    text += '| Mã | Nguyên lý có điều kiện | Vai | Cách kiểm |\n|---|---|---|---|\n'
    for k, rule in RULES.items():
        text += f'| {k} | {rule} | {", ".join(ROLES[k])} | Soát mắt theo mục 5; chưa có mã máy kiểm riêng |\n'
    text += '\n## 5. Tiêu chí soát mắt\n\n'
    for k, (reviewer,when,avoid,review) in CRITERIA.items():
        text += f'### {k}\n\n- Người thực hiện/đối chiếu: {reviewer}; khi nghiệm thu dùng R26/R27 hoặc lượt soát tách khỏi lượt làm.\n- Cân nhắc khi: {when}\n- Đổi hoặc bỏ phương án khi: {avoid}\n- Soát mẫu thật: {review}\n\n'
    text += ('Chưa render/đo/chạy transfer lab cho K37–K41 trong lần cập nhật này. Khi áp dụng sang job, chọn kỹ thuật theo footage và mục tiêu, '
             'làm mẫu trong phạm vi được giao, lưu version/timecode/kết quả và giới hạn; OWNER duyệt đúng preview trước master. '
             'Không bắt mọi video có đủ năm kỹ thuật. Không nghe được audio của nguồn thì không kết luận về lời thoại, nhạc hay SFX.\n')
    (ROOT/SOURCE).write_text(text, encoding='utf-8')
    hoso = (ROOT/HOSO).read_text(encoding='utf-8')
    assert '### K37–K41' not in hoso
    block = ('### K37–K41 — nguyên lý tham khảo có điều kiện (OWNER duyệt 01/12/2026)\n\n'
             'Nguồn: references/nguon-pinterest-da-the-loai-2026-12-01.md, mục 4–5. '
             'Tiếp nhận OWNER_APPROVED; graph CONDITIONAL / REFERENCE_ONLY; thực hành NOT_TESTED. '
             'Đây là lựa chọn theo footage/brief, không là luật phong cách chung hoặc chứng nhận năng lực.\n\n'
             '| Mã | Nguyên lý | Vai | Luật ở | Mã kiểm | Nguồn |\n|---|---|---|---|---|---|\n')
    for k,rule in RULES.items():
        block += f'| {k} | {rule} | {", ".join(ROLES[k])} | SKILL.md §8; nguồn §5 | soát mắt | Pinterest đa thể loại; OWNER duyệt 01/12/2026 |\n'
    block += ('\nMáy kiểm: chưa có kiểm tự động riêng cho năm kỹ thuật này. CHU4 chỉ kiểm vị trí chữ; MAU2/MAU3 chỉ kiểm bảng màu. '
              'PASS của các mã cũ không chứng nhận mask, match cut, màu trạng thái, ánh sáng sản phẩm hoặc phân cấp thẻ kết. '
              'Phần không kiểm được bằng máy phải đối chiếu mẫu thật theo nguồn §5.\n\n')
    marker = '## Chưa biết (không được coi là luật)'
    assert hoso.count(marker) == 1
    hoso = hoso.replace(marker,block+marker)
    (ROOT/HOSO).write_text(hoso,encoding='utf-8')
    skill = (ROOT/SKILL).read_text(encoding='utf-8')
    block = ('## 8. K37–K41 — kỹ thuật tham khảo có điều kiện\n\n'
             'Dũng duyệt tiếp nhận ngày 01/12/2026: OWNER_APPROVED; kiến thức CONDITIONAL / REFERENCE_ONLY, thực hành NOT_TESTED. '
             'Nhóm này được nghiên cứu đa thể loại; chỉ chuyển nguyên lý khi điều kiện footage/brief phù hợp, không mang mặc định nhịp, màu hoặc vùng chữ BĐS sang thể loại khác.\n\n'
             'Khi một mã dưới đây có liên quan, đọc điều kiện, trường hợp không dùng và tiêu chí soát mắt tại '
             '[nguồn đa thể loại, mục 4–5](references/nguon-pinterest-da-the-loai-2026-12-01.md#5-tiêu-chí-soát-mắt).\n\n')
    for k,rule in RULES.items():
        block += f'- **{k}:** {rule}\n'
    block += ('\nBa tầng, một màu chủ đạo, đổi nền, chữ sau chủ thể hay match cut đều là phương án; không tự biến thành yêu cầu cho mọi job. '
              'Chưa nghe audio của mẫu nên chưa xác nhận lượng lời thoại hoặc thiết kế âm thanh. '
              'Kiểm chuyển động thật, kích thước/thời gian đọc và mục tiêu nội dung; xem hai khung hoặc PASS mã kiểm cũ chưa đủ.\n\n'
              'Vòng học đã có nguồn, hồ sơ K, mục skill, hướng dẫn soát mắt thay cho mã máy kiểm chưa có, và node/edge trong studio.db. '
              'Việc ghi nhận này không thay transfer lab, kiểm chứng backend hoặc phê duyệt preview khi triển khai.\n\n')
    marker = '## Chưa biết (đừng coi là chuẩn)'
    assert skill.count(marker) == 1
    skill = skill.replace(marker,block+marker)
    (ROOT/SKILL).write_text(skill,encoding='utf-8')
    check_docs()
    save('docs.json',{'status':'PASS','files':{n:sha((ROOT/n).read_bytes()) for n in FILES}})

def check_docs():
    data = lessons()
    assert set(data) == set(ROLES)
    texts = {n:(ROOT/n).read_text(encoding='utf-8') for n in FILES}
    for k in RULES:
        assert data[k]['rule'] == RULES[k]
        assert set(data[k]['roles']) == set(ROLES[k])
        assert data[k]['checks'] == []
        assert all(k in t for t in texts.values())
    assert all('OWNER_APPROVED' in t and 'NOT_TESTED' in t for t in texts.values())
    assert '## 5. Tiêu chí soát mắt' in texts[SOURCE]
    print('PASS: 5 approved reference lessons, roles and explicit visual criteria')

def sync_store():
    check_docs()
    assert all(sha((ROOT/n).read_bytes())==h for n,h in read_json('docs.json')['files'].items()), 'Docs changed'
    kg = load_kg()
    owner = {'task':TASK,'quote':'cập nhật đi, tôi duyệt các kiến thức đã học','date':'2026-12-01',
             'approval':'OWNER_APPROVED','application_validation':'NOT_TESTED',
             'contract':str((HERE/'contract.json').relative_to(ROOT)).replace('\\','/'),
             'production_approval':False,'competency_promotion':False}
    c = connect(True)
    try:
        c.execute('BEGIN IMMEDIATE')
        assert not c.execute("SELECT 1 FROM kg_node WHERE id IN ('K37','K38','K39','K40','K41')").fetchone(), 'Reconcile existing IDs'
        kg.node(c,'SRC-PINTEREST-MULTI-20261201','source','Nguồn quan sát đa thể loại; chưa nghe audio, chưa tái lập độc lập',
                SOURCE,sha((ROOT/SOURCE).read_bytes()),status='conditional',prov=enc(owner))
        kg.node(c,'OWNER-K37-K41-20261201','evidence','OWNER duyệt tiếp nhận K37–K41; không phải kết quả lab',
                owner['contract'],sha((HERE/'contract.json').read_bytes()),status='verified',prov=enc(owner))
        for k,rule in RULES.items():
            scope = {'schema':'studio.knowledge.reference/1','usage':'REFERENCE_ONLY','owner_approval':'OWNER_APPROVED',
                     'application_validation':'NOT_TESTED','project':'Video Production Master',
                     'conditions_ref':SOURCE+'#5-tiêu-chí-soát-mắt',
                     'requires':['đọc điều kiện/trường hợp không dùng của đúng mã K',
                                 'xác minh footage/brief đích; làm mẫu trong phạm vi được giao',
                                 'OWNER duyệt đúng preview trước master'],
                     'automatic_style_rule':False,'transfer_lab_completed':False}
            label = '[OWNER_APPROVED; REFERENCE_ONLY; NOT_TESTED] ' + rule
            kg.node(c,k,'lesson',label,SKILL+'#8-k37k41--kỹ-thuật-tham-khảo-có-điều-kiện',
                    kg.sha(label),status='conditional',prov=enc(owner))
            for role in ROLES[k]:
                kg.edge(c,k,'USED_BY',role,enc(owner),scope=enc(scope))
            for target in ['SRC-PINTEREST-MULTI-20261201','OWNER-K37-K41-20261201']:
                kg.edge(c,k,'RELATED_TO',target,enc(owner),scope=enc(scope))
        c.execute('COMMIT')
    except BaseException:
        if c.in_transaction:
            c.execute('ROLLBACK')
        raise
    finally:
        c.close()
    save('store.json',{'status':'PASS','lessons':list(RULES),'added_nodes':7,'added_edges':26,
                       'owner_approval':'OWNER_APPROVED','application_validation':'NOT_TESTED',
                       'node_status':'conditional','competency_promoted':False,'shared_events_written':False})

def check_store():
    b = read_json('baseline.json')
    c = connect()
    try:
        assert enc(c.execute('SELECT type,name,tbl_name,sql FROM sqlite_master ORDER BY type,name').fetchall())==enc(b['schema']), 'Schema changed'
        current = tables(c)
        for t,h in b['table_hashes'].items():
            if t not in {'kg_node','kg_edge'}:
                assert sha(enc(current[t]).encode())==h, 'Shared table changed: '+t
        for table,key in [('kg_node','nodes'),('kg_edge','edges')]:
            indexed = {r[0]:r for r in current[table]}
            assert all(enc(indexed.get(r[0]))==enc(r) for r in b[key]), 'Existing graph row changed'
        assert len(current['kg_node'])-len(b['nodes'])==7
        assert len(current['kg_edge'])-len(b['edges'])==26
        for k,roles in ROLES.items():
            assert c.execute('SELECT status FROM kg_node WHERE id=?',(k,)).fetchone()[0]=='conditional'
            edges = c.execute("SELECT dst,scope FROM kg_edge WHERE src=? AND type='USED_BY'",(k,)).fetchall()
            assert {r[0] for r in edges}==set(roles)
            assert all(json.loads(s)['application_validation']=='NOT_TESTED' for _,s in edges)
            assert not c.execute("SELECT 1 FROM kg_edge WHERE src=? AND type IN ('TRANSFERS_TO','VALIDATED_BY')",(k,)).fetchone()
        kg = load_kg()
        for role in sorted({r for roles in ROLES.values() for r in roles}):
            packet = kg.role_packet(c,role)
            found = {l['id']:l for l in packet['lessons'] if l['id'] in RULES}
            assert set(found)=={k for k,roles in ROLES.items() if role in roles}
            assert all('NOT_TESTED' in l['rule'] and not l['checks'] for l in found.values())
    finally:
        c.close()
    assert protected()==b['protected'], 'Protected file changed'
    print('PASS: role retrieval; 7 nodes/26 edges; schema, old rows, competency, shared state and protected files unchanged')

if __name__=='__main__':
    action = sys.argv[1]
    if action=='baseline':
        baseline()
    elif action=='check-baseline':
        b=read_json('baseline.json')
        assert all(sha((HERE/'backups'/n.replace('/','__')).read_bytes())==h for n,h in b['files'].items())
        print('PASS: baseline backup hashes')
    elif action=='docs':
        docs()
    elif action=='check-docs':
        check_docs()
    elif action=='store':
        sync_store()
    elif action=='check-store':
        check_store()
    else:
        raise ValueError(action)

