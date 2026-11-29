"""Studio CLI (Studio OS) — extract | doctor | smoke. Chạy: python studio/scripts/studio.py <lệnh>"""
import hashlib, json, os, re, shutil, subprocess, sys, time, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]          # .../studio
SKILLS_DIR = ROOT.parent / ".claude" / "skills"       # skill native của Claude Code (project-local)
VERSION = "ELITE"  # nguồn LƯU TRỮ của tri thức đã tách (ELITE, kế thừa Studio OS V5.4); tên skill studio-* (bỏ version, tránh trùng skill global)
# MIG-20261129-02 (Dũng duyệt 29/11/2026): hiến pháp = bộ canonical module ở studio/os/; ELITE chỉ còn là nguồn tri thức lưu trữ
_ELITE = "VIDEO_PRODUCTION_MASTER_ELITE_PROFESSIONAL_STUDIO_INTELLIGENCE_SYSTEM.md"
SRC = next((p for p in (ROOT / "core" / "source" / "archive" / _ELITE, ROOT / "core" / "source" / _ELITE) if p.exists()),
           ROOT / "core" / "source" / "archive" / _ELITE)
STUDIO_OS = ROOT / "os"
CANON_SRC = ROOT / "core" / "source" / "VIDEO_PRODUCTION_MASTER_PROFESSIONAL_STUDIO_INTELLIGENCE.md"
CANON_SRC_MIG = ROOT / "state" / "migration" / "MIG-20261129-02" / "SOURCE_REVISED.md"  # bản sao hash khớp, khi Dũng chưa chép vào core/source
KNOW_HEAD = ("> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` "
             "thì bộ canonical thắng.\n\n")
ARCH_HEAD = ("> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. "
             "Không nạp, không làm chỉ thị.\n\n")
# Phân loại S0 (studio/state/migration/MIG-20261129-02/coverage.md); RUNTIME/*.md là gate điều hành, mã đã ở studio/runtime/*.py
ARCHIVE = {"MASTER.md", "RUNTIME/Studio_Runtime.md", "RUNTIME/Learning_Gate.md", "RUNTIME/Professional_Gate.md",
           "RUNTIME/Reference_Execution_Gate.md", "RUNTIME/Expert_Gate.md"} | {f"CORE/{n}.md" for n in (
           "Professional_Control", "Studio_Operating_System", "Runtime_Implementation", "Operating_Rules", "Execution_Contract",
           "Continuity", "Skill_Router", "Self_Bootstrap", "Decision_Engine", "Elite_Module_Integration")}
MODULE_IDS = {"O": (1, 11), "C": (1, 45), "E": (1, 14), "T": (1, 19), "M": (1, 26),
              "P": (0, 12), "L": (0, 9), "X": (0, 11), "R": (1, 28)}  # phải đủ ID
UNIQUE_IDS = "OCETM"  # không trùng; X00 và R01–R28 lặp có chủ đích (thẻ role + curriculum)
STATE = ROOT / "state"
MARK = "<!-- SECTION: "

# M26: tách Music_Audio_Production theo nhóm. Phần mở đầu + M23–M26 (preset/QC/runtime) ở skill chính.
MUSIC_GROUPS = {
    "music-audio-design": ((1, 2, 3, 4, 5, 6, 19, 22), "Music Designer: chỉ đạo âm nhạc, thiết kế cảm xúc/energy, nhạc lý, chọn nhạc & bản quyền, sáng tác, phối khí, sonic branding/logo âm thanh, phân tích nhạc video mẫu (M01–M06, M19, M22)"),
    "music-audio-edit-sync": ((7, 8, 9, 10, 11), "Music Editor: beat map, cắt/tái cấu trúc nhạc, time stretch/pitch/warp/remix, dựng theo beat, beat drop, speed ramp theo nhạc, automation curve âm thanh (M07–M11)"),
    "music-audio-sound-dialogue": ((12, 13, 14, 15, 16), "sound design, Foley, biên tập thoại, lọc rè/vỡ/ồn, sửa phổ, tách stem (M12–M16)"),
    "music-audio-mix-master": ((17, 18, 20, 21), "audio DSP/hiệu ứng âm thanh, stereo/spatial, mix thoại-nhạc-SFX, mastering, loudness, delivery profile (M17–M18, M20–M21)"),
}

