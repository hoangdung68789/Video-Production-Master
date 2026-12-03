"""Hook lệnh /luat-bat-buoc (Dũng chốt 28/11/2026).
  python hook_luat.py nhac   — UserPromptSubmit: lời nhắn đụng việc dựng → chèn quy trình bắt buộc.
  python hook_luat.py agent  — PreToolUse Agent/Task: chèn hồ sơ kiến thức vào prompt sub-agent làm việc video.
  python hook_luat.py chan   — PreToolUse SendUserFile: chặn gửi ảnh/video trong studio/projects/*/work
                               khi chưa có kiem_vai_tro.json PASS, mới hơn file và khớp vai_tro.json hiện tại.
"""
import hashlib, json, re, sys
from pathlib import Path

TU = r'màu|mau sac|chữ|font|typo|phụ đề|caption|khung|dựng|dung video|cắt|nhạc|sfx|âm thanh|chuyển động|motion|hiệu ứng|preview|kịch bản|che mờ|chuyển cảnh|video'
DUOI = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.mp4', '.mov', '.webm', '.mkv'}


# Câu hỏi về hệ thống (chỉ dẫn, hook, skill, hợp đồng) không phải việc dựng → không nhắc (TC-20261203-02)
META = r'claude\.md|agents\.md|gemini\.md|memory|settings\.json|hook_luat|\bskill|sub-?agent|hợp đồng|studio os|handoff|notebook|preference'


def nhac(d):
    pr = d.get('prompt', '')
    if re.search(TU, pr, re.I) and not re.search(META, pr, re.I):
        print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext':
            'LỆNH BẮT BUỘC /luat-bat-buoc: trước khi làm hoặc gửi khung/kịch bản/preview, đọc '
            '.claude/skills/luat-bat-buoc/SKILL.md và làm đủ 7 bước: nạp luật (skill hoang-dung-bds-video-doc mục 2–6 + Preference `notebook.py prefs`), '
            'nếu sửa thì liệt kê và hỏi Dũng + sao lưu, đo footage và ghi cảm xúc từng cảnh, viết vai_tro.json cho MỌI vai, '
            'chạy studio/scripts/kiem_vai_tro.py, chỉ gửi khi PASS, rồi soát mắt. '
            'Hồ sơ kiến thức (mã K, vai, mã kiểm): shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md.'}}, ensure_ascii=False))


ROOT = Path(__file__).resolve().parents[2]
HOSO = ROOT / 'shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md'
DONG_K = r'\|\s*(K\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|'  # cùng regex với knowledge.parse_lessons
DAU_AGENT = '[LUẬT DỰ ÁN — chèn tự động bởi hook_luat.py, TC-20261203-02]\n'
CUOI_AGENT = ('\nĐọc thêm khi cần: mục skill ở cột "Luật ở" (mục lục `shared-skills/hoang-dung-bds-video-doc/SKILL.md`); '
              'Preference của Dũng: `python studio/runtime/notebook.py prefs` (không sửa store). '
              'Mỗi quyết định sáng tạo ghi mã K; không truy được thì ghi "chưa có căn cứ đã học", không tự đoán. '
              'Dùng đúng thứ Dũng đưa (template, mẫu, nhạc, font, footage). '
              'Không gửi file cho Dũng; bàn giao lại cho phiên chính kèm đường dẫn và số đo thật.\n\n')


def goi_agent(p):
    """Thẻ luật + dòng K của đúng vai có trong prompt; không có mã R thì trỏ hồ sơ."""
    the = (ROOT / 'studio/THE_LUAT.md').read_text(encoding='utf-8')
    vai = set(re.findall(r'\bR(?:0[1-9]|1\d|2\d)\b', p))
    if vai:
        dong = [m.group(0) for m in re.finditer(DONG_K, HOSO.read_text(encoding='utf-8'))
                if set(re.findall(r'R\d\d', m.group(3))) & vai]
        k = (f'\n## Bài học của vai {", ".join(sorted(vai))} ({len(dong)} dòng, từ {HOSO.name})\n'
             '| Mã | Luật | Vai | Luật ở | Mã kiểm |\n|---|---|---|---|---|\n' + '\n'.join(dong) + '\n')
        kt = sorted({f for r in vai for f in KY_THUAT.get(r, ())})
        if kt:  # TC-20261203-06: cách làm có thông số + đo kiểm cho đúng vai
            k += ('Kỹ thuật làm (thông số, lệnh, cách đo) của vai: '
                  + ', '.join(f'`{KT_DIR}/{f}.md`' for f in kt) + '; quy trình dựng giống mẫu: `.claude/skills/ky-thuat-dung/SKILL.md`.\n')
    else:
        k = f'\nLời giao chưa ghi mã vai R: đọc phần của vai mình trong `shared-skills/hoang-dung-bds-video-doc/{HOSO.name}`.\n'
    return DAU_AGENT + the + k + CUOI_AGENT


