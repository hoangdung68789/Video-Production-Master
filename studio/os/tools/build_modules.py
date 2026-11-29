#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_modules.py: chia tài liệu canonical VIDEO PRODUCTION MASTER thành các module.

Nguyên tắc: KHÔNG sửa, KHÔNG lược bỏ nội dung gốc. Mỗi dòng nguồn được chép nguyên văn vào đúng
một module, bọc trong marker ẩn  <!-- VPM:SRC Lx-Ly -->  ...  <!-- VPM:/SRC -->.
Tiêu đề module, ghi chú chuyển vị trí, 00_INDEX.md, 02_ID_REGISTRY.md và MANIFEST.json là phần bổ sung,
nằm ngoài marker. verify_studio_os.py ghép lại các khối SRC để chứng minh bản gốc được giữ trọn vẹn.

Dùng (Python 3.8+, chỉ thư viện chuẩn):
  python3 build_modules.py SOURCE.md OUT_DIR           # tạo module; OUT_DIR phải chưa tồn tại hoặc rỗng
  python3 build_modules.py SOURCE.md OUT_DIR --check   # dựng lại trong bộ nhớ, so với OUT_DIR, không ghi

Mã thoát: 0 = thành công; 1 = lỗi cấu trúc (ví dụ mục mới chưa có trong SECTION_MAP: dừng, hỏi OWNER);
2 = --check thấy khác biệt.
"""
import hashlib
import json
import os
import re
import sys
from collections import OrderedDict

CANON_TITLE = "VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM"
SCHEMA = "vpm-modules/1"
HASH_NOTE = "sha256 trên byte UTF-8 sau khi chuẩn hóa CRLF thành LF"

# ---------------------------------------------------------------------------------------------
# Cấu hình module. Thay đổi bảng này là SYSTEM_CHANGE: cần OWNER duyệt (mục 2, 7, 8).
# ---------------------------------------------------------------------------------------------
MODULES = OrderedDict([
    ("CORE", {
        "path": "01_CORE.md",
        "title": "01 — Hiến pháp lõi: CORE-01–20, quyền hạn, phạm vi, phê duyệt, trí nhớ, kiểm soát, migration",
        "load": "Mỗi phiên (nạp qua CLAUDE.md). Đây là phần ràng buộc luôn có hiệu lực.",
    }),
    ("ACC", {
        "path": "03_ACCEPTANCE.md",
        "title": "03 — Acceptance A01–A160, benchmark, traceability, báo cáo OWNER và điều kiện hoàn thành",
        "load": "Khi lập kế hoạch kiểm thử, chạy fixture, nghiệm thu triển khai hoặc báo cáo trạng thái.",
    }),
    ("ARCH", {
        "path": "04_ARCHITECTURE_CONFIG_DEPLOYMENT.md",
        "title": "04 — Kiến trúc, cấu hình logic, schema, mapping runtime và triển khai",
        "load": "Khi SYSTEM_CHANGE, migration, mapping vào workspace/host, hook, schema hoặc cấu hình.",
    }),
    ("D01", {
        "path": "domains/D01_ACADEMY_KNOWLEDGE.md",
        "title": "D01 — Academy, năng lực, tri thức, font/caption, kiểm toán chuyên môn, quản trị tri thức và context",
        "load": "KNOWLEDGE_MAINTENANCE, CONTEXT_MAINTENANCE, đánh giá năng lực/gap, công việc font/caption, R&D.",
    }),
    ("D02", {
        "path": "domains/D02_RESOURCES_CREATIVE.md",
        "title": "D02 — Resource Intelligence; bản đồ TX, CR, VC và phối hợp liên ngành",
        "load": "Chọn/khai thác tài nguyên, typography/text effects, sáng tạo, compositing, phối hợp scene packet.",
    }),
    ("D03", {
        "path": "domains/D03_WORKFLOW_APPROVAL_QC.md",
        "title": "D03 — Workflow vận hành, phê duyệt trực quan và bảo vệ chất lượng",
        "load": "Mọi job NEW_PRODUCTION, TARGETED_REVISION, AUTHORIZED_PROTOTYPE; bàn giao và QC.",
    }),
    ("D04", {
        "path": "domains/D04_RESEARCH_FOOTAGE_RESTORATION.md",
        "title": "D04 — Nghiên cứu mở, tự hiểu footage, chẩn đoán và phục hồi footage thô",
        "load": "Nghiên cứu, tiếp nhận footage, lập kế hoạch dựng thích ứng, chẩn đoán/sửa lỗi footage.",
    }),
    ("D05", {
        "path": "domains/D05_TIMELINE.md",
        "title": "D05 — Timeline Editing & Orchestration Intelligence",
        "load": "Dựng, cắt, chỉnh timeline, keyframe/graph, cue map, quản trị và QC timeline.",
    }),
    ("D06", {
        "path": "domains/D06_POST_PRODUCTION.md",
        "title": "D06 — Advanced Editorial & Post-production",
        "load": "Conform, color/VFX finishing, audio post, mastering, delivery, archive.",
    }),
    ("D07", {
        "path": "domains/D07_SPEECH_EDITING.md",
        "title": "D07 — Speech & Performance Editing, Pause Management và Cut Rhythm",
        "load": "Footage có lời nói/diễn xuất: khoảng lặng, vấp, lặp, từ đệm, nhịp cắt dài/ngắn.",
    }),
])

INDEX_PATH = "00_INDEX.md"
REGISTRY_PATH = "02_ID_REGISTRY.md"
MANIFEST_PATH = "MANIFEST.json"

# Mục cấp 1 -> module. Mục mới chưa có ở đây => dừng (fail closed), hỏi OWNER.
SECTION_MAP = {
    0: "CORE", 1: "CORE", 2: "CORE", 3: "CORE", 4: "CORE", 5: "CORE", 6: "CORE", 7: "CORE", 8: "CORE",
    9: "ARCH", 10: "ACC", 11: "ARCH", 12: "ARCH", 13: "D01", 14: "D02", 15: "D02", 16: "D03",
    17: "D01", 18: "ARCH", 19: "ACC", 20: "D04", 21: "D04", 22: "D04", 23: "ARCH", 24: "D05",
    25: "D06", 26: "D07",
}


def sub_override(sec, sub):
    """Tiểu mục được gom sang module khác module của mục cha."""
    if sec == 5 and sub >= 3:
        return "D01"  # 5.3–5.9: Knowledge Mastery, Academy, gap/competency, graph, R&D, font, caption
    return {
        (23, 3): "ACC",   # Acceptance A81–A104
        (24, 12): "ARCH",  # cấu hình bản đồ timeline và schema logic
        (24, 14): "ACC",  # Acceptance A105–A130
        (26, 6): "ARCH",  # cấu hình logic chung PP/ED
        (26, 8): "ACC",   # Acceptance A131–A160
    }.get((sec, sub))


# Họ ID cho 02_ID_REGISTRY.md và kiểm tra phạm vi trong verify_studio_os.py.
ID_FAMILIES = [
    # prefix, regex (nhóm 1 = số), nhãn, ghi chú tĩnh
    ("CORE-", r"\bCORE-(\d{2}(?:/\d{2})*)\b", "Điều khoản hiến pháp lõi", "Định nghĩa trong tiêu đề mục 1–8, viết gộp theo mục (ví dụ CORE-03/04/08)."),
    ("SI", r"\bSI(\d{2})\b", "Năng lực cấp studio (Studio Intelligence)", "Bảng hợp nhất ở mục 9; nội dung ở 5.4–5.7, 6, 6.1, 6.2."),
    ("AC", r"\bAC(\d{2})\b", "Chiều năng lực Professional Academy", ""),
    ("L", r"\bL([1-7])\b", "Cấp độ năng lực L1–L7", ""),
    ("R", r"\bR(\d{2})\b", "Vai trò chuyên môn (role registry)",
     "R29 chỉ là đề xuất có điều kiện cho Type Designer & Font Engineer (mục 1, 5.8, 13.3): chỉ dùng sau khi kiểm không xung đột registry thật, không tự renumber."),
    ("FD", r"\bFD(\d{2})\b", "Nhánh Type Designer & Font Engineer", ""),
    ("CT", r"\bCT(\d{2})\b", "Nhánh Caption Typography & Motion", "Định nghĩa nội dòng (inline) trong mục 5.9."),
    ("RS", r"\bRS(\d{2})\b", "Taxonomy tài nguyên toàn studio", ""),
    ("FA", r"\bFA(\d{2})\b", "Chiều phân tích footage (footage-centric analysis)", ""),
    ("TX", r"\bTX(\d{2})\b", "Advanced Typography, Text Styling & Visual Effects", ""),
    ("CR", r"\bCR(\d{2})\b", "Creative Resource, Narrative & Emotional Intelligence", ""),
    ("VC", r"\bVC(\d{2})\b", "Advanced Visual Composition, Layering & Compositing", ""),
    ("RF", r"\bRF(\d{2})\b", "Lỗi footage thô: hình ảnh/màu/chuyển động/media và âm thanh/lời thoại/đồng bộ", ""),
    ("TL", r"\bTL(\d{2})\b", "Timeline Intelligence", ""),
    ("PP", r"\bPP(\d{2})\b", "Advanced Editorial & Post-production", ""),
    ("ED", r"\bED(\d{2})\b", "Speech & Performance Editing", ""),
    ("WF", r"\bWF(\d{2})\b", "Workflow", "WF19–23 có bảng route tại 26.7; nội dung chuyên môn của WF20–23 nằm ở 25.5–25.8 (đúng như dòng 'WF19–23 tại mục 26.7' của mục 18.6)."),
    ("A", r"\bA(\d{2,3})\b", "Acceptance test", "Tách theo 5 khối nguồn, nay gom tại 03_ACCEPTANCE.md theo thứ tự tăng dần."),
]
TABLE_ONLY = {"R"}  # vai trò: chỉ tính dòng bảng làm nơi định nghĩa
NOT_REGISTERED = ("Ví dụ minh họa, không phải ID đăng ký: H01/H02 (hook ví dụ, mục 4); "
                  "D0–D5 (mức progressive disclosure, mục 17.5 và cấu hình mục 18).")

H2_RE = re.compile(r"^## (\d+)\.\s+(.*?)\s*$")
H2_ANY_RE = re.compile(r"^## ")
H3_RE = re.compile(r"^### (\d+)\.(\d+)\.?\s+(.*?)\s*$")
FENCE_RE = re.compile(r"^(```|~~~)")


class BuildError(Exception):
    pass


def norm(text):
    return text.replace("\r\n", "\n")


def sha(text):
    return hashlib.sha256(norm(text).encode("utf-8")).hexdigest()


def parse_blocks(lines):
    """Trả về danh sách block: dict(key, start, end, title) với số dòng 1-based, end inclusive."""
    blocks = []
    cur = {"key": ("pre",), "start": 1, "title": "Tiêu đề tài liệu"}
    sec_titles, sub_titles = {}, {}
    in_fence = False
    cur_sec = None
    for i, line in enumerate(lines, start=1):
        s = line.rstrip("\n")
        if FENCE_RE.match(s):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m2 = H2_RE.match(s)
        m3 = H3_RE.match(s)
        if m2:
            n = int(m2.group(1))
            if n in sec_titles:
                raise BuildError("DUPLICATE_SECTION: mục %d xuất hiện hai lần (dòng %d)" % (n, i))
            sec_titles[n] = m2.group(2)
            cur_sec = n
            new = {"key": ("sec", n), "title": m2.group(2)}
        elif H2_ANY_RE.match(s):
            raise BuildError("UNNUMBERED_H2: dòng %d có tiêu đề cấp 2 không đánh số: %r" % (i, s[:80]))
        elif m3:
            n, k = int(m3.group(1)), int(m3.group(2))
            if n != cur_sec:
                raise BuildError("SUBSECTION_MISMATCH: dòng %d là %d.%d nhưng đang ở mục %s" % (i, n, k, cur_sec))
            if (n, k) in sub_titles:
                raise BuildError("DUPLICATE_SUBSECTION: %d.%d (dòng %d)" % (n, k, i))
            sub_titles[(n, k)] = m3.group(3)
            new = {"key": ("sub", n, k), "title": m3.group(3)}
        else:
            continue
        cur["end"] = i - 1
        blocks.append(cur)
        new["start"] = i
        cur = new
    if in_fence:
        raise BuildError("UNCLOSED_FENCE: code fence không đóng")
    cur["end"] = len(lines)
    blocks.append(cur)
    blocks = [b for b in blocks if b["end"] >= b["start"]]
    return blocks, sec_titles, sub_titles


def module_of(key):
    if key[0] == "pre":
        return "CORE"
    sec = key[1]
    if sec not in SECTION_MAP:
        raise BuildError("UNMAPPED_SECTION: mục %d chưa có trong SECTION_MAP. Dừng và hỏi OWNER nên đặt mục này "
                         "vào module nào (đây là SYSTEM_CHANGE)." % sec)
    if key[0] == "sub":
        o = sub_override(sec, key[2])
        if o:
            return o
    return SECTION_MAP[sec]


def label(key):
    if key[0] == "pre":
        return "tiêu đề"
    if key[0] == "sec":
        return "%d" % key[1]
    return "%d.%d" % (key[1], key[2])


def relpath(from_path, to_path):
    return os.path.relpath(to_path, os.path.dirname(from_path) or ".").replace(os.sep, "/")


def link(from_path, to_path):
    return "[`%s`](%s)" % (to_path, relpath(from_path, to_path))


def fmt_keys(keys, sub_titles, sec_titles):
    out = []
    for k in keys:
        if k[0] == "sub":
            out.append("%d.%d %s" % (k[1], k[2], sub_titles[(k[1], k[2])]))
        elif k[0] == "sec":
            out.append("mục %d (phần mở đầu) %s" % (k[1], sec_titles[k[1]]))
    return "; ".join(out)


def moved_notes(path, moved, sub_titles, sec_titles):
    groups = OrderedDict()
    for x in moved:
        groups.setdefault(x["module"], []).append(x["key"])
    return ["> **[Chuyển vị trí]** %s: giữ nguyên văn tại %s.\n\n"
            % (fmt_keys(keys, sub_titles, sec_titles), link(path, MODULES[t]["path"])) for t, keys in groups.items()]


def render_module_header(mid, meta, mine, blocks):
    path = meta["path"]
    parts = OrderedDict()
    for b in mine:
        if b["key"][0] == "pre":
            parts.setdefault("tiêu đề", [])
            continue
        parts.setdefault(b["key"][1], []).append(b["key"])
    contains = []
    for s, keys in parts.items():
        if s == "tiêu đề":
            contains.append("tiêu đề tài liệu")
            continue
        all_keys = [x["key"] for x in blocks if x["key"][0] != "pre" and x["key"][1] == s]
        if keys == all_keys:
            contains.append("mục %d" % s)
        else:
            contains.append("mục " + ", ".join("%d (mở đầu)" % k[1] if k[0] == "sec" else "%d.%d" % (k[1], k[2])
                                               for k in keys))
    h = []
    if mid != "CORE":
        h.append("# %s\n\n" % meta["title"])
    else:
        h.append("## Module 01 — Hiến pháp lõi\n\n")
    h.append("> **Module `%s`** của tài liệu canonical **%s**.\n>\n" % (path, CANON_TITLE))
    h.append("> **Gồm:** %s.\n>\n" % "; ".join(contains))
    h.append("> **Nạp khi:** %s\n>\n" % meta["load"])
    h.append("> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi "
             "tham chiếu \"mục N\" vẫn đúng; tra module chứa mục N tại %s. Các khối **[Chuyển vị trí]** và "
             "**[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.\n\n" % link(path, INDEX_PATH))
    return "".join(h)


def build(source_text):
    text = norm(source_text)
    if not text.endswith("\n"):
        raise BuildError("SOURCE_NO_TRAILING_NEWLINE: thêm một dòng trống cuối file nguồn rồi chạy lại")
    lines = text.splitlines(keepends=True)
    blocks, sec_titles, sub_titles = parse_blocks(lines)
    for b in blocks:
        b["module"] = module_of(b["key"])

    files = OrderedDict()
    segments = []
    section_rows = []  # cho 00_INDEX

    for b in blocks:
        if b["key"][0] in ("sec", "sub"):
            section_rows.append((b["key"], b["title"] if b["key"][0] == "sub" else sec_titles[b["key"][1]],
                                 MODULES[b["module"]]["path"], b["start"], b["end"]))

    for mid, meta in MODULES.items():
        path = meta["path"]
        mine = [b for b in blocks if b["module"] == mid]
        if not mine:
            raise BuildError("EMPTY_MODULE: %s" % mid)
        header = render_module_header(mid, meta, mine, blocks)
        out = [] if mid == "CORE" else [header]
        noted_ctx = set()
        seg = None          # [start, end] của khối SRC đang mở
        prev = None         # block trước của module này

        def flush():
            if seg is not None:
                out.append("<!-- VPM:SRC L%d-L%d -->\n" % (seg[0], seg[1]))
                out.append("".join(lines[seg[0] - 1:seg[1]]))
                out.append("<!-- VPM:/SRC -->\n\n")
                segments.append({"module": path, "start": seg[0], "end": seg[1]})

        for b in mine:
            key = b["key"]
            moved = []
            if prev is not None and b["start"] != prev["end"] + 1:
                moved = [x for x in blocks if prev["end"] < x["start"] < b["start"] and x["key"][0] != "pre"
                         and SECTION_MAP.get(x["key"][1]) == mid and x["module"] != mid]
            foreign = key[0] != "pre" and module_of(("sec", key[1])) != mid
            ctx = foreign and key[1] not in noted_ctx
            after_pre = prev is not None and prev["key"][0] == "pre"
            if seg is not None and b["start"] == seg[1] + 1 and not moved and not ctx and not after_pre:
                seg[1] = b["end"]
                prev = b
                continue
            flush()
            if mid == "CORE" and after_pre:
                out.append("\n" + header)
            out.extend(moved_notes(path, moved, sub_titles, sec_titles))
            if ctx:
                s = key[1]
                out.append("> **[Ngữ cảnh]** Các tiểu mục dưới đây thuộc **mục %d — %s**; phần còn lại của mục %d "
                           "nằm tại %s.\n\n" % (s, sec_titles[s], s, link(path, MODULES[module_of(("sec", s))]["path"])))
                noted_ctx.add(s)
            seg = [b["start"], b["end"]]
            prev = b
        flush()
        tail = [x for x in blocks if x["start"] > prev["end"] and x["key"][0] != "pre"
                and SECTION_MAP.get(x["key"][1]) == mid and x["module"] != mid]
        out.extend(moved_notes(path, tail, sub_titles, sec_titles))
        files[path] = "".join(out).rstrip("\n") + "\n"

    # Kiểm tra phủ kín: mỗi dòng nguồn thuộc đúng một segment.
    covered = sorted((s["start"], s["end"]) for s in segments)
    expect = 1
    for a, z in covered:
        if a != expect:
            raise BuildError("COVERAGE_GAP: thiếu/chồng dòng tại %d (gặp %d)" % (expect, a))
        expect = z + 1
    if expect != len(lines) + 1:
        raise BuildError("COVERAGE_END: phủ tới %d / %d dòng" % (expect - 1, len(lines)))
    # Mỗi điểm cắt phải nằm ngoài code fence (đã đảm bảo vì chỉ cắt ở tiêu đề ngoài fence).

    id_info = scan_ids(lines, blocks)
    files[INDEX_PATH] = render_index(section_rows, sec_titles)
    files[REGISTRY_PATH] = render_registry(id_info, lines, blocks)

    manifest = OrderedDict()
    manifest["canonical_title"] = CANON_TITLE
    manifest["schema"] = SCHEMA
    manifest["hash_algorithm"] = HASH_NOTE
    manifest["source"] = OrderedDict([("sha256", sha(text)), ("bytes", len(text.encode("utf-8"))),
                                      ("lines", len(lines)), ("sections", sorted(sec_titles)),
                                      ("subsections", ["%d.%d" % k for k in sorted(sub_titles)])])
    manifest["section_map"] = OrderedDict((str(k), MODULES[v]["path"]) for k, v in sorted(SECTION_MAP.items()))
    manifest["files"] = [OrderedDict([("path", p), ("sha256", sha(c)), ("bytes", len(c.encode("utf-8")))])
                         for p, c in files.items()]
    manifest["segments"] = sorted(segments, key=lambda s: s["start"])
    rx = dict((p, r) for p, r, _l, _n in ID_FAMILIES)
    manifest["id_families"] = [OrderedDict([("prefix", f["prefix"]), ("regex", rx[f["prefix"]]), ("min", f["min"]),
                                            ("max", f["max"])]) for f in id_info]
    files[MANIFEST_PATH] = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    return files


def section_of_line(blocks, ln):
    for b in blocks:
        if b["start"] <= ln <= b["end"]:
            return b
    return None


def scan_ids(lines, blocks):
    info = []
    for prefix, rx, lab, note in ID_FAMILIES:
        r = re.compile(rx)
        nums = set()
        table_defs, head_defs = {}, {}
        best_line, best_count = None, 0
        for i, line in enumerate(lines, start=1):
            found = [int(n) for x in r.findall(line) for n in x.split("/")]
            if not found:
                continue
            nums.update(found)
            m = re.match(r"^\|\s*" + re.escape(prefix) + r"(\d+)\b", line)
            if m:
                table_defs.setdefault(int(m.group(1)), []).append(i)
            if line.startswith("#") and prefix not in TABLE_ONLY:
                for n in found:
                    head_defs.setdefault(n, []).append(i)
            for n in re.findall(r"\*\*" + re.escape(prefix) + r"(\d+)\*\*", line):
                head_defs.setdefault(int(n), []).append(i)
            if len(set(found)) > best_count:
                best_line, best_count = i, len(set(found))
        defs = {}
        for n in nums:
            defs[n] = sorted(set(table_defs.get(n, []) + head_defs.get(n, [])))
        undefined = [n for n in sorted(nums) if not defs[n]]
        lo, hi = min(nums), max(nums)
        gaps = [n for n in range(lo, hi + 1) if n not in nums]
        info.append({"prefix": prefix, "label": lab, "note": note, "min": lo, "max": hi, "count": len(nums),
                     "gaps": gaps, "defs": defs, "undefined": undefined, "inline_line": best_line})
    return info


def loc_str(blocks, line_nos):
    out = OrderedDict()
    for ln in line_nos:
        b = section_of_line(blocks, ln)
        out.setdefault((label(b["key"]), MODULES[b["module"]]["path"]), None)
    return "; ".join("mục %s (`%s`)" % (l, p) for (l, p) in out)


def fmt_id(prefix, n):
    if prefix == "L":
        return "L%d" % n
    if prefix == "A":
        return "A%02d" % n if n < 100 else "A%d" % n
    return "%s%02d" % (prefix, n)


def render_registry(info, lines, blocks):
    o = ["# 02 — Sổ đăng ký ID (ID registry)\n\n",
         "> Module chỉ mục của tài liệu canonical **%s**. Sinh tự động bởi `build_modules.py` từ nội dung nguồn; "
         "**không chứa quy tắc mới**. Định nghĩa đầy đủ nằm ở mục nguồn ghi trong bảng. Khi thêm ID mới, cập nhật mục "
         "nguồn (có OWNER duyệt) rồi dựng lại; không sửa tay bảng này.\n\n" % CANON_TITLE,
         "## 1. Các họ ID\n\n",
         "| Họ | Ý nghĩa | Phạm vi | Số ID | Định nghĩa tại | Ghi chú |\n|---|---|---|---|---|---|\n"]
    for f in info:
        def_lines = sorted({l for v in f["defs"].values() for l in v})
        where = loc_str(blocks, def_lines) if def_lines else ""
        if f["undefined"] and not def_lines:
            where = loc_str(blocks, [f["inline_line"]]) + " (nội dòng)"
        rng = "%s–%s" % (fmt_id(f["prefix"], f["min"]), fmt_id(f["prefix"], f["max"]))
        notes = [f["note"]] if f["note"] else []
        if f["gaps"]:
            notes.append("Số chưa dùng trong phạm vi: %s." % ", ".join(fmt_id(f["prefix"], g) for g in f["gaps"]))
        o.append("| %s | %s | %s | %d | %s | %s |\n" % (f["prefix"].rstrip("-"), f["label"], rng, f["count"], where,
                                                        " ".join(notes)))
    o.append("\n%s\n\n" % NOT_REGISTERED)

    # Acceptance theo khối
    acc = next(f for f in info if f["prefix"] == "A")
    o.append("## 2. Acceptance theo khối nguồn\n\n| Khối | Mục nguồn | Module |\n|---|---|---|\n")
    runs = []
    for n in sorted(acc["defs"]):
        if not acc["defs"][n]:
            continue
        b = section_of_line(blocks, acc["defs"][n][0])
        k = label(b["key"])
        if runs and runs[-1][2] == k and runs[-1][1] == n - 1:
            runs[-1][1] = n
        else:
            runs.append([n, n, k, MODULES[b["module"]]["path"]])
    for a, z, k, p in runs:
        o.append("| %s–%s | %s | `%s` |\n" % (fmt_id("A", a), fmt_id("A", z), k, p))

    # Workflows
    wf = next(f for f in info if f["prefix"] == "WF")
    o.append("\n## 3. Workflow WF\n\n| WF | Định nghĩa / route tại |\n|---|---|\n")
    for n in sorted(wf["defs"]):
        o.append("| %s | %s |\n" % (fmt_id("WF", n), loc_str(blocks, wf["defs"][n]) or "—"))

    # Roles with names from seed table 5.4
    o.append("\n## 4. Vai trò R (tên theo bảng seed mục 5.4)\n\n| ID | Tên vai trò | Có dòng bảng tại |\n|---|---|---|\n")
    rf = next(f for f in info if f["prefix"] == "R")
    names = {}
    for line in lines:
        m = re.match(r"^\|\s*R(\d{2}) ([^|]+?)\s*\|", line)
        if m and int(m.group(1)) not in names:
            names[int(m.group(1))] = m.group(2)
    for n in sorted(rf["defs"]):
        o.append("| R%02d | %s | %s |\n" % (n, names.get(n, "(đề xuất có điều kiện, xem ghi chú họ R)"),
                                          loc_str(blocks, rf["defs"][n]) or "—"))
    return "".join(o)


STATIC_INDEX_HEAD = """# 00 — Chỉ mục Studio OS (định tuyến, không phải luật)