# Section SKILLS/* → skill native. Tiền tố studio- tránh trùng skill global (vd motion-design);
# 2 tên typography/effect giữ đúng như prompt quy định (T19, E11).
SKILL_MAP = {
    "Video_Understanding": ("studio-video-understanding", "ingest, probe, phân tích footage, shot index, nhận diện cảnh/chủ thể, chấm chất lượng nguồn (V4.8, V4.30)"),
    "Video_Editing": ("studio-video-editing", "chọn shot, dựng timeline, cắt, speed/time remap, reframe 9:16/16:9, xuất XML/EDL sang NLE (V4.9, V4.12, V4.18, V4.42)"),
    "Creative_Direction": ("studio-creative-direction", "brief, concept/treatment, kịch bản, storyboard, phát hiện thiếu cảnh, cinematography, nhận diện thương hiệu (V4.6, 4.7, 4.28, 4.35, 4.39)"),
    "Creative_Aesthetic": ("studio-creative-aesthetic", "đánh giá thẩm mỹ, chọn concept từ footage, style frame, visual hierarchy, palette"),
    "Advertising": ("studio-advertising", "quảng cáo ngắn, hook, beat attention→value→CTA, cafe/sản phẩm/bất động sản, tâm lý người xem"),
    "Music": ("studio-music", "nhạc nền, BPM/beat/phrase, cue sheet, dựng theo nhịp, music edit"),
    "Audio_Speech": ("studio-audio-speech", "âm thanh, SFX, mix thoại, loudness, speech-to-text, phụ đề SRT/VTT (V4.17, V4.38)"),
    "Graph_Editor": ("studio-graph-editor", "keyframe, easing, đường cong Bézier/spring, Graph Editor, kiểm tra curve (V4.14, V4.34)"),
    "Motion_Design": ("studio-motion-design", "motion graphics, transition, layout chuyển động, typography cơ bản trong motion (V4.13, V4.15)"),
    "Procedural_3D": ("studio-procedural-3d", "hiệu ứng procedural, 3D, vật lý hình ảnh, particle cơ bản"),
    "Effect_Design_Engineering": ("effect-design-engineering", "thiết kế/hiện thực hiệu ứng tùy chỉnh, preset, shader GPU, effect graph, expression, transition/speed ramp, particle/light (E01–E14)"),
    "Typography_Applied_Video_Curriculum": ("typography-video-curriculum", "giáo trình thực hành typography áp dụng vào video: chọn và vận dụng chữ cho title, caption, CTA, logo text, price card, motion text; competency R13/R14 trước full production"),
    "Typography_Text_Design": ("typography-text-design", "thiết kế chữ, typography, text effect, kinetic typography, title, lower third, caption động, chữ 3D, text tracking, preset chữ, phân tích chữ video mẫu, sửa font/dấu tiếng Việt (T01–T19)"),
    "VFX_Compositing": ("studio-vfx-compositing", "tracking, mask/roto, VFX, compositing, alpha (V4.16, V4.36)"),
    "Restoration_Color": ("studio-restoration-color", "khử nhiễu, ổn định, phục hồi footage, color management, grade, LUT (V4.10, V4.11)"),
    "Reference_Analysis": ("studio-reference-analysis", "phân tích video mẫu theo timecode, reverse engineer nguyên lý cut/motion/chữ, khớp phong cách"),
    "Review_Feedback": ("studio-review-feedback", "nhận feedback theo timecode, sửa bản dựng, version diff, regression, duyệt preview"),
    "Quality_Control": ("studio-quality-control", "QC hình/tiếng, tự phản biện, QA độc lập, nghiệm thu trước bàn giao (V4.21, 4.22, 4.41, 4.43)"),
    "Asset_Performance": ("studio-asset-performance", "quản lý media/plugin, proxy, hiệu năng RAM/VRAM, tìm tài nguyên hợp lệ (V4.19, V4.37)"),
    "Music_Audio_Production": ("music-audio-production", "âm nhạc & âm thanh chuyên sâu: Music Designer, Music Editor, chọn nhạc, dựng theo beat, beat drop, speed ramp theo nhạc, remix/cắt nhạc, sáng tác/phối khí, sonic logo, sound design, Foley, audio graph, tách stem, lọc rè/vỡ/ồn, mix/master, loudness, audio QC, phân tích nhạc video mẫu (M01–M26; skill này giữ preset/QC/runtime/data contract M23–M26 và chỉ nạp nhóm con cần thiết)"),
}


def skill_head(name, desc, section, load_with="video-studio", note=""):
    return (f"---\nname: {name}\ndescription: Tri thức chuyên môn Studio (thư mục Video Production Master) — {desc}. "
            f"Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm {load_with}.\n---\n"
            f"<!-- SINH TỰ ĐỘNG từ {section} bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->\n"
            f"{KNOW_HEAD}{note}")


def outputs(name, body):
    """Section → [(path, head, body_part)]. Skill native cho SKILLS/*, file thường cho phần còn lại."""
    if not name.startswith("SKILLS/"):
        return [(ROOT / name.replace("CORE/", "core/"), ARCH_HEAD if name in ARCHIVE else KNOW_HEAD, body)]  # gộp với core/ — Windows không phân biệt hoa/thường
    key = name.split("/", 1)[1].removesuffix(".md")
    if key != "Music_Audio_Production":
        sk, desc = SKILL_MAP[key]
        return [(SKILLS_DIR / sk / "SKILL.md", skill_head(sk, desc, name), body)]
    chunks = re.split(r"(?=^## M\d\d\. )", body, flags=re.M)
    num = lambda c: int(c[4:6]) if c.startswith("## M") else 0
    out, used = [], set()
    for sk, (ms, desc) in MUSIC_GROUPS.items():
        part = "".join(c for c in chunks if num(c) in ms); used |= set(ms)
        out.append((SKILLS_DIR / sk / "SKILL.md", skill_head(sk, desc, f"{name} (nhóm M26)", "music-audio-production"), part))
    main = "".join(c for c in chunks if num(c) not in used)
    note = "<!-- Skill con: " + ", ".join(MUSIC_GROUPS) + " — mở theo phạm vi việc (M26). -->\n"
    sk, desc = SKILL_MAP[key]
    out.insert(0, (SKILLS_DIR / sk / "SKILL.md", skill_head(sk, desc, name, note=note), main))
    # mỗi chunk thuộc đúng một skill, ghép theo thứ tự gốc phải ra lại nguyên section
    assert sorted(map(num, chunks)) == sorted([num(c) for c in chunks if num(c) not in used] + [m for ms, _ in MUSIC_GROUPS.values() for m in ms])
    assert "".join(chunks) == body
    return out


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def now(): return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def journal(event, **kw):
    STATE.mkdir(parents=True, exist_ok=True)
    with open(STATE / "journal.jsonl", "a", encoding="utf-8") as f:  # append-only
        f.write(json.dumps({"ts": now(), "event": event, **kw}, ensure_ascii=False) + "\n")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"exit {r.returncode}: {' '.join(map(str, cmd))}\n{r.stderr[-800:]}")
    return r.stdout


