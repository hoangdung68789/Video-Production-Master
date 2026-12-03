# -*- coding: utf-8 -*-
"""Hook PreToolUse for Antigravity (write_file | edit_file | run_command).

Enforces:
1. Two-tier protected paths (Studio protected + Zero-touch Claude/Codex files).
2. Context Recovery Gate from studio.db (mode=ro).
3. Multi-AI Lease Guard from studio.db (mode=ro) so Antigravity cannot mutate
   a project/task currently leased by Claude or Codex.

Fail-closed: any parse or internal error returns {"decision": "deny", ...}.
"""
import re
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from studio.runtime.antigravity.common import (
    connect_ro,
    ensure_runtime_path,
    get_root,
    get_studio,
    log_error,
    norm_path,
    read_stdin_json,
    resolve_path,
    write_json,
)

ensure_runtime_path()
import host_guard as claude_guard  # noqa: E402

BASH_WRITE = claude_guard.BASH_WRITE
NOTEBOOK_CMD = claude_guard.NOTEBOOK_CMD
MUTATION_OK = claude_guard.MUTATION_OK

AGY_CLI_CMD = re.compile(
    r'^\s*(?:"[^"]*python[^"]*"|\S*python\S*)\s+(?:-\S+\s+)*-m\s+studio\.runtime\.antigravity\.cli(?:\s+[^;&|<>`$\n]*)?$',
    re.I,
)

WRITE_TOOLS = {"write_file", "edit_file"}
CMD_TOOLS = {"run_command"}


def _protected_entries():
    """Return (dir_prefixes, exact_files, shell_tokens) for both protection tiers."""
    root = get_root()
    studio = get_studio()
    protected_dirs = [
        Path.home() / ".claude" / "projects",
        studio / "state" / "ledger",
        studio / "state" / "backup",
        studio / "core" / "source",
        root / ".claude",
        studio / "os",
        studio / "state" / "migration" / "MIG-20261129-02",
        studio / "state" / "migration" / "TC-20261129-03",
    ]
    protected_files = [
        root / "CLAUDE.md",
        root / "AGENTS.md",
        root / "MEMORY.md",
    ]
    dir_norms = [norm_path(p) for p in protected_dirs]
    file_norms = [norm_path(p) for p in protected_files]
    shell_tokens = {
        ".claude/projects",
        ".claude/",
        "state/ledger",
        "state/backup",
        "core/source",
        "studio/os",
        "mig-20261129-02",
        "tc-20261129-03",
        "claude.md",
        "agents.md",
        "memory.md",
        "studio.db",
    } | {d.lower() for d in dir_norms} | {f.lower() for f in file_norms}
    return dir_norms, file_norms, shell_tokens


def _extract_command_target_paths(cmd, root):
    """Extract plausible workspace/relative paths mentioned in a shell command for lease checks."""
    found = set()
    for m in re.findall(r'studio[/\\]projects[/\\]([^/\\\s"\']+)', cmd, re.I):
        found.add(m.lower())
    return found


def _check_protected(tool, args):
    dir_norms, file_norms, shell_tokens = _protected_entries()
    if tool in WRITE_TOOLS:
        raw_path = args.get("Path") or args.get("path") or ""
        if not raw_path:
            return False, f"agy_host_guard: {tool} thiếu tham số Path — chặn để an toàn"
        target = resolve_path(raw_path)
        for fnorm in file_norms:
            if target == fnorm:
                return False, f"agy_host_guard: không được ghi vào file bảo vệ Claude/Codex ({fnorm})"
        for dnorm in dir_norms:
            if target == dnorm or target.startswith(dnorm + "/"):
                return False, f"agy_host_guard: {tool} chạm vùng bảo vệ ({dnorm})"
        return True, ""

    if tool in CMD_TOOLS:
        cmd = str(args.get("CommandLine") or args.get("command") or "")
        low = cmd.replace("\\", "/").lower()
        if BASH_WRITE.search(cmd):
            for tok in shell_tokens:
                if tok in low:
                    return False, f"agy_host_guard: lệnh shell có thao tác ghi chạm vùng bảo vệ ({tok})"
        return True, ""

    return True, ""