> Module chỉ mục của tài liệu canonical **{title}**. File này chỉ định tuyến: không thêm, bớt hay thay đổi quy tắc. Quy tắc nằm ở mục nguồn. Khi file này và mục nguồn khác nhau, mục nguồn thắng; báo OWNER để sửa chỉ mục.

## 1. Cách nạp

- **Mỗi phiên:** [`01_CORE.md`](01_CORE.md), nạp qua `CLAUDE.md`. CORE gồm phần tiêu đề, mục 0–4, 5.1–5.2, 6–8. Chỉ mục đọc theo nhiệm vụ gốc nằm ở mục 0.
- **Theo nhiệm vụ:** chỉ nạp module cần thiết (mục 0, 7, 17). Xem bảng 3 bên dưới.
- **Tra ID:** [`02_ID_REGISTRY.md`](02_ID_REGISTRY.md). **Kiểm thử:** [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md). **Kiến trúc, cấu hình, triển khai:** [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md).
- **Số mục giữ nguyên như bản gốc.** "Mục 16" luôn là mục 16 dù nằm ở file nào. Tra bảng 2 để biết file chứa mục đó.
- **Toàn vẹn:** `MANIFEST.json` ghi hash từng file và vị trí từng khối nguồn. Lệnh `verify_studio_os.py reconstruct` ghép lại đúng từng byte của bản nguồn canonical.