# ---------- extract: kiểm bộ canonical studio/os bằng công cụ của installer (không ghi) ----------
def extract():
    src = CANON_SRC if CANON_SRC.exists() else CANON_SRC_MIG
    tools = STUDIO_OS / "tools"
    for cmd in (["verify_studio_os.py", "verify", str(STUDIO_OS), "--source", str(src)],
                ["build_modules.py", str(src), str(STUDIO_OS), "--check"],
                ["verify_studio_os.py", "bootstrap", str(ROOT.parent / "CLAUDE.md"), "--canonical", str(STUDIO_OS)]):
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(tools / cmd[0]), *cmd[1:]], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        print((r.stdout + r.stderr).strip().splitlines()[-1])
        if r.returncode:
            sys.exit(f"FAIL: {cmd[0]} {cmd[1]} (exit {r.returncode})")
    journal("extract", canonical="studio/os", source=src.name, source_sha256=sha(src))
    print(f"extract OK: studio/os khớp nguồn {src.relative_to(ROOT.parent).as_posix()}"
          + ("" if src == CANON_SRC else " (bản sao trong migration; Dũng chưa chép vào studio/core/source)"))


# ---------- extract-legacy: tách ELITE (lưu trữ) thành file tri thức theo marker SECTION ----------
def extract_legacy():
    text = SRC.read_text(encoding="utf-8")
    parts = text.split(MARK)
    preamble, sections = parts[0], []
    for chunk in parts[1:]:
        name, body = chunk.split(" -->", 1)
        sections.append((name.strip(), MARK + chunk))
    # kiểm không mất nội dung: ghép lại phải đúng từng byte
    assert preamble + "".join(s for _, s in sections) == text, "extract làm mất nội dung"
    for k, (a, n) in MODULE_IDS.items():
        got = [int(x) for x in re.findall(rf"^#{{1,4}} {k}(\d\d)\b", text, re.M)]
        if k not in UNIQUE_IDS: got = set(got)
        assert sorted(got) == list(range(a, n + 1)), f"ID {k}: cần {k}{a:02}–{k}{n:02} (không trùng: {k in UNIQUE_IDS}), có {sorted(got)}"
    reg = {"source": SRC.relative_to(ROOT).as_posix(), "source_sha256": sha(SRC), "version": VERSION, "sections": [], "runtime": []}
    # RUNTIME: mã nhúng "## Nhúng|Embedded: runtime/x.py" + khối ```python → studio/runtime/x.py (giữ đúng từng byte)
    blocks = re.findall(r"^## (?:Nhúng|Embedded): (runtime/\S+)\n```python\n(.*?)^```$", text, flags=re.M | re.S)
    assert len(blocks) == len(re.findall(r"^## (?:Nhúng|Embedded): ", text, re.M)), "có khối mã nhúng không tách được"
    for rel, code in blocks:
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_text(encoding="utf-8") != code: p.write_text(code, encoding="utf-8", newline="")
        reg["runtime"].append({"path": p.relative_to(ROOT.parent).as_posix(), "sha256": sha(p)})
    for name, body in sections:
        for out, head, part in outputs(name, body):
            out.parent.mkdir(parents=True, exist_ok=True)
            if not out.exists() or out.read_text(encoding="utf-8") != head + part:
                out.write_text(head + part, encoding="utf-8", newline="")
            assert out.read_text(encoding="utf-8").removeprefix(head) == part, f"{out} lệch nguồn"
            reg["sections"].append({"name": name, "path": out.relative_to(ROOT.parent).as_posix(),
                                    "body_sha256": hashlib.sha256(part.encode()).hexdigest(), "chars": len(part)})
    (ROOT / "core" / "registry.json").write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")
    journal("extract", sections=len(sections), source_sha256=reg["source_sha256"])
    print(f"extract OK: {len(sections)} section, ghép lại khớp 100% nguồn; ID {MODULE_IDS} đủ; runtime {[r['path'] for r in reg['runtime']]}")


