#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply_revision.py: áp một revision đã được OWNER duyệt lên bản canonical một file, có kiểm chứng.

Dùng (Python 3.8+, chỉ thư viện chuẩn):
  python3 apply_revision.py BAN_GOC.md REVISION.json BAN_MOI.md

Revision gồm hai loại thao tác, chạy theo thứ tự:
  1. "replace": thay đúng một chuỗi `old` bằng `new`. `old` phải xuất hiện ĐÚNG MỘT LẦN, nếu không thì báo lỗi.
     Câu gốc bị thay được lưu nguyên văn trong REVISION.json và file NOTES đi kèm.
  2. "split_long_paragraphs": chỉ đổi định dạng. Đoạn văn dài được tách thành câu dẫn và gạch đầu dòng, mỗi câu
     một dòng. Script tự kiểm: nối các câu lại bằng một dấu cách phải ra đúng đoạn cũ, không thêm, bớt hay đổi chữ.
  Thao tác "replace" dùng để xóa câu lặp có thêm trường `covered_by`: danh sách câu bao phủ. Sau khi áp, mọi câu bao
  phủ phải còn nguyên trong kết quả; nếu không, script báo FAIL vì nội dung đã bị mất.

Kết quả:
  - Bản gốc trùng `base_sha256` và kết quả trùng `result_sha256` => REVISION_OK (bằng chứng: bản mới = bản gốc
    + đúng các thay đổi đã liệt kê).
  - Bản gốc khác `base_sha256` (OWNER đã sửa thêm trên máy): script vẫn thử áp và liệt kê thao tác nào áp được,
    thao tác nào không. Mã thoát 2: phải trình OWNER, không tự quyết.
Hash: sha256 trên UTF-8 sau khi chuẩn hóa CRLF thành LF.
"""
import hashlib
import json
import os
import re
import sys


def norm(t):
    return t.replace("\r\n", "\n")


def sha(t):
    return hashlib.sha256(norm(t).encode("utf-8")).hexdigest()


ITEM_RE = re.compile(r"^(\s*)([-*]|\d+\.)(\s+)(.*)$")
SKIP_RE = re.compile(r"^(\||#|>|<!--)")


def split_long_paragraphs(text, rule):
    min_chars, min_sent = rule["min_chars"], rule["min_sentences"]
    splitter = re.compile(rule["sentence_boundary_regex"])
    lines = text.split("\n")
    out, fence, changed = [], False, []
    for idx, line in enumerate(lines):
        if line.startswith("```") or line.startswith("~~~"):
            fence = not fence
            out.append(line)
            continue
        nxt = lines[idx + 1] if idx + 1 < len(lines) else ""
        if fence or len(line) < min_chars or SKIP_RE.match(line) or not line.strip():
            out.append(line)
            continue
        m = ITEM_RE.match(line)
        body = m.group(4) if m else line
        parts = splitter.split(body)
        if len(parts) < min_sent or " ".join(parts) != body:
            out.append(line)
            continue
        if m:
            # mục danh sách: câu đầu giữ trên dòng mục, các câu sau là gạch đầu dòng con
            if nxt.strip() and not ITEM_RE.match(nxt):
                out.append(line)  # dòng sau là phần nối lười của mục: giữ nguyên để không đổi cấu trúc
                continue
            prefix = m.group(1) + m.group(2) + m.group(3)
            indent = " " * len(prefix)
            new = [prefix + parts[0]] + [indent + "- " + p for p in parts[1:]]
            rebuilt = " ".join([new[0][len(prefix):]] + [x[len(indent) + 2:] for x in new[1:]])
        else:
            if nxt.strip():
                out.append(line)
                continue
            new = [parts[0], ""] + ["- " + p for p in parts[1:]]
            rebuilt = " ".join([new[0]] + [x[2:] for x in new[2:]])
        # tự kiểm: chỉ đổi định dạng, không thêm/bớt/đổi chữ
        if rebuilt != body:
            raise SystemExit("SPLIT_SELF_CHECK_FAILED tại dòng %d" % (idx + 1))
        out.extend(new)
        changed.append({"line": idx + 1, "sentences": len(parts)})
    return "\n".join(out), changed


def main(a):
    if len(a) < 4:
        print(__doc__)
        return 1
    base_p, spec_p, out_p = a[1], a[2], a[3]
    with open(base_p, "r", encoding="utf-8", newline="") as fh:
        text = norm(fh.read())
    with open(spec_p, "r", encoding="utf-8") as fh:
        spec = json.load(fh)
    base_ok = sha(text) == spec["base_sha256"]
    print("%s  bản gốc sha256=%s" % ("PASS" if base_ok else "WARN", sha(text)))
    if not base_ok:
        print("WARN  Bản gốc KHÁC bản mà revision %s được viết cho (%s…). Thử áp từng thao tác."
              % (spec["id"], spec["base_sha256"][:16]))
    failed = 0
    for op in spec["ops"]:
        if op["op"] == "replace":
            n = text.count(op["old"])
            if n != 1:
                failed += 1
                print("FAIL  %s (mục %s): chuỗi gốc xuất hiện %d lần, cần đúng 1" % (op["id"], op["section"], n))
                continue
            text = text.replace(op["old"], op["new"], 1)
        elif op["op"] == "split_long_paragraphs":
            text, changed = split_long_paragraphs(text, op)
            print("PASS  %s: tách %d đoạn dài thành câu (chỉ đổi định dạng, đã tự kiểm)" % (op["id"], len(changed)))
        else:
            failed += 1
            print("FAIL  thao tác lạ: %s" % op["op"])
    print("INFO  áp %d/%d thao tác" % (len(spec["ops"]) - failed, len(spec["ops"])))
    # Với thao tác xóa câu lặp: câu bao phủ (covered_by) phải còn trong kết quả, nếu không là mất nội dung.
    cov = [(op["id"], q) for op in spec["ops"] for q in op.get("covered_by", [])]
    lost = [(i, q) for i, q in cov if q not in text]
    for i, q in lost:
        failed += 1
        print("FAIL  %s: câu bao phủ không còn trong kết quả: %r" % (i, q[:90]))
    if cov and not lost:
        print("PASS  %d câu bao phủ của các vế bị xóa vẫn còn nguyên trong kết quả" % len(cov))
    if os.path.exists(out_p):
        print("REFUSED: %s đã tồn tại; không ghi đè" % out_p)
        return 1
    with open(out_p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    got = sha(text)
    if base_ok and not failed and got == spec["result_sha256"]:
        print("REVISION_OK %s: kết quả sha256=%s trùng result_sha256" % (spec["id"], got))
        return 0
    if base_ok:
        print("FAIL  kết quả sha256=%s KHÁC result_sha256=%s" % (got, spec["result_sha256"]))
        return 1
    if failed:
        print("REVISION_PARTIAL %s: %d thao tác không áp được; đã ghi %s (sha256=%s). Trình OWNER danh sách thao tác lỗi "
              "và diff theo mục trước khi dùng." % (spec["id"], failed, out_p, got))
    else:
        print("REVISION_APPLIED_DIFFERENT_BASE %s: mọi thao tác áp được trên bản OWNER đã sửa; đã ghi %s (sha256=%s). "
              "Trình OWNER diff theo mục trước khi dùng." % (spec["id"], out_p, got))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
