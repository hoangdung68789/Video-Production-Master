#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_studio_os.py: kiểm tra toàn vẹn bộ module canonical VIDEO PRODUCTION MASTER.

Chỉ đọc, trừ lệnh `reconstruct --out`. Python 3.8+, chỉ thư viện chuẩn. Hash: sha256 trên byte UTF-8 sau khi
chuẩn hóa CRLF thành LF (để không báo sai khi Windows/git đổi kiểu xuống dòng).

  python3 verify_studio_os.py verify    CANON_DIR [--source BAN_GOC.md]
  python3 verify_studio_os.py reconstruct CANON_DIR --out BAN_GHEP.md
  python3 verify_studio_os.py bootstrap CLAUDE.md --canonical CANON_DIR [--max-lines 150]

verify gồm: (1) hash từng file theo MANIFEST.json; (2) marker VPM:SRC đúng cặp, đúng số dòng; (3) ghép các khối
SRC theo thứ tự dòng nguồn phải phủ kín và trùng sha256 bản gốc; (4) ID nằm trong phạm vi đã đăng ký;
(5) mọi tham chiếu "mục N" / "mục N.M" trỏ tới mục có thật; (6) link nội bộ trỏ tới file có thật.
Mã thoát: 0 = PASS, 1 = FAIL. Sau khi OWNER duyệt sửa nội dung canonical, bước (1) và (3) sẽ báo khác biệt:
đó là dấu hiệu đúng; dựng lại bằng build_modules.py từ bản nguồn đã duyệt để cập nhật MANIFEST.
"""
import hashlib
import json
import os
import re
import sys

SRC_BEGIN = re.compile(r"^<!-- VPM:SRC L(\d+)-L(\d+) -->$")
SRC_END = "<!-- VPM:/SRC -->"
XREF = re.compile(r"[Mm]ục (\d+)(?:\.(\d+))?(?:\s*[–-]\s*(\d+)(?:\.(\d+))?)?")
LINK = re.compile(r"\]\(([^)\s]+\.(?:md|json))\)")


def norm(t):
    return t.replace("\r\n", "\n")


def sha(t):
    return hashlib.sha256(norm(t).encode("utf-8")).hexdigest()


def read(p):
    with open(p, "r", encoding="utf-8", newline="") as fh:
        return norm(fh.read())


class Report(object):
    def __init__(self):
        self.fails, self.warns, self.oks = [], [], []

    def ok(self, m):
        self.oks.append(m)
        print("PASS  " + m)

    def fail(self, m):
        self.fails.append(m)
        print("FAIL  " + m)

    def warn(self, m):
        self.warns.append(m)
        print("WARN  " + m)

    def done(self):
        print("\nKẾT QUẢ: %s (pass=%d, fail=%d, warn=%d)" % ("PASS" if not self.fails else "FAIL", len(self.oks),
                                                             len(self.fails), len(self.warns)))
        return 0 if not self.fails else 1


def load_manifest(d, rep):
    mp = os.path.join(d, "MANIFEST.json")
    if not os.path.exists(mp):
        rep.fail("Không thấy MANIFEST.json trong %s" % d)
        return None
    return json.loads(read(mp))


def parse_segments(path, text, rep):
    segs, cur, buf = [], None, []
    for i, line in enumerate(text.split("\n"), start=1):
        m = SRC_BEGIN.match(line)
        if m:
            if cur is not None:
                rep.fail("%s:%d mở VPM:SRC khi khối trước chưa đóng" % (path, i))
            cur, buf = (int(m.group(1)), int(m.group(2))), []
            continue
        if line == SRC_END:
            if cur is None:
                rep.fail("%s:%d đóng VPM:SRC không có khối mở" % (path, i))
                continue
            want = cur[1] - cur[0] + 1
            if len(buf) != want:
                rep.fail("%s khối L%d-L%d có %d dòng, cần %d" % (path, cur[0], cur[1], len(buf), want))
            segs.append({"module": path, "start": cur[0], "end": cur[1], "text": "".join(l + "\n" for l in buf)})
            cur = None
            continue
        if cur is not None:
            buf.append(line)
    if cur is not None:
        rep.fail("%s khối L%d-L%d không đóng" % (path, cur[0], cur[1]))
    return segs


def collect(d, man, rep):
    texts, segs = {}, []
    for f in man["files"]:
        p = os.path.join(d, f["path"])
        if not os.path.exists(p):
            rep.fail("Thiếu file %s" % f["path"])
            continue
        t = read(p)
        texts[f["path"]] = t
        if sha(t) != f["sha256"]:
            rep.fail("Hash khác MANIFEST: %s (file đã bị sửa sau khi dựng)" % f["path"])
        if f["path"].endswith(".md"):
            segs.extend(parse_segments(f["path"], t, rep))
    return texts, segs


def reconstruct_text(segs, man, rep):
    segs = sorted(segs, key=lambda s: s["start"])
    expect = 1
    for s in segs:
        if s["start"] != expect:
            rep.fail("Khối nguồn không liền mạch: cần bắt đầu L%d, gặp L%d (%s)" % (expect, s["start"], s["module"]))
            return None
        expect = s["end"] + 1
    if expect != man["source"]["lines"] + 1:
        rep.fail("Khối nguồn chỉ phủ tới L%d / %d" % (expect - 1, man["source"]["lines"]))
        return None
    want = [(x["module"], x["start"], x["end"]) for x in man["segments"]]
    got = [(x["module"], x["start"], x["end"]) for x in segs]
    if want != got:
        rep.fail("Vị trí khối nguồn khác MANIFEST")
    return "".join(s["text"] for s in segs)


def cmd_verify(d, source):
    rep = Report()
    man = load_manifest(d, rep)
    if man is None:
        return rep.done()
    texts, segs = collect(d, man, rep)
    if not rep.fails:
        rep.ok("Hash %d file khớp MANIFEST" % len(man["files"]))
    full = reconstruct_text(segs, man, rep)
    if full is not None:
        if sha(full) == man["source"]["sha256"]:
            rep.ok("Ghép %d khối nguồn = bản gốc (sha256 %s…, %d dòng): không mất, không thừa, không đổi chữ nào"
                   % (len(segs), man["source"]["sha256"][:16], man["source"]["lines"]))
        else:
            rep.fail("Ghép các khối nguồn KHÔNG trùng sha256 bản gốc trong MANIFEST")
    if source:
        st = read(source)
        if sha(st) == man["source"]["sha256"]:
            rep.ok("File nguồn %s trùng bản gốc dùng để dựng module" % os.path.basename(source))
        else:
            rep.fail("File nguồn %s KHÁC bản dùng để dựng module (OWNER có thể đã sửa). Dựng lại bằng "
                     "build_modules.py từ bản này, trình diff theo mục và chờ OWNER duyệt." % source)
    # ID ranges
    bad = []
    for fam in man.get("id_families", []):
        r = re.compile(fam["regex"])
        for p, t in texts.items():
            for x in r.findall(t):
                for n in str(x).split("/"):
                    if not (fam["min"] <= int(n) <= fam["max"]):
                        bad.append("%s%s trong %s" % (fam["prefix"], n, p))
    if bad:
        rep.fail("ID ngoài phạm vi đăng ký: " + ", ".join(sorted(set(bad))[:20]))
    else:
        rep.ok("Mọi ID nằm trong phạm vi của %d họ ID đã đăng ký" % len(man.get("id_families", [])))
    # xrefs
    secs = set(int(x) for x in man["source"]["sections"])
    subs = set(man["source"].get("subsections", []))
    missing = set()
    for p, t in texts.items():
        for m in XREF.finditer(t):
            for a, b in ((m.group(1), m.group(2)), (m.group(3), m.group(4))):
                if a is None:
                    continue
                if int(a) not in secs:
                    missing.add("mục %s (%s)" % (a, p))
                elif b is not None and "%s.%s" % (a, b) not in subs:
                    missing.add("mục %s.%s (%s)" % (a, b, p))
    if missing:
        rep.warn("Tham chiếu tới mục không có tiêu đề tương ứng (kiểm tra ngữ cảnh, có thể là số khác): "
                 + "; ".join(sorted(missing)))
    else:
        rep.ok("Mọi tham chiếu \"mục N\" / \"mục N.M\" trỏ tới mục có thật")
    # links
    broken = []
    for p, t in texts.items():
        for m in LINK.finditer(t):
            target = os.path.normpath(os.path.join(d, os.path.dirname(p), m.group(1)))
            if not os.path.exists(target):
                broken.append("%s → %s" % (p, m.group(1)))
    if broken:
        rep.fail("Link nội bộ hỏng: " + "; ".join(broken))
    else:
        rep.ok("Link nội bộ giữa các module đều tồn tại")
    return rep.done()


def cmd_reconstruct(d, out):
    rep = Report()
    man = load_manifest(d, rep)
    if man is None:
        return rep.done()
    _texts, segs = collect(d, man, rep)
    full = reconstruct_text(segs, man, rep)
    if full is None:
        return rep.done()
    if os.path.exists(out):
        rep.fail("Từ chối ghi đè %s" % out)
        return rep.done()
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(full)
    if sha(full) == man["source"]["sha256"]:
        rep.ok("Đã ghi %s; sha256 trùng bản gốc" % out)
    else:
        rep.fail("Đã ghi %s nhưng sha256 KHÁC bản gốc" % out)
    return rep.done()


def cmd_bootstrap(cl, canon, max_lines):
    rep = Report()
    if not os.path.exists(cl):
        rep.fail("Không thấy %s" % cl)
        return rep.done()
    t = read(cl)
    n = t.count("\n")
    if "{{" in t:
        rep.fail("CLAUDE.md còn placeholder {{...}} chưa thay")
    if n > max_lines:
        rep.fail("CLAUDE.md dài %d dòng > %d (mục 7: entrypoint phải ngắn)" % (n, max_lines))
    else:
        rep.ok("CLAUDE.md %d dòng (≤ %d)" % (n, max_lines))
    imports = [l[1:].strip() for l in t.split("\n") if l.startswith("@")]
    core = [i for i in imports if i.replace("\\", "/").endswith("01_CORE.md")]
    if not core:
        rep.fail("CLAUDE.md không import 01_CORE.md bằng dòng @đường_dẫn")
    for i in imports:
        p = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(cl)), i))
        if not os.path.exists(p):
            rep.fail("Import không tồn tại: @%s" % i)
        elif i not in core:
            rep.warn("CLAUDE.md import thêm @%s: kiểm tra có cần nạp mỗi phiên không (mục 7, 17)" % i)
    if core:
        p = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(cl)), core[0]))
        if os.path.exists(p) and os.path.normpath(os.path.dirname(p)) != os.path.normpath(os.path.abspath(canon)):
            rep.fail("@%s không nằm trong thư mục canonical %s" % (core[0], canon))
        elif os.path.exists(p):
            rep.ok("CLAUDE.md import đúng 01_CORE.md trong thư mục canonical")
    if " " in "".join(core):
        rep.warn("Đường dẫn import có khoảng trắng: xác nhận bằng /memory rằng 01_CORE.md thật sự được nạp")
    return rep.done()


def main(a):
    if len(a) < 3 or a[1] not in ("verify", "reconstruct", "bootstrap"):
        print(__doc__)
        return 1

    def opt(name, default=None):
        return a[a.index(name) + 1] if name in a and a.index(name) + 1 < len(a) else default

    if a[1] == "verify":
        return cmd_verify(a[2], opt("--source"))
    if a[1] == "reconstruct":
        out = opt("--out")
        if not out:
            print("Cần --out")
            return 1
        return cmd_reconstruct(a[2], out)
    canon = opt("--canonical")
    if not canon:
        print("Cần --canonical")
        return 1
    return cmd_bootstrap(a[2], canon, int(opt("--max-lines", "150")))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
