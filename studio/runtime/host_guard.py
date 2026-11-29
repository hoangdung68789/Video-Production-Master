"""PreToolUse hook cho Claude Code (A3, viết tay): chặn ghi vào vùng control/originals của Studio.
Đọc JSON hook từ stdin; exit 2 + stderr = chặn. Đang bật trong .claude/settings.json từ 28/11/2026.
Cổng khôi phục (MIG-20261129-02, 29/11/2026): khi sổ phiên (notebook.py) chưa ở trạng thái cho phép ghi,
chặn mọi ghi vào workspace; lệnh notebook.py và lệnh chỉ đọc vẫn chạy được để khôi phục.
shortcut: kiểm Bash bằng so khớp chuỗi đường dẫn + toán tử ghi, không phải sandbox (`python x.py` tự ghi vẫn lọt);
nâng cấp khi có sandbox OS.
"""
import json, os, re, sqlite3, sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[1]
PROTECTED = [Path.home() / '.claude' / 'projects',          # transcript host = nguồn model/approval
             STUDIO / 'state' / 'ledger',                   # SQLite ledger của controller + sổ phiên
             STUDIO / 'state' / 'backup',
             STUDIO / 'core' / 'source']
# Ngoại lệ duy nhất (Dũng duyệt 28/11/2026): memory riêng của dự án này, chỉ qua Write/Edit; Bash vẫn chặn.
MEMORY = Path.home() / '.claude' / 'projects' / re.sub(r'[^A-Za-z0-9]', '-', str(STUDIO.parent)) / 'memory'
WRITE_TOOLS = {'Write', 'Edit', 'MultiEdit', 'NotebookEdit'}
# `>` chỉ tính là chuyển hướng ghi thật: bỏ 2>, &>, >&, ->, =>, >=, <>
BASH_WRITE = re.compile(
    r'((?:^|[^-=<>&\d])>{1,2}(?![&=])|\btee\b|\brm\b|\bmv\b|\bcp\b|\bdd\b|\bsed\s+-i|\btruncate\b|'
    r'Set-Content|Add-Content|Clear-Content|Out-File|Remove-Item|Move-Item|Copy-Item|Rename-Item|New-Item|'
    r'\bren\b|\bdel\b|\berase\b|\bcopy\b|\bxcopy\b|\brobocopy\b|\bmklink\b|\[IO\.File\]|WriteAll|'
    r'\bgit\s+(?:checkout|restore|reset|clean|rm|mv)\b|\bunlink\b|shutil\.|os\.(?:remove|rename|replace|unlink)|'
    r'sqlite3|write_text|write_bytes|open\([^)]*,\s*(?:mode\s*=\s*)?[\'"][^\'"]*[wax+][^\'"]*[\'"])', re.I)
NOTEBOOK_DB = Path(os.environ.get('VPM_NOTEBOOK_DB') or STUDIO / 'state' / 'ledger' / 'studio.db')
# Chỉ miễn cổng cho đúng một lời gọi notebook.py, không nối lệnh/chuyển hướng (chống lách bằng chữ "notebook.py" trong comment)
NOTEBOOK_CMD = re.compile(r'^\s*(?:"[^"]*python[^"]*"|\S*python\S*)\s+(?:-\S+\s+)*"?[^"\s]*notebook\.py"?(?:\s+[^;&|<>`$\n]*)?$', re.I)
MUTATION_OK = {'CHECKPOINT_PENDING', 'CHECKPOINT_VERIFIED', 'RECOVERY_VERIFIED'}


def _norm(s):
    return os.path.normcase(os.path.abspath(os.path.expanduser(s))).replace('\\', '/')


ROOT = _norm(str(STUDIO.parent))


def recovery_state(session, db=None):
    """Đọc chỉ-đọc trạng thái sổ phiên. Chưa có DB = sổ phiên chưa kích hoạt → không chặn."""
    db = Path(db or NOTEBOOK_DB)
    if not db.exists():
        return None
    c = sqlite3.connect(db.as_uri() + '?mode=ro', uri=True, timeout=5)
    try:
        r = c.execute('SELECT state,reason FROM recovery WHERE session=?', (session,)).fetchone()
        has_ckpt = c.execute('SELECT 1 FROM checkpoints LIMIT 1').fetchone()
    finally:
        c.close()
    if r:
        return r
    return ('RECOVERY_REQUIRED', 'phiên chưa đăng ký với sổ phiên') if has_ckpt else None


def recovery_gate(event, tool, inp, db=None):
    if tool in WRITE_TOOLS:
        target = _norm(inp.get('file_path') or inp.get('notebook_path') or '')
        if not (target == ROOT or target.startswith(ROOT + '/')):
            return True, ''          # ngoài workspace (scratchpad...) không phải sản phẩm
    elif tool in ('Bash', 'PowerShell'):
        cmd = inp.get('command', '')
        if NOTEBOOK_CMD.match(cmd) or not BASH_WRITE.search(cmd):
            return True, ''          # lệnh khôi phục và lệnh chỉ đọc luôn chạy được
    else:
        return True, ''
    s = event.get('session_id') or '*'
    st = recovery_state(s, db)
    if st is None or st[0] in MUTATION_OK:
        return True, ''
    nb = '"C:/Users/Admin/HDRE AI/venv/Scripts/python.exe" -I -X utf8 studio/runtime/notebook.py'
    return False, (f'host_guard: Context Recovery Gate — trạng thái {st[0]} ({st[1]}). Chặn ghi tới khi khôi phục xong: '
                   f'{nb} recover --session {s} → làm 13 bước → {nb} verify-recovery --ack <hash12> --session {s}')


def verdict(event, db=None):
    tool, inp = event.get('tool_name', ''), event.get('tool_input') or {}
    prot = [_norm(str(p)) for p in PROTECTED]
    if tool in WRITE_TOOLS:
        target = _norm(inp.get('file_path') or inp.get('notebook_path') or '')
        try:
            target = _norm(str(Path(target).resolve()))   # đi theo symlink/junction
        except OSError:
            pass
        mem = _norm(str(MEMORY))
        if target.startswith(mem + '/') and target.endswith('.md'):
            return True, ''
        hit = next((p for p in prot if target == p or target.startswith(p + '/')), None)
        if hit:
            return False, f'host_guard: {tool} vào vùng bảo vệ {hit}'
    elif tool in ('Bash', 'PowerShell'):
        cmd = inp.get('command', '')
        low = cmd.replace('\\', '/').lower()
        names = {p.lower() for p in prot} | {'.claude/projects', 'state/ledger', 'state/backup', 'core/source'}
        if BASH_WRITE.search(cmd) and any(n in low for n in names):
            return False, 'host_guard: lệnh shell có thao tác ghi chạm vùng bảo vệ'
    return recovery_gate(event, tool, inp, db)


if __name__ == '__main__':
    try:  # fail-closed: hook lỗi (exit≠2) thì Claude Code vẫn cho ghi, nên mọi lỗi phải thành chặn
        ok, why = verdict(json.loads(sys.stdin.buffer.read().decode('utf-8')))
    except Exception as e:
        ok, why = False, f'host_guard: không đọc được sự kiện hook ({type(e).__name__}) — chặn để an toàn'
    if not ok:
        sys.stderr.buffer.write((why + '\n').encode('utf-8'))
        sys.exit(2)
