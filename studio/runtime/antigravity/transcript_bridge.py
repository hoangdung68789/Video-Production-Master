# -*- coding: utf-8 -*-
"""Antigravity transcript approval bridge (does not modify studio/runtime/bridge.py).

Reads Antigravity JSONL transcripts under `<appDataDir>/brain` and accepts only
direct human user messages matching `DUYỆT <GATE|MIG-YYYYMMDD-NN> <12 hex>`.
Tool outputs, system injections, model turns, and subagent transcripts are rejected.
"""
import json
import os
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from studio.runtime.antigravity.common import ensure_runtime_path

ensure_runtime_path()
from professional_gate import digest, require  # noqa: E402

OWNER_GATES = ("G05", "G06", "G08", "G15")
APPROVE_RE = re.compile(
    r"^\s*DUYỆT\s+(G\d\d|MIG-\d{8}-\d{2})\s+([0-9a-f]{12})\s*$",
    re.I | re.M,
)


def default_brain_root():
    env_root = os.environ.get("VPM_AGY_BRAIN_ROOT")
    if env_root:
        return Path(env_root)
    return Path.home() / ".gemini" / "antigravity" / "brain"


def _verified_transcript(path, host_root):
    p = Path(path).resolve()
    root = Path(host_root or default_brain_root()).resolve()
    require(root in p.parents and p.suffix == ".jsonl" and p.is_file(), "transcript ngoài thư mục Antigravity")
    require("subagent" not in [part.lower() for part in p.parts], "transcript subagent không phải kênh owner")
    return p


def _iter_rows(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            yield json.loads(line)


def _extract_human_text(row):
    """Return text only if row represents a direct human user prompt, else None."""
    if not isinstance(row, dict):
        return None
    if row.get("isSidechain") or row.get("isMeta") or row.get("toolCall") or row.get("toolResult"):
        return None
    origin = row.get("origin")
    if isinstance(origin, dict) and origin.get("kind") and origin.get("kind") != "human":
        return None

    rtype = str(row.get("type") or "").lower()
    role = str(row.get("role") or (row.get("message") or {}).get("role") or "").lower()
    if rtype in {"assistant", "model", "system", "tool", "tool_call", "tool_result", "subagent"}:
        return None
    if role in {"assistant", "model", "system", "tool"}:
        return None
    if rtype != "user" and role != "user":
        return None

    msg = row.get("message")
    content = msg.get("content") if isinstance(msg, dict) and "content" in msg else row.get("content", row.get("text"))
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict) and item.get("type") in {"text", "input_text", None} and "text" in item:
                parts.append(str(item["text"]))
        return "\n".join(parts)
    return None


def owner_event_agy(transcript, gate, binding, host_root=None):
    """Verify `DUYỆT <gate> <12-hex>` from a direct human message in an Antigravity transcript."""
    gate_up = gate.upper()
    require(gate_up in OWNER_GATES or re.match(r"^MIG-\d{8}-\d{2}$", gate_up), f"gate không hợp lệ: {gate}")
    p = _verified_transcript(transcript, host_root)
    expected_code = digest(binding)[:12].lower()

    for idx, row in enumerate(_iter_rows(p), start=1):
        text = _extract_human_text(row)
        if not text:
            continue
        for found_gate, found_hex in APPROVE_RE.findall(text):
            if found_gate.upper() == gate_up and found_hex.lower() == expected_code:
                return {
                    "authenticated_owner_event": True,
                    "host": "antigravity",
                    "event_id": row.get("uuid") or row.get("id") or f"line:{idx}",
                    "gate": gate_up,
                    "binding": binding,
                    "decision": "approve",
                    "transcript": str(p),
                }
    return {}