KT_DIR = '.claude/skills/ky-thuat-dung/references'
KY_THUAT = {'R01': ('creative-direction', 'layer-sync'), 'R02': ('art-direction', 'color'), 'R03': ('pipeline', 'footage-restoration'), 'R04': ('footage-restoration',), 'R05': ('cinematography', 'footage-restoration'), 'R06': ('scriptwriting',),
            'R07': ('cutting-rhythm', 'transitions', 'speech-editing'), 'R08': ('cutting-rhythm', 'graph-easing'),
            'R09': ('graph-easing', 'animation', 'motion-icons'), 'R10': ('transitions', 'effects-vfx', 'animation'),
            'R11': ('effects-vfx',), 'R12': ('effects-vfx', 'text-captions'), 'R13': ('text-captions', 'typography'),
            'R14': ('text-captions', 'typography', 'animation'), 'R15': ('color', 'footage-restoration'), 'R16': ('music', 'audio'), 'R17': ('music', 'audio'),
            'R18': ('music', 'audio'), 'R19': ('audio',), 'R20': ('speech-editing', 'audio'), 'R21': ('audio',), 'R22': ('audio',),
            'R23': ('layer-sync', 'export-qc'), 'R24': ('export-qc', 'pipeline'), 'R25': ('reference-research',), 'R26': ('export-qc',), 'R29': ('typography',), 'R27': ('export-qc',), 'R28': ('creative-direction', 'layer-sync')}
assert all((ROOT / KT_DIR / f'{f}.md').exists() for v in KY_THUAT.values() for f in v), 'KY_THUAT trỏ file không có'


def agent(d):  # PreToolUse Agent/Task: sub-agent không tự thấy luật → chèn vào đầu prompt
    ti = d.get('tool_input', {})
    p = ti.get('prompt', '')
    if ti.get('subagent_type') == 'fork' or p.startswith(DAU_AGENT[:20]) or not re.search(TU, p + ti.get('description', ''), re.I): return
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'allow',
        'updatedInput': {**ti, 'prompt': goi_agent(p) + p}}}, ensure_ascii=False))


def ly_do(f):
    p = Path(f)
    if p.suffix.lower() not in DUOI: return None
    s = p.resolve().as_posix()
    if '/studio/projects/' not in s or '/work/' not in s: return None
    d = p.resolve().parent
    while d.name != 'work' and d != d.parent:
        bc = d / 'kiem_vai_tro.json'
        if bc.exists():
            r = json.loads(bc.read_text(encoding='utf-8'))
            if r.get('ket_qua') not in ('PASS', 'CHO_DUYET'): return f'{bc}: {r.get("ket_qua")} — {len(r.get("loi", []))} lỗi chưa sửa'
            if r.get('ket_qua') == 'CHO_DUYET' and p.suffix.lower() not in {'.jpg', '.jpeg', '.png', '.webp'}: return f'{bc}: CHO_DUYET chỉ được gửi khung ảnh'
            if bc.stat().st_mtime < p.stat().st_mtime: return f'{bc} cũ hơn {p.name} — chạy lại kiem_vai_tro.py'
            sp = Path(r.get('dac_ta', ''))
            if not sp.exists() or hashlib.sha256(sp.read_bytes()).hexdigest() != r.get('sha256'): return f'vai_tro.json đã đổi sau lần kiểm — chạy lại kiem_vai_tro.py'
            return None
        d = d.parent
    return f'chưa có kiem_vai_tro.json cho {p.name} — làm theo /luat-bat-buoc'


def chan(d):
    loi = [l for f in d.get('tool_input', {}).get('files', []) if (l := ly_do(f))]
    if loi:
        print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
            'permissionDecisionReason': 'Chặn gửi (lệnh /luat-bat-buoc): ' + ' | '.join(loi)}}, ensure_ascii=False))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    {'nhac': nhac, 'chan': chan, 'agent': agent}[sys.argv[1]](json.loads(sys.stdin.buffer.read().decode('utf-8') or '{}'))
