# -*- coding: utf-8 -*-
"""Dynamic Context Compiler for Antigravity (mục 17.5 & G.22 §4 / RT05).

Verifies module SHA-256 hashes against studio/os/MANIFEST.json and compiles a
task-scoped context packet with role dossiers, K lessons, checks, open gaps,
active leases, and preference count from studio.db (mode=ro).
"""
import hashlib
import json
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from studio.runtime.antigravity.common import (
    connect_ro,
    ensure_runtime_path,
    get_studio,
)

ensure_runtime_path()
import knowledge as kg  # noqa: E402

MODE_MODULES = {
    "QUESTION": ["01_CORE.md", "00_INDEX.md"],
    "PROPOSAL": ["01_CORE.md", "00_INDEX.md"],
    "READ_ONLY_ANALYSIS": ["01_CORE.md", "00_INDEX.md"],
    "NEW_PRODUCTION": [
        "01_CORE.md",
        "00_INDEX.md",
        "domains/D03_WORKFLOW_APPROVAL_QC.md",
        "domains/D04_RESEARCH_FOOTAGE_RESTORATION.md",
    ],
    "TARGETED_REVISION": [
        "01_CORE.md",
        "00_INDEX.md",
        "domains/D03_WORKFLOW_APPROVAL_QC.md",
        "domains/D05_TIMELINE.md",
    ],
    "AUTHORIZED_PROTOTYPE": [
        "01_CORE.md",
        "00_INDEX.md",
        "domains/D03_WORKFLOW_APPROVAL_QC.md",
    ],
    "SYSTEM_CHANGE": [
        "01_CORE.md",
        "00_INDEX.md",
        "04_ARCHITECTURE_CONFIG_DEPLOYMENT.md",
        "03_ACCEPTANCE.md",
    ],
    "KNOWLEDGE_MAINTENANCE": [
        "01_CORE.md",
        "00_INDEX.md",
        "domains/D01_ACADEMY_KNOWLEDGE.md",
        "02_ID_REGISTRY.md",
    ],
    "CONTEXT_MAINTENANCE": [
        "01_CORE.md",
        "00_INDEX.md",
        "domains/D01_ACADEMY_KNOWLEDGE.md",
        "04_ARCHITECTURE_CONFIG_DEPLOYMENT.md",
    ],
}


def _sha_lf(path):
    raw = Path(path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def build_packet(mode, roles=None, db=None, os_dir=None):
    mode_up = str(mode or "READ_ONLY_ANALYSIS").upper()
    if mode_up not in MODE_MODULES:
        raise ValueError(f"mode không hợp lệ: {mode}")
    os_root = Path(os_dir) if os_dir else (get_studio() / "os")
    manifest_file = os_root / "MANIFEST.json"
    if not manifest_file.is_file():
        return {"valid": False, "freshness": "MISSING_MANIFEST", "mode": mode_up, "modules": []}

    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    expected_map = {item["path"]: item["sha256"] for item in manifest.get("files", [])}

    modules = []
    stale = False
    for rel in MODE_MODULES[mode_up]:
        fp = os_root / rel
        exp_sha = expected_map.get(rel)
        if not fp.is_file():
            modules.append({"path": rel, "status": "MISSING", "expected_sha256": exp_sha, "actual_sha256": None})
            stale = True
            continue
        act_sha = _sha_lf(fp)
        ok = bool(exp_sha and act_sha == exp_sha)
        if not ok:
            stale = True
        modules.append({
            "path": rel,
            "status": "OK" if ok else "HASH_MISMATCH",
            "expected_sha256": exp_sha,
            "actual_sha256": act_sha,
        })

    role_packets = []
    leases = []
    pref_count = 0
    conn = connect_ro(db)
    if conn is not None:
        try:
            pref_count = conn.execute(
                "SELECT COUNT(*) FROM events WHERE field='preferences' AND closed_by IS NULL AND source<>'close'"
            ).fetchone()[0]
            now_ts = int(time.time())
            leases = [
                {"task": t, "owner": o, "token": tk, "expires": ex}
                for t, o, tk, ex in conn.execute(
                    "SELECT task, owner, token, expires FROM leases WHERE expires > ? ORDER BY task",
                    (now_ts,),
                ).fetchall()
            ]
            for r in roles or []:
                r_id = r.strip().upper()
                if r_id:
                    role_packets.append(kg.role_packet(conn, r_id))
        finally:
            conn.close()

    return {
        "valid": not stale,
        "freshness": "FRESH" if not stale else "STALE_OR_TAMPERED",
        "mode": mode_up,
        "manifest_sha256": _sha_lf(manifest_file),
        "modules": modules,
        "roles": role_packets,
        "active_leases": leases,
        "preference_count": pref_count,
    }