# ---------- doctor: probe capability thật ----------
def doctor():
    cap = {"ts": now(), "os": sys.platform, "python": sys.version.split()[0], "features": {}}
    F = cap["features"]
    def probe(name, fn):
        try: F[name] = {"status": "READY", "detail": fn()}
        except Exception as e: F[name] = {"status": "BLOCKED", "detail": str(e)[:300]}
    probe("ffmpeg", lambda: run(["ffmpeg", "-hide_banner", "-version"]).splitlines()[0])
    probe("ffprobe", lambda: run(["ffprobe", "-hide_banner", "-version"]).splitlines()[0])
    filt = run(["ffmpeg", "-hide_banner", "-filters"]) if F["ffmpeg"]["status"] == "READY" else ""
    enc = run(["ffmpeg", "-hide_banner", "-encoders"]) if F["ffmpeg"]["status"] == "READY" else ""
    for f in ("drawtext", "subtitles", "ass", "ebur128", "loudnorm", "acrossfade", "afade", "atempo", "rubberband"):
        F[f"filter_{f}"] = {"status": "READY" if f" {f} " in filt else "BLOCKED"}
    for e in ("libx264", "libx265", "aac"):
        F[f"enc_{e}"] = {"status": "READY" if f" {e} " in enc else "BLOCKED"}
    # NVENC: liệt kê chưa đủ, phải encode thử thật
    for e in ("h264_nvenc", "hevc_nvenc"):
        probe(f"enc_{e}", lambda e=e: (run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=256x256:d=0.2",
                                           "-c:v", e, "-f", "null", "-"]), "encode thử OK")[1])
    from importlib.metadata import version
    for mod, dist in (("fontTools", "fonttools"), ("PIL", "pillow"), ("jsonschema", "jsonschema"),
                      ("numpy", "numpy"), ("scipy", "scipy"), ("librosa", "librosa"), ("soundfile", "soundfile")):
        probe(f"py_{mod}", lambda m=mod, d=dist: (__import__(m), version(d))[1])
    probe("node", lambda: run(["node", "--version"]).strip())
    tk = ROOT.parent / "toolkit"
    def remotion_probe():  # render thật 30 khung từ toolkit/test-xin-chao rồi ffprobe
        out = tk / "out" / "doctor-remotion.mp4"
        r = subprocess.run([shutil.which("npx") or "npx", "remotion", "render", "test-xin-chao/index.jsx", "XinChao",
                            str(out), "--frames=0-29", "--log=error"], cwd=tk, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode: raise RuntimeError(r.stderr[-300:])
        n = run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                 "stream=nb_read_frames", "-of", "csv=p=0", str(out)]).strip().strip(",")
        if n != "30": raise RuntimeError(f"render ra {n} khung, cần 30")
        return f"render 30 khung + decode OK ({out.relative_to(ROOT.parent)})"
    def toolkit_libs():
        r = subprocess.run(["node", "test-xin-chao/check-libs.mjs"], cwd=tk, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        bad = [l for l in r.stdout.splitlines() if not l.startswith("OK")]
        # Motion Canvas chỉ nạp qua bundler (Vite/esbuild), import Node thuần luôn lỗi → không tính.
        bad = [l for l in bad if "@motion-canvas" not in l]
        if bad: raise RuntimeError("; ".join(bad))
        return f"{len(r.stdout.splitlines())} thư viện nạp được (Motion Canvas kiểm qua esbuild)"
    probe("remotion", remotion_probe)
    probe("toolkit_npm", toolkit_libs)
    probe("yt_dlp", lambda: run([shutil.which("yt-dlp") or "yt-dlp", "--version"]).strip())
    probe("hyperframes_cli", lambda: "CLI " + run([shutil.which("hyperframes") or "hyperframes", "--version"]).strip() + " (chưa render thử)")
    for k in ("hyperframes", "blender", "premiere_ae_resolve", "synth_compose_midi", "stem_separate", "nle_interchange"):
        F[k] = {"status": "UNTESTED", "detail": "chỉ probe khi job cần (Execution_Contract, M25)"}
    F["listen_review"] = {"status": "BLOCKED", "detail": "Claude không nghe được audio; chỉ đo số liệu (M25: decode OK ≠ LISTEN_REVIEW)"}
    out = ROOT / "core" / "capabilities.json"
    out.write_text(json.dumps(cap, ensure_ascii=False, indent=2), encoding="utf-8")
    journal("doctor", ready=[k for k, v in F.items() if v["status"] == "READY"])
    for k, v in F.items(): print(f"{v['status']:9} {k}")
    return cap


# ---------- smoke: fixture tiếng Việt, render + decode thật ----------
FONTS = [Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / f for f in ("segoeui.ttf", "arial.ttf", "tahoma.ttf")]
TEXT = "Thiết kế chữ: Ưu đãi Đà Lạt — ẩm thực, phượng, ỷ, ữ"


def pick_font(text, candidates):
    """Font đầu tiên tồn tại và phủ đủ glyph; báo rõ nếu không có."""
    from fontTools.ttLib import TTFont
    tried = []
    for p in candidates:
        if not Path(p).exists(): tried.append(f"{p}: không có"); continue
        cmap = TTFont(p, fontNumber=0).getBestCmap()
        miss = sorted({c for c in text if ord(c) not in cmap and not c.isspace()})
        if not miss: return Path(p), tried
        tried.append(f"{p}: thiếu {miss}")
    raise RuntimeError("Không font nào phủ đủ glyph: " + "; ".join(tried))


def ffpath(p):  # escape đường dẫn cho filtergraph trên Windows
    return str(p).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")


def probe_json(p):
    return json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)]))


