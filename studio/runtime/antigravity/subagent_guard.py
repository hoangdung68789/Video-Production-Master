# -*- coding: utf-8 -*-
"""Hook PreToolUse for Antigravity (invoke_subagent).

Injects shared video rules (HO_SO_KIEN_THUC.md K01-K36, SKILL.md, notebook prefs,
and Zero-touch Claude/Codex guard) into the subagent Prompt via `overwrite` when
the task touches video/creative/editing work.
"""
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from studio.runtime.antigravity.common import log_error, read_stdin_json, write_json

VIDEO_KW = re.compile(
    r"màu|mau sac|chữ|font|typo|phụ đề|caption|khung|dựng|dung video|cắt|nhạc|sfx|"
    r"âm thanh|chuyển động|motion|hiệu ứng|preview|kịch bản|che mờ|chuyển cảnh|video|"
    r"footage|timeline|render|color|restoration|audio|voice|sub-agent|reviewer",
    re.I,
)

HEADER_MARKER = "[LUẬT DỰ ÁN — Antigravity]"
HEADER = (
    f"{HEADER_MARKER}\n"
    "Trước khi làm việc video, bắt buộc đọc:\n"
    "1. `studio/os/01_CORE.md` (hiến pháp lõi) và module đúng nhiệm vụ trong `studio/os/00_INDEX.md`.\n"
    "2. `shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` (phần của vai bạn giữ) + `SKILL.md`.\n"
    "3. Preference của OWNER: chạy `python -X utf8 studio/runtime/notebook.py prefs` (chỉ đọc, không tự duyệt).\n"
    "4. Tuyệt đối KHÔNG sửa file của Claude/Codex (`CLAUDE.md`, `AGENTS.md`, `MEMORY.md`, `.claude/`, `studio/os/`).\n"
    "5. Mọi quyết định sáng tạo phải truy về mã K hoặc tài liệu canonical; bàn giao kèm đường dẫn và số đo thật.\n\n"
)


def evaluate(payload):
    if not isinstance(payload, dict):
        return {"decision": "allow"}
    tool_call = payload.get("toolCall") or {}
    if tool_call.get("name") != "invoke_subagent":
        return {"decision": "allow"}
    args = tool_call.get("args") or {}
    prompt = str(args.get("Prompt") or "")
    role = str(args.get("Role") or "")
    if not prompt or prompt.startswith(HEADER_MARKER) or not VIDEO_KW.search(prompt + "\n" + role):
        return {"decision": "allow"}
    return {"decision": "allow", "overwrite": {"Prompt": HEADER + prompt}}


def main():
    try:
        payload = read_stdin_json()
        verdict = evaluate(payload)
    except Exception as exc:
        log_error("subagent_guard", exc)
        verdict = {"decision": "allow"}
    write_json(verdict)


if __name__ == "__main__":
    main()
