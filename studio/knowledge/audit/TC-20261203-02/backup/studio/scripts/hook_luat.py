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


def nhac(d):
    if re.search(TU, d.get('prompt', ''), re.I):
        print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext':
            'LỆNH BẮT BUỘC /luat-bat-buoc: trước khi làm hoặc gửi khung/kịch bản/preview, đọc '
            '.claude/skills/luat-bat-buoc/SKILL.md và làm đủ 7 bước: nạp luật (skill hoang-dung-bds-video-doc mục 2–6 + Preference `notebook.py prefs`), '
            'nếu sửa thì liệt kê và hỏi Dũng + sao lưu, đo footage và ghi cảm xúc từng cảnh, viết vai_tro.json cho MỌI vai, '
            'chạy studio/scripts/kiem_vai_tro.py, chỉ gửi khi PASS, rồi soát mắt. '
            'Hồ sơ kiến thức (mã K, vai, mã kiểm): shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md.'}}, ensure_ascii=False))


DAU_AGENT = ('[LUẬT DỰ ÁN — chèn tự động bởi hook_luat.py, Dũng chốt 28/11/2026]\n'
             'Trước khi làm, đọc: (1) shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md — phần của vai bạn giữ; '
             '(2) shared-skills/hoang-dung-bds-video-doc/SKILL.md các mục mà hồ sơ trỏ tới; (3) Preference của Dũng: chạy `python studio/runtime/notebook.py prefs` (store studio.db, không sửa). '
             'Mọi quyết định sáng tạo phải ghi mã bài học K tương ứng; không truy được thì ghi "chưa có căn cứ đã học", không tự đoán. '
             'Không gửi file cho Dũng; bàn giao lại cho phiên chính kèm đường dẫn và số đo thật.\n\n')


def agent(d):  # PreToolUse Agent/Task: sub-agent không tự thấy luật → chèn vào đầu prompt
    ti = d.get('tool_input', {})
    p = ti.get('prompt', '')
    if ti.get('subagent_type') == 'fork' or p.startswith(DAU_AGENT[:20]) or not re.search(TU, p + ti.get('description', ''), re.I): return
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'allow',
        'updatedInput': {**ti, 'prompt': DAU_AGENT + p}}}, ensure_ascii=False))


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
