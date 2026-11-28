"""PreToolUse hook cho Claude Code (A3, viết tay): chặn ghi vào vùng control/originals của Studio.
Đọc JSON hook từ stdin; exit 2 + stderr = chặn. CHƯA bật — chỉ chạy khi Dũng duyệt thêm vào .claude/settings.json.
shortcut: kiểm Bash bằng so khớp chuỗi đường dẫn + toán tử ghi, không phải sandbox; nâng cấp khi có sandbox OS.
"""
import json, os, re, sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[1]
PROTECTED = [Path.home() / '.claude' / 'projects',          # transcript host = nguồn model/approval
             STUDIO / 'state' / 'ledger',                   # SQLite ledger của controller
             STUDIO / 'state' / 'backup',
             STUDIO / 'core' / 'source']
# Ngoại lệ duy nhất (Dũng duyệt 28/11/2026): memory riêng của dự án này, chỉ qua Write/Edit; Bash vẫn chặn.
MEMORY = Path.home() / '.claude' / 'projects' / re.sub(r'[^A-Za-z0-9]', '-', str(STUDIO.parent)) / 'memory'
WRITE_TOOLS = {'Write', 'Edit', 'MultiEdit', 'NotebookEdit'}
# Bash: chỉ cần nhắc tới vùng bảo vệ cùng một thao tác ghi/xoá/đổi tên là chặn (bảo thủ)
BASH_WRITE = re.compile(r'(>|\btee\b|\brm\b|\bmv\b|\bcp\b|\bdd\b|\bsed\s+-i|\btruncate\b|Set-Content|Out-File|'
                        r'Remove-Item|Move-Item|Copy-Item|New-Item|\bmklink\b|sqlite3|write_text|write_bytes|open\()', re.I)


def _norm(s):
    return os.path.normcase(os.path.abspath(os.path.expanduser(s))).replace('\\', '/')


def verdict(event):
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
        hit =next((p for p in prot if target == p or target.startswith(p + '/')), None)
        return (False, f'host_guard: {tool} vào vùng bảo vệ {hit}') if hit else (True, '')
    if tool in ('Bash', 'PowerShell'):
        cmd = inp.get('command', '')
        low = cmd.replace('\\', '/').lower()
        names = {p.lower() for p in prot} | {'.claude/projects', 'state/ledger', 'state/backup', 'core/source'}
        if BASH_WRITE.search(cmd) and any(n in low for n in names):
            return False, 'host_guard: lệnh shell có thao tác ghi chạm vùng bảo vệ'
    return True, ''


if __name__ == '__main__':
    try:  # fail-closed: hook lỗi (exit≠2) thì Claude Code vẫn cho ghi, nên mọi lỗi phải thành chặn
        ok, why = verdict(json.loads(sys.stdin.buffer.read().decode('utf-8')))
    except Exception as e:
        ok, why = False, f'host_guard: không đọc được sự kiện hook ({type(e).__name__}) — chặn để an toàn'
    if not ok:
        sys.stderr.buffer.write((why + '\n').encode('utf-8'))
        sys.exit(2)
