# -*- coding: utf-8 -*-
"""Shared helpers for Antigravity Studio OS adapters (stdlib only)."""
import json
import os
import sqlite3
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STUDIO = ROOT / "studio"
RUNTIME_DIR = STUDIO / "runtime"
OS_DIR = STUDIO / "os"
DEFAULT_DB = STUDIO / "state" / "ledger" / "studio.db"
DEFAULT_ERRLOG = STUDIO / "state" / "migration" / "MIG-20261201-01" / "agy_hook_errors.log"


def ensure_runtime_path():
    """Ensure studio/runtime is on sys.path for direct script or -m execution."""
    rt = str(RUNTIME_DIR)
    if rt not in sys.path:
        sys.path.insert(0, rt)


def get_root():
    return Path(os.environ.get("VPM_ROOT") or ROOT).resolve()


def get_studio():
    return get_root() / "studio"


def get_db(db=None):
    if db is not None:
        return Path(db)
    env_db = os.environ.get("VPM_NOTEBOOK_DB")
    if env_db:
        return Path(env_db)
    return get_studio() / "state" / "ledger" / "studio.db"


def get_errlog():
    return Path(os.environ.get("VPM_AGY_ERRLOG") or DEFAULT_ERRLOG)


def norm_path(p):
    """Normalize a path string to forward-slash case-folded absolute form."""
    return os.path.normcase(os.path.abspath(os.path.expanduser(str(p)))).replace("\\", "/")


def resolve_path(p):
    """Resolve symlinks/junctions before normalizing; fall back to norm_path."""
    raw = str(p)
    try:
        resolved = Path(os.path.expanduser(raw)).resolve()
        return norm_path(resolved)
    except OSError:
        return norm_path(raw)


def read_stdin_json():
    """Read and decode a JSON object from stdin."""
    raw = sys.stdin.buffer.read().decode("utf-8")
    if not raw.strip():
        return {}
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("stdin payload must be a JSON object")
    return data


def write_json(obj):
    """Write a JSON object to stdout in UTF-8."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")


def log_error(tag, exc):
    """Append a redacted error entry without dumping raw stdin or secrets."""
    try:
        errlog = get_errlog()
        errlog.parent.mkdir(parents=True, exist_ok=True)
        msg = str(exc).splitlines()[0][:200] if str(exc) else ""
        with errlog.open("a", encoding="utf-8") as fh:
            fh.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")} [{tag}] {type(exc).__name__}: {msg}\n')
    except OSError:
        pass


def connect_ro(db=None):
    """Open studio.db strictly read-only via SQLite URI; return None if missing."""
    p = get_db(db)
    if not p.is_file():
        return None
    uri = p.resolve().as_uri() + "?mode=ro"
    return sqlite3.connect(uri, uri=True, timeout=5)
