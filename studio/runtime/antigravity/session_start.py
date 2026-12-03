# -*- coding: utf-8 -*-
"""Hook SessionStart for Antigravity (.agents/hooks.json).

Reads live open records directly from studio/state/ledger/studio.db (mode=ro)
so uncheckpointed events (such as #140) are never missed at session startup.
Does not mutate studio.db and does not touch Claude/Codex files.
"""
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from studio.runtime.antigravity.common import (
    connect_ro,
    log_error,
    read_stdin_json,
    write_json,
)

MAX_CHARS = 14000
LINE_CAP = 260


def _compact(text, limit=LINE_CAP):
    s = " ".join(str(text).split())
    return s[:limit] + ("…" if len(s) > limit else "")


def _open_events(conn, field):
    return conn.execute(
        "SELECT id, text FROM events WHERE field=? AND closed_by IS NULL AND source<>'close' ORDER BY id",
        (field,),
    ).fetchall()


def build_startup_message(payload, db=None):
    """Build the concise SessionStart systemMessage directly from live studio.db."""
    conv_id = str(payload.get("conversationId") or "*")
    head = (
        "STUDIO OS — Video Production Master (Antigravity SessionStart).\n"
        "Bắt buộc trước khi thực hiện yêu cầu đầu tiên (theo AGENTS.md & GEMINI.md):\n"
        "1. `read_file` `studio/os/01_CORE.md` (hiến pháp lõi) và tra `studio/os/00_INDEX.md` khi cần module.\n"
        "2. Việc video: đọc `.claude/skills/video-studio/SKILL.md` (router), "
        "`shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` + `SKILL.md`, `.claude/skills/luat-bat-buoc/SKILL.md`.\n"
        "3. Trước khi gửi/trình khung mẫu hoặc preview cho Dũng, bắt buộc chạy "
        "`python -X utf8 -m studio.runtime.antigravity.cli check-video <work_dir>`.\n"
        "4. Preference dưới đây là quyết định có phạm vi của Dũng (OWNER), KHÔNG phải approval.\n"
        "Trả lời tiếng Việt có dấu, ngắn gọn; không tự duyệt G05/G06/G08/G15."
    )

    conn = connect_ro(db)
    if conn is None:
        return head + "\n\n(Chưa có studio.db — chạy chế độ đọc trước khi thao tác.)"

    try:
        prefs = _open_events(conn, "preferences")
        not_done = _open_events(conn, "not_done")
        next_act = _open_events(conn, "next_action")
        now_ts = int(time.time())
        leases = conn.execute(
            "SELECT task, owner, token, expires FROM leases WHERE expires > ? ORDER BY task",
            (now_ts,),
        ).fetchall()
        rec = conn.execute(
            "SELECT state, reason FROM recovery WHERE session=?",
            (conv_id,),
        ).fetchone()
        ckpt = conn.execute(
            "SELECT id, substr(hash, 1, 12), last_event FROM checkpoints ORDER BY id DESC LIMIT 1"
        ).fetchone()
    finally:
        conn.close()

    # Build tail sections first so active not_done / leases / recovery are never truncated out
    tail_parts = []
    if rec:
        tail_parts.append(f"## Trạng thái khôi phục phiên (`{conv_id}`)\n- `{rec[0]}`: {rec[1]}")
    if ckpt:
        tail_parts.append(f"## Checkpoint gần nhất\n- Checkpoint #{ckpt[0]} (hash `{ckpt[1]}`, tới sự kiện #{ckpt[2]})")
    if leases:
        lease_lines = [f"- `{t}`: owner=`{o}` (token={tk})" for t, o, tk, _ in leases]
        tail_parts.append("## Lease đang hoạt động (chống xung đột đa AI)\n" + "\n".join(lease_lines))
    if not_done:
        nd_lines = [f"- #{eid} {_compact(txt, 420)}" for eid, txt in not_done]
        tail_parts.append("## Việc dở mở trực tiếp từ studio.db\n" + "\n".join(nd_lines))
    if next_act:
        na_lines = [f"- #{eid} {_compact(txt, 300)}" for eid, txt in next_act[-3:]]
        tail_parts.append("## Hành động tiếp theo đã ghi\n" + "\n".join(na_lines))
    tail_block = "\n\n".join(tail_parts)

    # Fit preferences into remaining budget cleanly
    budget_for_prefs = max(2500, MAX_CHARS - len(head) - len(tail_block) - 300)
    pref_lines = []
    used = 0
    for eid, txt in prefs:
        first, _, rest = txt.partition("\n")
        summary = _compact(rest or first, LINE_CAP)
        line = f"- #{eid} {summary}"
        if used + len(line) + 1 > budget_for_prefs:
            rem = len(prefs) - len(pref_lines)
            pref_lines.append(f"- …(còn {rem} Preference: chạy `python -X utf8 studio/runtime/notebook.py prefs`)")
            break
        pref_lines.append(line)
        used += len(line) + 1

    pref_block = "## Preference của Dũng (live studio.db)\n" + ("\n".join(pref_lines) if pref_lines else "- (trống)")
    body = f"{head}\n\n{pref_block}"
    if tail_block:
        body += f"\n\n{tail_block}"
    if len(body) > MAX_CHARS:
        body = body[: MAX_CHARS - 60] + "\n…(cắt bớt; đọc đủ qua `notebook.py prefs` / `render`)"
    return body


def main():
    try:
        payload = read_stdin_json()
    except Exception as exc:
        log_error("session_start:stdin", exc)
        payload = {}
    try:
        body = build_startup_message(payload)
    except Exception as exc:
        log_error("session_start:build", exc)
        body = (
            "STUDIO OS — Antigravity SessionStart (fallback khi đọc studio.db lỗi: "
            f"{type(exc).__name__}). Đọc `studio/os/01_CORE.md` và chạy `notebook.py prefs`."
        )
    write_json({"injectSteps": [{"systemMessage": {"systemMessage": body}}]})


if __name__ == "__main__":
    main()