## 2. Bản đồ mục → module

| Mục | Tiêu đề | Module | Dòng nguồn |
|---|---|---|---|
"""

STATIC_INDEX_TAIL = """
## 3. Hồ sơ nạp theo loại nhiệm vụ (mục 2)

Đây là gợi ý định tuyến. Opus chọn module theo task contract và context packet (mục 7, 17.5), không nạp toàn văn.

| Loại nhiệm vụ | Luôn có | Thêm khi liên quan |
|---|---|---|
| QUESTION / PROPOSAL / READ_ONLY_ANALYSIS | 01_CORE | Module của chủ đề được hỏi (bảng 2) |
| NEW_PRODUCTION | 01_CORE; D03 (16); D04 (21–22) | D02 (14–15); D05 (24); D06 (25); D07 (26); 03 (test liên quan) |
| TARGETED_REVISION | 01_CORE (mục 3); D03 (16.3, WF02); D05 (24.10) | D07 khi sửa lời nói/nhịp; D02 khi đổi text/tài nguyên; 03 |
| AUTHORIZED_PROTOTYPE | 01_CORE; D03 (16.1) | Module chuyên môn của mẫu thử |
| SYSTEM_CHANGE | 01_CORE (7–8); 04 | 03 (acceptance liên quan) |
| KNOWLEDGE_MAINTENANCE | 01_CORE; D01 (5.3–5.9, 13, 17) | 02; D04 (20); D02 (14) |
| CONTEXT_MAINTENANCE | 01_CORE; D01 (17.5–17.7) | 04 (18.5 hook mapping) |

