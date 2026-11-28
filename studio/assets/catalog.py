"""Tra kho tài nguyên chỉ đọc bằng tên, nhóm và đường dẫn."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import unicodedata

from studio.runtime.orchestrator import digest, write_json


DEFAULT_SOURCE = Path(r"C:\Users\Admin\Downloads\Tài nguyên edit")
DEFAULT_CATALOG = Path(__file__).with_name("catalog.json")
SCHEMA_VERSION = 1
RIGHTS_STATUS = "unverified"
FORMATS = {
    "audio": {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".ogg", ".wav"},
    "font": {".fon", ".otf", ".ttc", ".ttf", ".woff", ".woff2"},
    "lut": {".3dl", ".cube", ".look"},
    "image": {".gif", ".jpeg", ".jpg", ".png", ".tif", ".tiff", ".webp"},
    "video": {".avi", ".mkv", ".mov", ".mp4", ".webm"},
    "reference": {".md", ".pdf", ".rtf", ".txt", ".xlsx"},
    "archive": {".7z", ".rar", ".zip"},
}
KIND_BY_EXTENSION = {ext: kind for kind, exts in FORMATS.items() for ext in exts}
KINDS = sorted({*FORMATS, "music", "sfx", "background", "overlay", "transition", "safe-zone"})
RIGHTS_WORDS = re.compile(r"license|licence|copyright|read\s*me|giay phep|youtube upload|\bofl\b")


def fold(value):
    decomposed = unicodedata.normalize("NFKD", value.casefold().replace("đ", "d"))
    plain = "".join(char for char in decomposed if not unicodedata.combining(char))
    return " ".join(re.findall(r"\w+", plain.replace("_", " ")))


def category(relative_path):
    kind = KIND_BY_EXTENSION.get(relative_path.suffix.lower())
    folders = [fold(part) for part in relative_path.parts[:-1]]
    if kind == "audio":
        for folder in folders:
            if folder.startswith("nhac ban quyen tong hop"):
                return "music"
            if folder.startswith(("sound effect", "soundeffect")):
                return "sfx"
    if kind in {"image", "video"}:
        for folder in folders:
            if folder == "90" or folder == "99 khongphailut":
                return "reference"
            if folder == "safe zone":
                return "safe-zone"
            if folder.startswith("transition"):
                return "transition"
            if folder.startswith("animated"):
                return "overlay"
            if folder.startswith(("background", "video background")):
                return "background"
    return kind


def is_link(info):
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def raise_walk_error(error):
    raise error


def build_catalog(root):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"Đường dẫn nguồn phải là thư mục: {root}")

    assets = []
    for directory, folders, names in os.walk(root, onerror=raise_walk_error):
        parent = Path(directory)
        folders[:] = [
            name for name in folders
            if name.casefold() != "__macosx" and not name.startswith(".")
            and not is_link((parent / name).lstat())
        ]
        for name in names:
            if name.startswith(".") or name.casefold() in {"agents.md", "claude.md"}:
                continue
            path = parent / name
            relative_path = path.relative_to(root)
            kind = category(relative_path)
            if kind is None:
                continue
            info = path.lstat()
            if not stat.S_ISREG(info.st_mode) or is_link(info):
                continue
            relative = relative_path.as_posix()
            assets.append({
                "id": hashlib.sha256(relative.encode("utf-8")).hexdigest()[:16],
                "kind": kind,
                "path": relative,
                "size_bytes": info.st_size,
                "mtime_ns": info.st_mtime_ns,
            })

    assets.sort(key=lambda asset: asset["path"])
    return {
        "schema_version": SCHEMA_VERSION,
        "source_root": str(root),
        "rights_status": RIGHTS_STATUS,
        "counts": dict(sorted(Counter(asset["kind"] for asset in assets).items())),
        "assets": assets,
    }


def search(assets, query, kind, limit):
    terms = set(fold(query).split())
    matches = []
    for asset in assets:
        if kind and asset["kind"] != kind:
            continue
        relative = Path(asset["path"])
        name = fold(relative.stem)
        if all(term in fold(asset["path"]) for term in terms):
            name_score = sum(term in name for term in terms)
            matches.append((-name_score, name, asset["path"], asset))
    matches.sort(key=lambda match: match[:3])
    return len(matches), [match[3] for match in matches[:limit]]


def verify_source(root, asset):
    path = (root / asset["path"]).resolve(strict=True)
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"Tệp không hợp lệ trong kho: {asset['path']}")
    info = path.stat()
    if (info.st_size, info.st_mtime_ns) != (asset["size_bytes"], asset["mtime_ns"]):
        raise ValueError(f"Tệp đã thay đổi. Chạy build rồi thử lại: {asset['path']}")
    return path


def nearby_documents(assets, asset):
    by_folder = defaultdict(list)
    for entry in assets:
        path = Path(entry["path"])
        if entry["kind"] == "reference" and RIGHTS_WORDS.search(fold(path.stem)):
            by_folder[path.parent].append(entry["path"])
    return [
        path for folder in Path(asset["path"]).parents if folder != Path(".")
        for path in by_folder[folder] if path != asset["path"]
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    actions = parser.add_subparsers(dest="action", required=True)
    build = actions.add_parser("build", help="Quét nguồn và cập nhật danh mục")
    build.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    actions.add_parser("verify", help="Đối chiếu danh mục với thư mục nguồn")
    find = actions.add_parser("search", help="Tìm theo tên tệp và thư mục")
    find.add_argument("query", nargs="?", default="")
    find.add_argument("--kind", choices=KINDS)
    find.add_argument("--limit", type=int, default=10)
    show = actions.add_parser("show", help="Kiểm tra một tệp và lấy đường dẫn, SHA-256")
    show.add_argument("id")
    args = parser.parse_args()

    try:
        if args.action == "build":
            root = args.source.resolve(strict=True)
            if args.catalog.resolve().is_relative_to(root):
                raise ValueError("Chọn đường dẫn danh mục bên ngoài thư mục nguồn")
            catalog = build_catalog(root)
            write_json(args.catalog, catalog)
        else:
            catalog = json.loads(args.catalog.read_text(encoding="utf-8"))
            if catalog["schema_version"] != SCHEMA_VERSION:
                raise ValueError("Phiên bản danh mục đã cũ. Chạy lại build")
            root = Path(catalog["source_root"])

        if args.action == "verify" and catalog != build_catalog(root):
            raise ValueError("Kho có thay đổi. Chạy build để cập nhật danh mục")

        if args.action == "search":
            if args.limit < 1:
                parser.error("--limit phải từ 1 trở lên")
            total, matches = search(catalog["assets"], args.query, args.kind, args.limit)
            result = {"matches": total, "rights_status": catalog["rights_status"], "assets": matches}
        elif args.action == "show":
            asset = next((row for row in catalog["assets"] if row["id"] == args.id), None)
            if asset is None:
                raise ValueError(f"Không tìm thấy mã tài nguyên: {args.id}")
            path = verify_source(root, asset)
            file_hash = digest(path)
            verify_source(root, asset)
            result = {
                **asset, "source_path": str(path), "sha256": file_hash,
                "rights_status": catalog["rights_status"],
                "possible_rights_documents": nearby_documents(catalog["assets"], asset),
            }
        else:
            result = {"source_root": str(root), "total": len(catalog["assets"]), "counts": catalog["counts"]}
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Lỗi: {error}\n")

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
