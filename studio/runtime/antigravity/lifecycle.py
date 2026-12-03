# -*- coding: utf-8 -*-
"""Lifecycle hooks for Antigravity: PreInvocation & Stop (.agents/hooks.json).

- PreInvocation: reminds /luat-bat-buoc + check-video on video tasks, and checks
  Context Recovery Gate / model switch in studio.db (mode=ro).
- Stop: performs Continuous Checkpoint + render SESSION_NOTEBOOK.md whenever
  new events were added since the latest checkpoint, compensating for the lack
  of native PreCompact hooks on Antigravity.
"""
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from studio.runtime.antigravity.common import (
    connect_ro,
    ensure_runtime_path,
    get_db,
    log_error,
    read_stdin_json,
    write_json,
)

ensure_runtime_path()
import host_guard as claude_guard  # noqa: E402
import notebook as nb  # noqa: E402

MUTATION_OK = claude_guard.MUTATION_OK
VIDEO_KW = re.compile(
    r"màu|mau sac|chữ|font|typo|phụ đề|caption|khung|dựng|dung video|cắt|nhạc|sfx|"
    r"âm thanh|chuyển động|motion|hiệu ứng|preview|kịch bản|che mờ|chuyển cảnh|video|"
    r"footage|timeline|render|color|restoration",
    re.I,
)


def handle_pre_invocation(payload, db=None):
    conv_id = str(payload.get("conversationId") or "*")
    prompt = str(payload.get("lastUserInput") or "")
    model_name = str(payload.get("modelName") or "")
    notes = []

    conn = connect_ro(db)
    if conn is not None:
        try:
            rec = conn.execute(
                "SELECT state, reason FROM recovery WHERE session=?",
                (conv_id,),
            ).fetchone()
            if rec and rec[0] not in MUTATION_OK:
                notes.append(
                    f"SỔ PHIÊN ANTIGRAVITY: trạng thái `{rec[0]}` ({rec[1]}). "
                    f"Trước mọi ghi sản phẩm: chạy `python -X utf8 studio/runtime/notebook.py recover --session {conv_id}`, "
                    f"làm 13 bước, rồi `verify-recovery --ack <hash12> --session {conv_id}`."
                )
            sess = conn.execute(
                "SELECT model FROM sessions WHERE id=?",
                (conv_id,),
            ).fetchone()
            if sess and sess[0] and model_name and model_name != "auto" and sess[0] != model_name:
                notes.append(
                    f"CẢNH BÁO ĐỔI MODEL: phiên `{conv_id}` đổi từ `{sess[0]}` sang `{model_name}`. "
                    "Kiểm tra lại trạng thái sổ phiên và baseline trước khi ghi."
                )
        finally:
            conn.close()

    if prompt and VIDEO_KW.search(prompt):
        notes.append(
            "LỆNH BẮT BUỘC /luat-bat-buoc (Antigravity): đọc `.claude/skills/luat-bat-buoc/SKILL.md`, "
            "`shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md`, `notebook.py prefs`; "
            "viết `vai_tro.json` cho mọi vai, chạy `studio/scripts/kiem_vai_tro.py`, và kiểm cuối bằng "
            "`python -X utf8 -m studio.runtime.antigravity.cli check-video <work_dir>` trước khi trình Dũng."
        )

    if not notes:
        return {}
    return {
        "injectSteps": [{"systemMessage": {"systemMessage": "\n\n".join(notes)}}],
        "terminationBehavior": "",
    }


def handle_stop(payload, db=None, md=None):
    if payload.get("continuationActive"):
        return {"decision": "allow"}

    conn_ro = connect_ro(db)
    if conn_ro is None:
        return {"decision": "allow"}
    try:
        row = conn_ro.execute(
            "SELECT last_event FROM checkpoints ORDER BY id DESC LIMIT 1"
        ).fetchone()
        max_ev = conn_ro.execute("SELECT COALESCE(MAX(id), 0) FROM events").fetchone()[0]
    finally:
        conn_ro.close()

    need_ckpt = (row is None and max_ev > 0) or (row is not None and max_ev > row[0])
    if need_ckpt:
        conv_id = str(payload.get("conversationId") or "*")
        c = nb.connect(get_db(db))
        try:
            nb.checkpoint(c, session=conv_id, trigger="agy:stop")
            nb.render(c, path=md)
        finally:
            c.close()
    return {"decision": "allow"}


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    mode = args[0] if args else ""
    try:
        payload = read_stdin_json()
        if mode == "pre-invocation":
            out = handle_pre_invocation(payload)
        elif mode == "stop":
            out = handle_stop(payload)
        else:
            out = {}
    except Exception as exc:
        log_error(f"lifecycle:{mode}", exc)
        out = {"decision": "allow"} if mode == "stop" else {}
    write_json(out)


if __name__ == "__main__":
    main()
