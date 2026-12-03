# -*- coding: utf-8 -*-
"""Unified CLI for Antigravity Studio OS operations.

Commands:
  doctor-agy                              Probe Python stdlib/media modules, binaries, and .agents config
  preflight [--session ID]                Verify studio/os, studio.db integrity, recovery state, leases, hooks
  packet --mode MODE [--roles R14,R29]    Build and print verified Context Manifest JSON
  check-video <path>                      Verify kiem_vai_tro.json PASS/CHO_DUYET for work outputs (replaces SendUserFile)
  handoff <task> --from OLD --to NEW      Transfer lease fencing token in studio.db
  checkpoint [--session ID] [--trigger T] Record checkpoint and render SESSION_NOTEBOOK.md
"""
import argparse
import hashlib
import importlib.util
import json
import shutil
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from studio.runtime.antigravity.common import (
    connect_ro,
    ensure_runtime_path,
    get_db,
    get_root,
    get_studio,
)
from studio.runtime.antigravity.context_packet import build_packet

ensure_runtime_path()
import host_guard as claude_guard  # noqa: E402
import notebook as nb  # noqa: E402

MEDIA_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4", ".mov", ".webm", ".mkv"}


def cmd_doctor_agy(_args):
    mods = ["PIL", "numpy", "scipy", "librosa", "soundfile", "fontTools", "jsonschema", "faster_whisper", "cv2", "sklearn", "sqlite3"]
    mod_status = {}
    for m in mods:
        if not importlib.util.find_spec(m):
            mod_status[m] = "MISSING"
        else:
            try:
                __import__(m)
                mod_status[m] = "OK"
            except Exception as exc:
                mod_status[m] = f"BROKEN({type(exc).__name__})"

    bins = ["ffmpeg", "ffprobe", "node", "npm", "npx", "git", "yt-dlp"]
    bin_status = {b: bool(shutil.which(b)) for b in bins}

    root = get_root()
    hooks_cfg = root / ".agents" / "hooks.json"
    skills_cfg = root / ".agents" / "skills.json"
    out = {
        "host": "antigravity",
        "python": sys.version.split()[0],
        "executable": sys.executable,
        "modules": mod_status,
        "binaries": bin_status,
        "hooks_json_exists": hooks_cfg.is_file(),
        "skills_json_exists": skills_cfg.is_file(),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_preflight(args):
    root = get_root()
    studio = get_studio()
    os_tools = studio / "os" / "tools"
    if str(os_tools) not in sys.path:
        sys.path.insert(0, str(os_tools))
    import verify_studio_os  # noqa: E402

    verify_code = verify_studio_os.cmd_verify(str(studio / "os"), None)
    db_file = get_db()
    db_ok = False
    rec_state = None
    active_leases = []
    if db_file.is_file():
        conn = connect_ro(db_file)
        try:
            chk = conn.execute("PRAGMA integrity_check").fetchall()
            db_ok = chk == [("ok",)]
            rec_state = conn.execute(
                "SELECT state, reason FROM recovery WHERE session=?",
                (args.session,),
            ).fetchone()
            active_leases = conn.execute(
                "SELECT task, owner, token, expires FROM leases WHERE expires > strftime('%s','now')"
            ).fetchall()
        finally:
            conn.close()

    hooks_file = root / ".agents" / "hooks.json"
    hooks_ok = False
    registered_events = []
    if hooks_file.is_file():
        data = json.loads(hooks_file.read_text(encoding="utf-8"))
        for cfg in data.values():
            if isinstance(cfg, dict):
                for ev in ("SessionStart", "PreInvocation", "PreToolUse", "Stop"):
                    if ev in cfg and ev not in registered_events:
                        registered_events.append(ev)
        hooks_ok = set(registered_events) >= {"SessionStart", "PreInvocation", "PreToolUse", "Stop"}

    adapter_files = [
        "common.py",
        "session_start.py",
        "host_guard.py",
        "subagent_guard.py",
        "lifecycle.py",
        "transcript_bridge.py",
        "context_packet.py",
        "cli.py",
    ]
    adapters_ok = all((studio / "runtime" / "antigravity" / f).is_file() for f in adapter_files)

    passed = (verify_code == 0) and db_ok and hooks_ok and adapters_ok
    report = {
        "preflight": "PASS" if passed else "FAIL",
        "canonical_verify_exit": verify_code,
        "db_integrity_ok": db_ok,
        "session": args.session,
        "recovery_state": list(rec_state) if rec_state else None,
        "mutation_allowed": (rec_state is None) or (rec_state[0] in claude_guard.MUTATION_OK),
        "active_leases": [{"task": t, "owner": o, "token": tk, "expires": ex} for t, o, tk, ex in active_leases],
        "hooks_registered": registered_events,
        "adapters_ok": adapters_ok,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if passed else 1


def cmd_packet(args):
    roles = [r.strip() for r in args.roles.split(",") if r.strip()] if args.roles else []
    pkt = build_packet(args.mode, roles=roles)
    print(json.dumps(pkt, ensure_ascii=False, indent=2))
    return 0 if pkt.get("valid") else 1


def check_media_file(fpath):
    """Verify a single media file under studio/projects/*/work/ has valid fresh kiem_vai_tro.json."""
    p = Path(fpath).resolve()
    if not p.is_file():
        return f"không tồn tại file: {fpath}"
    if p.suffix.lower() not in MEDIA_EXTS:
        return None
    posix = p.as_posix().lower()
    if "/studio/projects/" not in posix or "/work/" not in posix:
        return None

    cur = p.parent
    while cur.name.lower() != "work" and cur != cur.parent:
        bc = cur / "kiem_vai_tro.json"
        if bc.is_file():
            data = json.loads(bc.read_text(encoding="utf-8"))
            res = data.get("ket_qua")
            if res not in ("PASS", "CHO_DUYET"):
                return f"{bc}: {res} — {len(data.get('loi', []))} lỗi chưa sửa"
            if res == "CHO_DUYET" and p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
                return f"{bc}: CHO_DUYET chỉ hợp lệ cho khung ảnh tĩnh"
            if bc.stat().st_mtime < p.stat().st_mtime:
                return f"{bc} cũ hơn {p.name} — chạy lại kiem_vai_tro.py"
            spec_raw = data.get("dac_ta") or ""
            spec_path = Path(spec_raw)
            if not spec_path.is_absolute():
                spec_path = (cur / spec_raw) if (cur / spec_raw).is_file() else (get_root() / spec_raw)
            if not spec_path.is_file():
                return f"không thấy vai_tro.json ({spec_raw})"
            if hashlib.sha256(spec_path.read_bytes()).hexdigest() != data.get("sha256"):
                return f"{spec_path.name} đã đổi sau lần kiểm — chạy lại kiem_vai_tro.py"
            return None
        cur = cur.parent
    return f"chưa có kiem_vai_tro.json cho {p}"


def cmd_check_video(args):
    target = Path(args.path).resolve()
    if not target.exists():
        print(f"FAIL: không thấy đường dẫn {args.path}")
        return 1
    files = [target] if target.is_file() else sorted(p for p in target.rglob("*") if p.is_file() and p.suffix.lower() in MEDIA_EXTS)
    errors = []
    checked = 0
    for f in files:
        if "/studio/projects/" in f.as_posix().lower() and "/work/" in f.as_posix().lower():
            checked += 1
            err = check_media_file(f)
            if err:
                errors.append(err)
    if checked == 0:
        print(json.dumps({"status": "NO_WORK_MEDIA", "path": str(target), "checked": 0}, ensure_ascii=False))
        return 0
    if errors:
        print(json.dumps({"status": "FAIL", "checked": checked, "errors": errors}, ensure_ascii=False, indent=2))
        return 1
    print(json.dumps({"status": "PASS", "checked": checked, "errors": []}, ensure_ascii=False))
    return 0


def cmd_handoff(args):
    c = nb.connect(get_db())
    try:
        tok = nb.handoff(c, args.task, args.frm, args.to, session=args.session)
        print(json.dumps({"handoff": "OK", "task": args.task, "from": args.frm, "to": args.to, "token": tok}, ensure_ascii=False))
    finally:
        c.close()
    return 0


def cmd_checkpoint(args):
    c = nb.connect(get_db())
    try:
        cid, h, miss = nb.checkpoint(c, session=args.session, trigger=args.trigger)
        nb.render(c)
        print(json.dumps({"checkpoint": cid, "hash12": h[:12], "missing_count": len(miss)}, ensure_ascii=False))
    finally:
        c.close()
    return 0


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="antigravity.cli")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("doctor-agy").set_defaults(func=cmd_doctor_agy)

    pf = sub.add_parser("preflight")
    pf.add_argument("--session", default="*")
    pf.set_defaults(func=cmd_preflight)

    pk = sub.add_parser("packet")
    pk.add_argument("--mode", required=True)
    pk.add_argument("--roles", default="")
    pk.set_defaults(func=cmd_packet)

    cv = sub.add_parser("check-video")
    cv.add_argument("path")
    cv.set_defaults(func=cmd_check_video)

    ho = sub.add_parser("handoff")
    ho.add_argument("task")
    ho.add_argument("--from", dest="frm", required=True)
    ho.add_argument("--to", required=True)
    ho.add_argument("--session", default="antigravity")
    ho.set_defaults(func=cmd_handoff)

    ck = sub.add_parser("checkpoint")
    ck.add_argument("--session", default="antigravity")
    ck.add_argument("--trigger", default="agy:manual")
    ck.set_defaults(func=cmd_checkpoint)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