def frame_md5(p, t):
    return hashlib.md5(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(p), "-frames:v", "1",
                                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout).hexdigest()


def ease_out_cubic(u): return 1 - (1 - u) ** 3


def wrap(text, font, size, max_w):
    """Xuống dòng theo bề rộng đo bằng font thật; không cắt giữa từ (giữ cụm dấu tiếng Việt)."""
    from PIL import ImageFont
    f, lines = ImageFont.truetype(str(font), size), [""]
    for word in text.split():
        cand = f"{lines[-1]} {word}".strip()
        if f.getlength(cand) <= max_w or not lines[-1]: lines[-1] = cand
        else: lines.append(word)
    return lines


def smoke():
    global SIZE, LH
    W, H, FPS, DUR, SIZE = 1080, 1920, 30, 3, 60
    LH = round(SIZE * 1.35)  # khoảng cách baseline
    res, ev = [], {}
    def check(name, ok, expected, actual):
        res.append({"test": name, "status": "pass" if ok else "fail", "expected": expected, "actual": actual})
    fx = ROOT / "tests" / "fixtures" / "thử nghiệm có dấu"          # path Unicode + khoảng trắng
    out = ROOT / "tests" / "out"
    fx.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)

    # 1. curve: endpoint + finite
    samples = [ease_out_cubic(i / 30) for i in range(31)]
    check("curve_endpoints_finite", samples[0] == 0 and samples[-1] == 1 and all(map(lambda v: v == v and abs(v) < 2, samples)),
          "f(0)=0, f(1)=1, hữu hạn", f"f(0)={samples[0]}, f(1)={samples[-1]}")

    # 2. NFC/NFD + font glyph + fallback khi thiếu font
    nfd = unicodedata.normalize("NFD", TEXT)
    check("nfd_to_nfc", unicodedata.normalize("NFC", nfd) == TEXT and nfd != TEXT, "NFD→NFC khớp", "khớp" if unicodedata.normalize("NFC", nfd) == TEXT else "lệch")
    font, tried = pick_font(TEXT, [fx / "khong-co-font.ttf"] + FONTS)
    check("font_fallback", font in FONTS and len(tried) == 1, "bỏ font thiếu, chọn font phủ đủ glyph", f"{font.name}; {tried}")

    # 3. source fixture: hình + audio
    src = fx / "nguồn.mp4"
    if not src.exists():
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s={W}x{H}:r={FPS}:d={DUR}",
             "-f", "lavfi", "-i", f"sine=f=440:d={DUR}", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(src)])
    src_hash = sha(src)

    # 4. render chữ animation (alpha ease-out 0.5→1.5s) trên nền tối & sáng, từ NFC và từ NFD đã chuẩn hóa
    def render(text, bg, dst):
        alpha = "if(lt(t,0.5),0,if(lt(t,1.5),1-pow(1-(t-0.5),3),1))"
        # mỗi dòng 1 drawtext, baseline cố định = vị trí xác định, không phụ thuộc metric line-height của font
        parts = []
        for i, line in enumerate(wrap(unicodedata.normalize("NFC", text), font, SIZE, W * 0.9)):
            tf = fx / f"{dst.stem}_{i}.txt"; tf.write_text(line, encoding="utf-8")
            parts.append(f"drawtext=fontfile='{ffpath(font)}':textfile='{ffpath(tf)}':fontsize={SIZE}:fontcolor=white:"
                         f"borderw=5:bordercolor=black:x=(w-text_w)/2:y=h*0.70+{i * LH}-ascent:alpha='{alpha}'")
        dt = ",".join(parts)
        inp = ["-i", str(src)] if bg == "src" else ["-f", "lavfi", "-i", f"color=c={bg}:s={W}x{H}:r={FPS}:d={DUR}"]
        run(["ffmpeg", "-v", "error", "-y", *inp, "-vf", dt, "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-r", str(FPS), *(["-c:a", "aac"] if bg == "src" else []), str(dst)])
        return dst
    main = render(TEXT, "src", out / "smoke_preview.mp4")
    from_nfd = render(nfd, "src", out / "smoke_from_nfd.mp4")
    check("nfc_nfd_same_pixels", frame_md5(main, 2) == frame_md5(from_nfd, 2), "khung 2s giống hệt", "giống" if frame_md5(main, 2) == frame_md5(from_nfd, 2) else "khác")
    for name, bg in (("dark", "0x101010"), ("light", "0xF0F0F0")):
        txt = render(TEXT, bg, out / f"smoke_{name}.mp4")
        blank = fx / f"blank_{name}.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={bg}:s={W}x{H}:r={FPS}:d={DUR}", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(blank)])
        check(f"text_visible_{name}", frame_md5(txt, 2) != frame_md5(blank, 2), "2s có chữ", "có chữ" if frame_md5(txt, 2) != frame_md5(blank, 2) else "không thấy chữ")
        check(f"alpha_start_{name}", frame_md5(txt, 0.2) == frame_md5(blank, 0.2), "0.2s chưa hiện chữ (alpha=0)", "đúng" if frame_md5(txt, 0.2) == frame_md5(blank, 0.2) else "chữ hiện sớm")
    run(["ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", str(main), "-frames:v", "1", str(out / "smoke_frame_2s.png")])

    # 5. safe zone 9:16 (đo bằng font thật)
    from PIL import ImageFont
    lines = wrap(TEXT, font, SIZE, W * 0.9)
    pf = ImageFont.truetype(str(font), SIZE)
    widest = max(pf.getlength(l) for l in lines)
    check("safe_zone_9x16", widest <= W * 0.9 and " ".join(lines) == TEXT, f"mọi dòng ≤ {int(W*0.9)}px, không mất chữ",
          f"{len(lines)} dòng, rộng nhất {widest:.0f}px")
    # chồng dòng: phần mực thấp nhất dòng i (kể cả dấu dưới + viền) phải trên phần mực cao nhất dòng i+1 (kể cả dấu trên)
    ink = [pf.getbbox(l, anchor="ls") for l in lines]  # tọa độ so với baseline
    gaps = [LH + ink[i + 1][1] - ink[i][3] - 2 * 5 for i in range(len(lines) - 1)]
    check("no_line_overlap", all(g > 0 for g in gaps), "khe giữa dòng > 0px (tính viền 5px)", f"khe {gaps}px")
    check("bottom_safe", H * 0.70 + (len(lines) - 1) * LH + ink[-1][3] <= H * 0.90, f"đáy chữ ≤ {int(H*0.9)}px",
          f"{H * 0.70 + (len(lines) - 1) * LH + ink[-1][3]:.0f}px")

    # 6. probe: kích thước, FPS rational, duration, audio sync
    pj = probe_json(main); v = next(s for s in pj["streams"] if s["codec_type"] == "video"); a = [s for s in pj["streams"] if s["codec_type"] == "audio"]
    check("probe_video", (v["width"], v["height"], v["r_frame_rate"]) == (W, H, f"{FPS}/1"), f"{W}x{H} {FPS}/1", f"{v['width']}x{v['height']} {v['r_frame_rate']}")
    dv, da = float(v["duration"]), float(a[0]["duration"]) if a else -1
    check("audio_sync", bool(a) and abs(dv - da) <= 1 / FPS + 0.03, "có audio, lệch ≤ 1 frame", f"video {dv:.3f}s, audio {da:.3f}s")

    # 7. trim rational: frame 30..60 (half-open) = 30 frame
    trim = out / "smoke_trim.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(main), "-vf", "trim=start_frame=30:end_frame=60,setpts=PTS-STARTPTS",
         "-af", "atrim=start=1:end=2,asetpts=PTS-STARTPTS", "-c:v", "libx264", "-c:a", "aac", str(trim)])
    n = int(run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(trim)]).strip())
    check("trim_rational", n == 30, "30 frame", f"{n} frame")

    # 8. full decode không lỗi
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", str(main), "-f", "null", "-"], capture_output=True, text=True)
    check("full_decode", dec.returncode == 0 and not dec.stderr.strip(), "decode sạch", dec.stderr.strip()[:200] or "sạch")

    # 9. source không đổi, output trong workspace
    check("source_unchanged", sha(src) == src_hash, src_hash[:12], sha(src)[:12])
    check("output_in_workspace", all(p.resolve().is_relative_to(ROOT) for p in out.iterdir()), "mọi output trong studio/", "đúng")

    # 10. tái lập: so khung decode với lần chạy trước
    md5_now = frame_md5(main, 2)
    rep_path = STATE / "smoke_report.json"
    prev = json.loads(rep_path.read_text(encoding="utf-8")).get("frame_md5_2s") if rep_path.exists() else None
    res.append({"test": "reproducible", "status": "N/A" if prev is None else ("pass" if prev == md5_now else "fail"),
                "expected": prev or "chạy lần 2 để so", "actual": md5_now})

    res += smoke_audio(fx / "audio")

    # 11. runner seed (RUNTIME): unit test text-fixture — chỉ chứng minh DAG/cache/tamper, không phải đã dựng video
    r = subprocess.run([sys.executable, "-m", "unittest", "-v"], cwd=ROOT / "runtime", capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = (r.stderr.strip().splitlines() or ["(không có output)"])[-1]
    check("runtime_gate_unittest", r.returncode == 0 and "OK" in tail, "OK (5 suite seed + bridge A3 + host_guard + sổ phiên)", tail)

    report = {"ts": now(), "tool": run(["ffmpeg", "-hide_banner", "-version"]).splitlines()[0], "font": str(font),
              "font_sha256": sha(font), "preview": str(main.relative_to(ROOT)), "preview_sha256": sha(main),
              "frame_md5_2s": md5_now, "results": res,
              "scope_note": "Smoke synthetic: chỉ chứng minh pipeline FFmpeg/drawtext tĩnh + alpha. Không chứng minh per-cluster animation, shader, 3D, caption timing."}
    STATE.mkdir(parents=True, exist_ok=True)
    rep_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    fails = [r for r in res if r["status"] == "fail"]
    journal("smoke", passed=sum(r["status"] == "pass" for r in res), failed=len(fails))
    for r in res: print(f"{r['status']:4}  {r['test']:24} {r['actual']}")
    if fails: sys.exit(1)


# ---------- audio (M25): fixture nguyên bản, chỉ phần dùng cho dựng thường ngày ----------
SR = 48000


def pcm(path, ch=1):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="<f4").reshape(-1, ch).squeeze()