## 4. Chỉ mục nguyên tắc xuyên suốt (P01–P14)

Các nguyên tắc dưới đây được nhắc lại ở nhiều mục. **Quyết định của OWNER ngày 2026-11-29: giữ nguyên mọi ý lặp**, vì mỗi lần nhắc lại mang ý nghĩa và vai trò riêng trong tổng thể (ngữ cảnh, chủ thể, điều kiện hoặc vị trí trong quy trình). Không rút gọn, gộp hay xóa ý lặp khi cập nhật tài liệu, kể cả khi trông như trùng lặp, trừ khi OWNER yêu cầu rõ. Bảng này chỉ gán mã để tham chiếu nhanh. Câu chữ ràng buộc là câu ở mục nguồn chính. Nếu các lần nhắc lại diễn đạt khác nhau, áp dụng thứ tự ưu tiên ở mục 4; nếu mâu thuẫn trong cùng phạm vi thì báo và hỏi OWNER.

| Mã | Nguyên tắc (tóm tắt để tra cứu, không thay câu gốc) | Mục nguồn chính | Cũng xuất hiện tại (không đầy đủ) |
|---|---|---|---|
| P01 | Phân loại yêu cầu; thiếu thông tin làm đổi kết quả thì `WAITING_FOR_CLARIFICATION` và dừng | 2 | 7, 16 |
| P02 | Approval chỉ từ OWNER, gắn contract; memory, chat, im lặng, lời agent không phải approval | 2 | 5.1, 7, 16.1, 17.1 |
| P03 | Strict scope và surgical revision; ngoài allowlist thì `SCOPE_VIOLATION` | 3 | 7, 16.1, 16.4, 24.10 |
| P04 | Decision scope hẹp nhất; chỉ OWNER nâng thành quy tắc toàn cục | 4 | 17.2 |
| P05 | Tự do tư duy và sáng tạo ≠ tự thực thi; cần mẫu trực quan được duyệt trước quyết định sáng tạo chính thức | 4 | 0, 2, 16.1, 19.5 |
| P06 | Không bịa kết quả, nguồn, PASS, capability; bằng chứng thật, không PASS trên giấy | 3 | 1, 5.6, 6, 10, 21–23, 26 |
| P07 | Một nguồn sự thật canonical; không tạo DB, gate, registry, thư mục hay pipeline song song | 5.1 | 6, 9, 12, 17.4, 23 |
| P08 | Không preset hay mapping cứng; phương pháp theo footage, brief và evidence | 4 | 5.6, 5.7, 6, 14 |
| P09 | Bảo vệ original, baseline, accepted; chỉ sửa trong staging có rollback | 3 | 7, 12.3, 24.10 |
| P10 | Clean-slate: cách ly legacy, không resume luật cũ | 8 | 10, 11 |
| P11 | Context tối thiểu theo task; CLAUDE.md ngắn; nạp theo ID | 7 | 0, 5.4, 17.5–17.6 |
| P12 | Opus chịu trách nhiệm sản phẩm; review độc lập; `READY_FOR_OWNER_REVIEW` ≠ `OWNER_ACCEPTED` | 1, 6 | 6.2, 7, 16.1 |
| P13 | Probe host, model, effort, tool thực tế; không giả capability | 1, 7 | 5.6, 5.8, 9, 12.3, 18.5 |
| P14 | Chủ động phát triển chuyên môn trong envelope được duyệt; thiếu thì ghi `GAP_OPEN` | 5.4 | 5.5, 5.7, 13 |

