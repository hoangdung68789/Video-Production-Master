# -*- coding: utf-8 -*-
"""Hook SessionStart cho Antigravity (.agents/hooks.json).

Chỉ đọc, không ghi sổ phiên: gói lệnh khởi động Studio OS + Preference của Dũng
(`notebook.py prefs`) + việc dở, trả JSON `injectSteps` theo hợp đồng hook của Antigravity.
Hook Claude Code (.claude/settings.json) không chạy trên Antigravity, file này thay phần nạp đầu phiên.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX = 18000  # giữ gói gọn để không chiếm ngân sách context


def run(*args):
    try:
        r = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=ROOT, capture_output=True,
                           text=True, encoding="utf-8", timeout=20)
        return (r.stdout or "").strip()
    except Exception as e:  # hook không được làm hỏng phiên
        return f"(không đọc được: {e})"


def section(md, title):
    m = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""


def main():
    try:
        sys.stdin.read()
    except Exception:
        pass
    prefs = run("studio/runtime/notebook.py", "prefs")
    nb = ROOT / "studio/state/SESSION_NOTEBOOK.md"
    md = nb.read_text(encoding="utf-8") if nb.exists() else ""
    viec_do = section(md, "7. Chưa hoàn thành")
    tiep = section(md, "22. Hành động cụ thể tiếp theo")
    head = (
        "STUDIO OS — Video Production Master (nạp tự động bởi .agents/hooks.json, SessionStart).\n"
        "Bắt buộc trước khi trả lời yêu cầu đầu tiên của phiên (theo GEMINI.md):\n"
        "1. read_file studio/os/01_CORE.md (hiến pháp lõi) và tra studio/os/00_INDEX.md khi cần module.\n"
        "2. Việc video: đọc .claude/skills/video-studio/SKILL.md (router), "
        "shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md + SKILL.md, .claude/skills/luat-bat-buoc/SKILL.md.\n"
        "3. Preference dưới đây là quyết định có phạm vi của Dũng (OWNER), không phải approval.\n"
        "Trả lời tiếng Việt có dấu, ngắn gọn; không tự duyệt G05/G06/G08/G15.\n"
    )
    body = f"{head}\n## Preference của Dũng (notebook.py prefs)\n{prefs}\n"
    if viec_do:
        body += f"\n## Việc dở (sổ phiên, kiểm lại state thật trước khi dùng)\n{viec_do}\n"
    if tiep:
        body += f"\n## Hành động tiếp theo đã ghi\n{tiep}\n"
    if len(body) > MAX:
        body = body[:MAX] + "\n…(cắt bớt; đọc đủ bằng `python studio/runtime/notebook.py prefs`)"
    print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": body}}]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