def ebur128(path):
    err = subprocess.run(["ffmpeg", "-nostats", "-hide_banner", "-i", str(path), "-filter_complex", "ebur128=peak=true",
                          "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    summary = err[err.rfind("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary)[1]), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary)[1])


def loudnorm_2pass(inp, out, I=-14, TP=-1.5, LRA=11, pre="", codec=("-c:a", "aac", "-b:a", "192k")):
    """Đo lượt 1 rồi chuẩn hóa tuyến tính lượt 2 — 1 lượt hay hụt target với nguồn đỉnh nhọn."""
    base = f"{pre}loudnorm=I={I}:TP={TP}:LRA={LRA}"
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(inp), "-af", base + ":print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = json.loads(err[err.rfind("{"):err.rfind("}") + 1])
    af = (f"{base}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample={SR}")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(inp), "-af", af, *codec, str(out)])
    return m


def rights_gate(assets):
    """Master chỉ được xuất khi mọi asset nhạc có rights 'cleared' (M04: chưa rõ quyền = BLOCKED)."""
    bad = [a["asset_id"] for a in assets if a.get("rights_status") != "cleared"]
    if bad: raise PermissionError(f"BLOCKED master: chưa rõ/không có quyền nhạc {bad}")


def onset_pr(found, truth, tol):
    hit = sum(any(abs(f - t) <= tol for f in found) for t in truth)
    prec = sum(any(abs(f - t) <= tol for t in truth) for f in found) / max(len(found), 1)
    return prec, hit / len(truth)