## 5. Ghi chú đọc

- Văn xuôi viết bằng tiếng Việt. Bảng, code/YAML/Mermaid, ID, tên năng lực, nhãn trạng thái và thuật ngữ chuyên ngành dùng tiếng Anh theo quy ước của tài liệu; phần tiếng Anh có hiệu lực như phần tiếng Việt.
- Đoạn dài được trình bày thành câu dẫn và gạch đầu dòng, mỗi ý một dòng.
- Ghi chú **[Chuyển vị trí]** đánh dấu chỗ một tiểu mục đã được gom sang module khác. Ghi chú **[Ngữ cảnh]** cho biết tiểu mục thuộc mục cha nào.
- Lịch sử tái cấu trúc được ghi ngoài bộ canonical (mục 19.5), tại `MIGRATION_RECORD.md` trong route Migration_Registry/BACKUP.
"""


def render_index(rows, sec_titles):
    o = [STATIC_INDEX_HEAD.format(title=CANON_TITLE)]
    for key, title, path, a, z in rows:
        lab = "**%d**" % key[1] if key[0] == "sec" else "%d.%d" % (key[1], key[2])
        t = title.replace("|", "\\|")
        o.append("| %s | %s | [`%s`](%s) | L%d–L%d |\n" % (lab, t, path, path, a, z))
    o.append(STATIC_INDEX_TAIL)
    return "".join(o)


def read_text(p):
    with open(p, "r", encoding="utf-8", newline="") as fh:
        return fh.read()


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    src, out = argv[1], argv[2]
    check = "--check" in argv[3:]
    try:
        files = build(read_text(src))
    except BuildError as e:
        print("BUILD_ERROR:", e)
        return 1
    if check:
        diff = []
        for p, c in files.items():
            fp = os.path.join(out, p)
            if not os.path.exists(fp):
                diff.append("MISSING " + p)
            elif sha(read_text(fp)) != sha(c):
                diff.append("DIFFERENT " + p)
        for d in diff:
            print(d)
        print("CHECK_OK" if not diff else "CHECK_DIFF (%d)" % len(diff))
        return 0 if not diff else 2
    if os.path.exists(out) and os.listdir(out):
        print("REFUSED: %s đã có nội dung; chọn thư mục staging trống" % out)
        return 1
    for p, c in files.items():
        fp = os.path.join(out, p)
        os.makedirs(os.path.dirname(fp) or out, exist_ok=True)
        with open(fp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(c)
        print("WROTE %-48s sha256=%s" % (p, sha(c)))
    print("BUILD_OK files=%d source_sha256=%s" % (len(files), sha(read_text(src))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