def _is_antigravity_owner(owner, conv_id):
    low = (owner or "").strip().lower()
    if not low:
        return False
    if conv_id and low == conv_id.lower():
        return True
    return low == "antigravity" or low.startswith("antigravity:") or low.startswith("agy")


def _check_db_gates(conv_id, tool, args):
    """Check Context Recovery Gate and Multi-AI Lease Gate in studio.db (mode=ro)."""
    root = norm_path(get_root())
    target_norm = ""
    cmd = ""
    if tool in WRITE_TOOLS:
        raw_path = args.get("Path") or args.get("path") or ""
        target_norm = resolve_path(raw_path)
        if not (target_norm == root or target_norm.startswith(root + "/")):
            return True, ""  # outside workspace (e.g. brain artifacts/scratch)
    elif tool in CMD_TOOLS:
        cmd = str(args.get("CommandLine") or args.get("command") or "")
        if NOTEBOOK_CMD.match(cmd) or AGY_CLI_CMD.match(cmd) or not BASH_WRITE.search(cmd):
            return True, ""  # read-only or recovery/cli commands always allowed
    else:
        return True, ""

    conn = connect_ro()
    if conn is None:
        return True, ""
    try:
        rec = conn.execute("SELECT state, reason FROM recovery WHERE session=?", (conv_id,)).fetchone()
        if rec and rec[0] not in MUTATION_OK:
            return False, (
                f"agy_host_guard: Context Recovery Gate — trạng thái {rec[0]} ({rec[1]}). "
                f"Chạy `python -X utf8 studio/runtime/notebook.py recover --session {conv_id}` "
                f"→ làm 13 bước → `verify-recovery --ack <hash12> --session {conv_id}`."
            )
        now_ts = int(time.time())
        leases = conn.execute(
            "SELECT task, owner, token, expires FROM leases WHERE expires > ?",
            (now_ts,),
        ).fetchall()
    finally:
        conn.close()

    if not leases:
        return True, ""

    # Determine target scope tokens for matching leased tasks
    proj_hits = set()
    if target_norm:
        m = re.search(r"/studio/projects/([^/]+)", target_norm, re.I)
        if m:
            proj_hits.add(m.group(1).lower())
    if cmd:
        proj_hits |= _extract_command_target_paths(cmd, root)

    for task, owner, token, _ in leases:
        if _is_antigravity_owner(owner, conv_id):
            continue
        t_low = str(task or "").strip().lower()
        if not t_low:
            continue
        # Match workspace-wide lease, project-directory lease, or substring in target path/cmd
        if (
            t_low in {"*", "workspace", "studio", "all"}
            or t_low in proj_hits
            or (target_norm and t_low in target_norm)
            or (cmd and t_low in cmd.lower())
        ):
            return False, (
                f"agy_host_guard: Multi-AI Lease Conflict — task `{task}` đang thuộc `{owner}` "
                f"(token={token}). Thực hiện handoff qua `notebook.py handoff` trước khi ghi."
            )
    return True, ""


def evaluate(payload):
    """Evaluate a PreToolUse event dict and return {"decision": "allow"|"deny", ...}."""
    if not isinstance(payload, dict):
        return {"decision": "deny", "reason": "agy_host_guard: payload không hợp lệ (fail-closed)"}
    tool_call = payload.get("toolCall")
    if not isinstance(tool_call, dict):
        return {"decision": "deny", "reason": "agy_host_guard: thiếu toolCall (fail-closed)"}
    tool = str(tool_call.get("name") or "")
    args = tool_call.get("args") or {}
    if not isinstance(args, dict):
        return {"decision": "deny", "reason": "agy_host_guard: toolCall.args không hợp lệ (fail-closed)"}

    ok, reason = _check_protected(tool, args)
    if not ok:
        return {"decision": "deny", "reason": reason}

    conv_id = str(payload.get("conversationId") or "*")
    ok, reason = _check_db_gates(conv_id, tool, args)
    if not ok:
        return {"decision": "deny", "reason": reason}

    return {"decision": "allow"}


def main():
    try:
        payload = read_stdin_json()
        verdict = evaluate(payload)
    except Exception as exc:
        log_error("host_guard", exc)
        verdict = {
            "decision": "deny",
            "reason": f"agy_host_guard fail-closed ({type(exc).__name__}): không đọc được sự kiện hook",
        }
    write_json(verdict)


if __name__ == "__main__":
    main()