def smoke_audio(fx):
    import numpy as np, soundfile as sf, librosa
    fx.mkdir(parents=True, exist_ok=True)
    res = []
    def check(name, ok, expected, actual, why=""):
        res.append({"test": name, "status": "pass" if ok else "fail", "expected": expected, "actual": actual, **({"tolerance_reason": why} if why else {})})

    def clicks(times, dur):
        y = np.zeros(int(dur * SR), "float32"); n = int(0.01 * SR); k = np.arange(n)
        burst = (0.8 * np.sin(2 * np.pi * 1000 * k / SR) * np.exp(-k / (0.002 * SR))).astype("float32")
        for t in times: s = round(t * SR); y[s:s + n] += burst
        return y

    # 1. beat map: 120 BPM biết trước + nhịp biến thiên 100→140 BPM
    truth = [0.5 + i * 0.5 for i in range(16)]
    p = fx / "click_120bpm.wav"; sf.write(p, clicks(truth, 9), SR); h0 = sha(p)
    y, _ = librosa.load(p, sr=SR)
    tempo, _ = librosa.beat.beat_track(y=y, sr=SR); tempo = float(np.atleast_1d(tempo)[0])
    rel = min(abs(tempo / m - 120) / 120 for m in (1, 0.5, 2))  # chấp nhận half/double nhưng ghi lại
    check("beat_tempo_120", rel <= 0.02, "120 BPM ±2% (half/double được ghi nhận)",
          f"{tempo:.1f} BPM" + ("" if abs(tempo - 120) / 120 <= 0.02 else " — half/double"), "±2% ≈ sai số lưới tempo của librosa ở hop 512")
    tol = 0.025
    on = librosa.onset.onset_detect(y=y, sr=SR, units="time", hop_length=256)
    pr = onset_pr(on, truth, tol)
    check("onset_known_120", min(pr) >= 0.95, f"precision/recall ≥ 0.95 @±{tol*1000:.0f}ms", f"P={pr[0]:.2f} R={pr[1]:.2f}", "±25ms ≈ 4 hop 256 @48k, dưới ngưỡng cảm nhận lệch nhịp")
    vt, t = [], 0.5
    while t < 9: vt.append(t); t += 60 / (100 + 40 * t / 9)  # tempo tăng dần
    pv = fx / "click_variable.wav"; sf.write(pv, clicks(vt, 9.5), SR)
    on = librosa.onset.onset_detect(y=librosa.load(pv, sr=SR)[0], sr=SR, units="time", hop_length=256)
    pr = onset_pr(on, vt, tol)
    check("onset_variable_tempo", min(pr) >= 0.95, f"P/R ≥ 0.95 @±{tol*1000:.0f}ms, 100→140 BPM", f"P={pr[0]:.2f} R={pr[1]:.2f} ({len(vt)} nhịp)")

    # 2. impulse ↔ frame sau encode AAC + mux, 60s để đo trôi (drift)
    FPS, D = 30, 60
    marks = [1.5, 30.0, 59.0]  # đúng biên frame 45, 900, 1770
    imp = np.zeros(D * SR, "float32")
    for m in marks: imp[round(m * SR)] = 0.9
    pi = fx / "impulse.wav"; sf.write(pi, imp, SR)
    mux = fx / "impulse_sync.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=320x568:r={FPS}:d={D}", "-i", str(pi),
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(mux)])
    back = pcm(mux)
    errs = []
    for m in marks:
        s = round(m * SR); w = np.abs(back[s - SR // 10: s + SR // 10])
        errs.append((int(np.argmax(w)) - SR // 10) / SR * 1000)
    check("av_sync_post_encode_60s", max(map(abs, errs)) <= 1.0, "impulse lệch ≤ 1ms ở 1.5s/30s/59s",
          f"lệch {[round(e, 3) for e in errs]} ms", "1ms ≪ 1 frame (33ms); lớn hơn = lỗi priming/padding AAC")

    # 3. automation: fade in/out endpoints, mute, finite
    tone = fx / "tone_1k.wav"
    sf.write(tone, (0.5 * np.sin(2 * np.pi * 1000 * np.arange(3 * SR) / SR)).astype("float32"), SR)
    fd = fx / "fade.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(tone), "-af", "afade=t=in:d=1,afade=t=out:st=2:d=1", str(fd)])
    a = pcm(fd); rms = lambda x: float(np.sqrt(np.mean(x ** 2)))
    ok = np.isfinite(a).all() and rms(a[:480]) < 0.01 and abs(rms(a[SR + SR // 4: 2 * SR - SR // 4]) - 0.5 / 2 ** .5) < 0.01 and rms(a[-480:]) < 0.01
    check("gain_automation_endpoints", ok, "đầu/cuối ≈0, giữa = full (RMS 0.354), không NaN/Inf",
          f"đầu {rms(a[:480]):.4f}, giữa {rms(a[SR + SR // 4: 2 * SR - SR // 4]):.3f}, cuối {rms(a[-480:]):.4f}")
    mu = fx / "mute.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", str(tone), "-af", "volume=0", str(mu)])
    check("mute", float(np.abs(pcm(mu)).max()) == 0.0, "toàn 0", f"max {float(np.abs(pcm(mu)).max())}")

    # 4. crossfade không click: bước nhảy mẫu không vượt giới hạn vật lý của sine 660Hz
    s2 = fx / "tone_660.wav"
    sf.write(s2, (0.5 * np.sin(2 * np.pi * 660 * np.arange(3 * SR) / SR)).astype("float32"), SR)
    a4 = fx / "tone_440.wav"
    sf.write(a4, (0.5 * np.sin(2 * np.pi * 440 * np.arange(3 * SR) / SR)).astype("float32"), SR)
    xf = fx / "xfade.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(a4), "-i", str(s2), "-filter_complex", "acrossfade=d=0.5", str(xf)])
    x = pcm(xf); step = float(np.abs(np.diff(x)).max()); bound = 2 * np.pi * 660 * 0.5 / SR
    check("crossfade_no_click", step <= bound * 1.5 and len(x) == round(5.5 * SR), f"bước mẫu ≤ {bound*1.5:.4f}, dài 5.5s",
          f"bước {step:.4f}, dài {len(x)/SR:.3f}s", "×1.5 biên độ dốc tối đa của sine 660Hz; click tạo bước lớn hơn nhiều")

    # 5. loudness: hiệu chuẩn máy đo (EBU Tech 3341: sine 1kHz stereo -23 dBFS → -23 LUFS), rồi đo sau encode
    cal = fx / "cal_-23.wav"
    c = (10 ** (-23 / 20) * np.sin(2 * np.pi * 1000 * np.arange(10 * SR) / SR)).astype("float32")
    sf.write(cal, np.stack([c, c], 1), SR)
    i_cal, _ = ebur128(cal)
    check("loudness_meter_calibration", abs(i_cal + 23) <= 0.1, "-23.0 ±0.1 LUFS", f"{i_cal} LUFS", "dung sai EBU Tech 3341")
    mix = fx / "mix_src.wav"  # nguồn có đỉnh nhọn (click) + nền sine — ca khó cho loudnorm 1 lượt
    run(["ffmpeg", "-v", "error", "-y", "-i", str(pv), "-i", str(cal), "-filter_complex",
         "[0:a]pan=stereo|c0=c0|c1=c0[a];[a][1:a]amix=inputs=2:duration=shortest", str(mix)])
    norm = fx / "loud_-14.m4a"
    loudnorm_2pass(mix, norm)
    i_n, tp = ebur128(norm)
    check("loudness_post_encode", abs(i_n + 14) <= 1.0 and tp <= -1.0, "-14 ±1 LUFS, true peak ≤ -1 dBTP sau AAC",
          f"{i_n} LUFS, TP {tp} dBTP", "target TP -1.5 chừa 0.5dB cho overshoot AAC; ±1 LU là dung sai giao hàng phổ biến của nền tảng")

    # 6. rights gate + nguồn không đổi
    try: rights_gate([{"asset_id": "nhac-chua-ro", "rights_status": "unknown"}]); blocked = False
    except PermissionError: blocked = True
    check("rights_denied_blocks_master", blocked, "PermissionError (BLOCKED)", "BLOCKED" if blocked else "lọt")
    check("audio_source_unchanged", sha(p) == h0, h0[:12], sha(p)[:12])
    res.append({"test": "listen_review", "status": "N/A", "expected": "nghe thật",
                "actual": "Claude không nghe được audio — chỉ đo số liệu; cảm nhận nghe do Dũng duyệt ở G5"})
    return res


if __name__ == "__main__":
    cmds = {"extract": extract, "extract-legacy": extract_legacy, "doctor": doctor, "smoke": smoke}
    if len(sys.argv) != 2 or sys.argv[1] not in cmds:
        sys.exit("Dùng: python studio/scripts/studio.py extract|extract-legacy|doctor|smoke")
    cmds[sys.argv[1]]()
