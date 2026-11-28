import csv
import json
import os
import re
import subprocess
import sys
import unicodedata

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import signal
from scipy.io import wavfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SPEC_PATH = os.path.join(BASE_DIR, "spec_v2.json")
WORK_DIR = os.path.join(BASE_DIR, "work")
SEG_DIR = os.path.join(WORK_DIR, "segments_60p")
AUDIO_DIR = os.path.join(WORK_DIR, "segments")
OVL_DIR = os.path.join(WORK_DIR, "overlays_v2")
AB_DIR = os.path.join(BASE_DIR, "ab_tests")

W, H = 1080, 1920
SR = 48000


def run_cmd(cmd):
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"Command failed ({res.returncode}): {' '.join(cmd)}\n{res.stderr}")
    return res


def find_fonts():
    fdir = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts")
    black = os.path.join(fdir, "Montserrat-Black.ttf")
    medium = os.path.join(fdir, "Montserrat-Medium.ttf")
    if not os.path.isfile(black) or not os.path.isfile(medium):
        raise FileNotFoundError(f"Montserrat fonts not found in {fdir}")
    return black, medium


def verify_glyphs(font_path, strings):
    cmap = TTFont(font_path).getBestCmap()
    missing = set()
    for s in strings:
        for ch in unicodedata.normalize("NFC", s):
            if ch in ("\n", " "):
                continue
            if ord(ch) not in cmap:
                missing.add(ch)
    if missing:
        raise ValueError(f"Font {font_path} missing glyphs: {sorted(missing)}")


def hex_to_rgba(h, alpha=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def measure_text(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=0)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def check_text_bounds(img, item_id, safe_zone, has_host, role):
    alpha = np.array(img)[:, :, 3]
    # Endcard has soft full-frame scrim (alpha=75); measure actual text pixels with alpha > 110
    thresh = 110 if role == "endcard" else 20
    ys, xs = np.where(alpha > thresh)
    if len(xs) == 0 or len(ys) == 0:
        raise RuntimeError(f"Overlay {item_id} rendered empty!")
    x_min, x_max = int(xs.min()), int(xs.max())
    y_min, y_max = int(ys.min()), int(ys.max())

    if x_min < safe_zone["x_min"] or x_max > safe_zone["x_max"] or y_min < safe_zone["y_min"] or y_max > safe_zone["y_max"]:
        raise AssertionError(
            f"Safe zone violation on {item_id}: bbox=({x_min},{y_min},{x_max},{y_max}) vs safe=({safe_zone['x_min']},{safe_zone['y_min']},{safe_zone['x_max']},{safe_zone['y_max']})"
        )

    overlap_px = 0
    if has_host:
        # In 0023 (1.0x and 1.15x at y=80), host face is inside y in [420..880], x in [240..840]
        face_x1, face_y1, face_x2, face_y2 = 240, 420, 880, 880
        ox1 = max(x_min, face_x1)
        ox2 = min(x_max, face_x2)
        oy1 = max(y_min, face_y1)
        oy2 = min(y_max, face_y2)
        if ox2 > ox1 and oy2 > oy1:
            overlap_px = int((ox2 - ox1) * (oy2 - oy1))
            raise AssertionError(
                f"Face overlap on {item_id}: text bbox=({x_min},{y_min},{x_max},{y_max}) overlaps host face=({face_x1},{face_y1},{face_x2},{face_y2})"
            )

    return {
        "id": item_id,
        "bbox": [x_min, y_min, x_max, y_max],
        "y_pct": [round(y_min / H * 100, 1), round(y_max / H * 100, 1)],
        "x_pct": [round(x_min / W * 100, 1), round(x_max / W * 100, 1)],
        "face_overlap_px": overlap_px,
    }


def draw_clean_shadowed_text(img, cx, cy, text, font, fill_rgba, stroke_w=2):
    # Two-layer soft Gaussian shadow (ambient + tight) for crisp readability without black boxes
    sh1 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d1 = ImageDraw.Draw(sh1)
    d1.text((cx, cy + 4), text, font=font, fill=(0, 0, 0, 195), anchor="mm", stroke_width=stroke_w + 3, stroke_fill=(0, 0, 0, 210))
    sh1 = sh1.filter(ImageFilter.GaussianBlur(10))
    img = Image.alpha_composite(img, sh1)

    sh2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(sh2)
    d2.text((cx, cy + 2), text, font=font, fill=(0, 0, 0, 160), anchor="mm", stroke_width=stroke_w + 1, stroke_fill=(0, 0, 0, 180))
    sh2 = sh2.filter(ImageFilter.GaussianBlur(3))
    img = Image.alpha_composite(img, sh2)

    d = ImageDraw.Draw(img)
    d.text((cx, cy), text, font=font, fill=fill_rgba, anchor="mm", stroke_width=stroke_w, stroke_fill=(12, 16, 22, 210))
    return img


def render_title_overlay(item, font_black_path, font_med_path, colors):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    primary_rgba = hex_to_rgba(colors["primary"], 255)
    accent_rgba = hex_to_rgba(colors["accent"], 255)

    if item.get("endcard"):
        # Clean translucent dark scrim across frame (alpha=78) — NO card border, NO button
        scrim = Image.new("RGBA", (W, H), (8, 12, 18, 78))
        img = Image.alpha_composite(img, scrim)

        f1 = ImageFont.truetype(font_black_path, 54)
        f2 = ImageFont.truetype(font_black_path, 76)
        f_cta = ImageFont.truetype(font_med_path, 38)

        l1 = unicodedata.normalize("NFC", "50 M² · 1 TRỆT 1 LẦU")
        l2 = unicodedata.normalize("NFC", "SỔ HỒNG RIÊNG")
        l3 = unicodedata.normalize("NFC", "Nhắn tin để xem nhà")

        img = draw_clean_shadowed_text(img, W // 2, int(H * 0.27), l1, f1, primary_rgba, stroke_w=2)
        img = draw_clean_shadowed_text(img, W // 2, int(H * 0.345), l2, f2, accent_rgba, stroke_w=2)
        img = draw_clean_shadowed_text(img, W // 2, int(H * 0.62), l3, f_cta, primary_rgba, stroke_w=2)
        return img

    tmp = ImageDraw.Draw(img)
    fonts = []
    sizes_wh = []
    for ln in item["lines"]:
        txt = unicodedata.normalize("NFC", ln["text"])
        fnt = ImageFont.truetype(font_black_path, int(ln["size"]))
        w_t, h_t = measure_text(tmp, txt, fnt)
        fonts.append((txt, fnt, primary_rgba if ln["color"] == "primary" else accent_rgba))
        sizes_wh.append((w_t, h_t))

    line_gap = 18
    total_h = sum(h for _, h in sizes_wh) + line_gap * (len(sizes_wh) - 1)
    cy = int(H * float(item["y_center_pct"]) / 100.0)
    cur_y = cy - total_h // 2

    for (txt, fnt, col), (_, h_t) in zip(fonts, sizes_wh):
        img = draw_clean_shadowed_text(img, W // 2, cur_y + h_t // 2, txt, fnt, col, stroke_w=2)
        cur_y += h_t + line_gap

    return img


def render_caption_overlay(cap, font_med_path, colors):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    text = unicodedata.normalize("NFC", cap["text"])
    accent = unicodedata.normalize("NFC", cap.get("accent", ""))
    fnt = ImageFont.truetype(font_med_path, 36)

    primary_rgba = hex_to_rgba(colors["primary"], 255)
    accent_rgba = hex_to_rgba(colors["accent"], 255)

    chunks = []
    if accent and accent in text:
        idx = text.index(accent)
        if idx > 0:
            chunks.append((text[:idx], primary_rgba))
        chunks.append((accent, accent_rgba))
        if idx + len(accent) < len(text):
            chunks.append((text[idx + len(accent):], primary_rgba))
    else:
        chunks.append((text, primary_rgba))

    tmp = ImageDraw.Draw(img)
    total_w = int(tmp.textlength(text, font=fnt))
    _, h_full = measure_text(tmp, "ĂÂĐÊÔƠƯygp", fnt)

    cy = 1190  # 62.0%, strictly <= 65% (1248px)
    pad_x, pad_y = 24, 12
    rx1 = max(72, W // 2 - total_w // 2 - pad_x)
    rx2 = min(1008, W // 2 + total_w // 2 + pad_x)
    ry1 = cy - h_full // 2 - pad_y
    ry2 = cy + h_full // 2 + pad_y

    # Subtle translucent pill (alpha=105) so captions remain legible without heavy black bar
    pill = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle([rx1, ry1, rx2, ry2], radius=14, fill=(10, 14, 20, 105))
    img = Image.alpha_composite(img, pill)

    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    cur_x = W // 2 - total_w // 2
    for sub, _ in chunks:
        sd.text((cur_x, cy + 2), sub, font=fnt, fill=(0, 0, 0, 190), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0, 200))
        cur_x += tmp.textlength(sub, font=fnt)
    sh = sh.filter(ImageFilter.GaussianBlur(3))
    img = Image.alpha_composite(img, sh)

    d = ImageDraw.Draw(img)
    cur_x = W // 2 - total_w // 2
    for sub, col in chunks:
        d.text((cur_x, cy), sub, font=fnt, fill=col, anchor="lm", stroke_width=1, stroke_fill=(12, 16, 22, 200))
        cur_x += tmp.textlength(sub, font=fnt)

    return img


def build_audio_track(duration_s, speech_end_s, speech_clean_wav, music_raw_wav, out_wav):
    sr_s, sp_data = wavfile.read(speech_clean_wav)
    sr_m, mu_data = wavfile.read(music_raw_wav)
    assert sr_s == SR and sr_m == SR

    sp = sp_data.astype(np.float64) / 32768.0
    mu = mu_data.astype(np.float64) / 32768.0

    total_samples = int(round(duration_s * SR))
    speech_track = np.zeros((total_samples, 2), dtype=np.float64)

    sp_len = min(int(round(speech_end_s * SR)), len(sp), total_samples)
    seg = sp[:sp_len].copy()
    fn = min(int(0.015 * SR), sp_len // 4)
    if fn > 0:
        win_in = 0.5 * (1.0 - np.cos(np.pi * np.arange(fn) / fn))
        seg[:fn] *= win_in[:, None]
        seg[-fn:] *= win_in[::-1][:, None]
    speech_track[:sp_len] = seg

    # Normalize speech RMS to -16.0 dBFS
    active = speech_track[:sp_len]
    rms = np.sqrt(np.mean(active ** 2))
    if rms > 1e-6:
        speech_track *= (10 ** (-16.0 / 20.0)) / rms

    # Music track normalized to -14.0 dBFS base, then smooth ducking under speech
    music_track = np.zeros((total_samples, 2), dtype=np.float64)
    cn = min(total_samples, len(mu))
    music_track[:cn] = mu[:cn]
    m_rms = np.sqrt(np.mean(music_track ** 2))
    if m_rms > 1e-6:
        music_track *= (10 ** (-14.0 / 20.0)) / m_rms

    env = np.full(total_samples, 10 ** (-6.5 / 20.0), dtype=np.float64)
    duck_gain = 10 ** (-17.5 / 20.0)
    ramp_n = int(0.220 * SR)
    a1 = min(total_samples, sp_len + ramp_n // 2)
    env[:a1] = duck_gain

    k_len = int(0.220 * SR) | 1
    kernel = np.hanning(k_len)
    kernel /= kernel.sum()
    env = signal.fftconvolve(env, kernel, mode="same")

    fo_n = int(1.2 * SR)
    fo_curve = 0.5 * (1.0 + np.cos(np.pi * np.arange(fo_n) / fo_n))
    env[-fo_n:] *= fo_curve

    mix = speech_track + music_track * env[:, None]
    peak = np.max(np.abs(mix))
    if peak > 0.95:
        mix *= (0.95 / peak)

    tmp_raw = out_wav + ".raw.wav"
    wavfile.write(tmp_raw, SR, np.clip(mix * 32767.0, -32768, 32767).astype(np.int16))

    p1 = subprocess.run(
        ["ffmpeg", "-y", "-i", tmp_raw, "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
    )
    m = re.search(r"\{\s*\"input_i\"[\s\S]*?\}", p1.stderr)
    if not m:
        raise RuntimeError(f"loudnorm parse failed:\n{p1.stderr}")
    st = json.loads(m.group(0))
    af2 = (
        f"loudnorm=I=-14.0:TP=-1.5:LRA=9:linear=true:"
        f"measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
        f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:"
        f"offset={st['target_offset']}"
    )
    run_cmd(["ffmpeg", "-y", "-i", tmp_raw, "-af", af2, "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", out_wav])
    os.remove(tmp_raw)


def concat_and_mux(seg_paths, audio_wav, out_mp4):
    cfile = out_mp4 + ".concat.txt"
    with open(cfile, "w", encoding="utf-8") as f:
        for p in seg_paths:
            f.write("file '" + p.replace("\\", "/") + "'\n")
    v_tmp = out_mp4 + ".vtmp.mp4"
    run_cmd(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", cfile, "-c", "copy", v_tmp])
    run_cmd([
        "ffmpeg", "-y", "-i", v_tmp, "-i", audio_wav,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-movflags", "+faststart", "-shortest",
        out_mp4,
    ])
    os.remove(cfile)
    os.remove(v_tmp)


def export_cut_csv(spec, out_csv):
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["shot", "tep_nguon", "source_in", "source_out", "timeline_in", "timeline_out", "muc_dich"])
        for seg in spec["video_segments"]:
            dur = seg["frames"] / spec["canvas"]["fps"]
            src_in = float(seg["src_start"])
            src_out = round(src_in + dur, 3)
            w.writerow([
                f"S{seg['id']:02d}",
                spec["sources"][seg["clip"]],
                f"{src_in:.3f}",
                f"{src_out:.3f}",
                f"{seg['t_start']:.3f}",
                f"{seg['t_end']:.3f}",
                seg["muc_dich"],
            ])


def main():
    os.makedirs(WORK_DIR, exist_ok=True)
    os.makedirs(OVL_DIR, exist_ok=True)
    os.makedirs(AB_DIR, exist_ok=True)

    with open(SPEC_PATH, "r", encoding="utf-8") as f:
        spec = json.load(f)

    font_black, font_med = find_fonts()

    # Check Vietnamese glyphs
    t_strs = []
    for t in spec["titles"]:
        if t.get("endcard"):
            t_strs.extend(["50 M² · 1 TRỆT 1 LẦU", "SỔ HỒNG RIÊNG", "Nhắn tin để xem nhà"])
        else:
            t_strs.extend([ln["text"] for ln in t["lines"]])
    c_strs = [c["text"] for c in spec["captions"]]
    verify_glyphs(font_black, t_strs)
    verify_glyphs(font_med, c_strs + ["Nhắn tin để xem nhà"])
    print("OK glyphs verified")

    host_intervals = [(s["t_start"], s["t_end"]) for s in spec["video_segments"] if s["has_host"]]

    def overlaps_host(t0, t1):
        return any(min(t1, he) - max(t0, hs) > 0.05 for hs, he in host_intervals)

    layout_checks = []
    overlays = []
    for t in spec["titles"]:
        img = render_title_overlay(t, font_black, font_med, spec["colors"])
        p = os.path.join(OVL_DIR, f"{t['id']}.png")
        img.save(p)
        has_host = t["has_host"] or overlaps_host(t["t_start"], t["t_end"])
        layout_checks.append(check_text_bounds(img, t["id"], spec["safe_zone_meta"], has_host, t["role"]))
        overlays.append({"path": p, "t_start": t["t_start"], "t_end": t["t_end"]})

    for c in spec["captions"]:
        img = render_caption_overlay(c, font_med, spec["colors"])
        p = os.path.join(OVL_DIR, f"{c['id']}.png")
        img.save(p)
        has_host = overlaps_host(c["t_start"], c["t_end"])
        layout_checks.append(check_text_bounds(img, c["id"], spec["safe_zone_meta"], has_host, "caption"))
        overlays.append({"path": p, "t_start": c["t_start"], "t_end": c["t_end"]})

    with open(os.path.join(WORK_DIR, "text_layout_check.json"), "w", encoding="utf-8") as f:
        json.dump(layout_checks, f, ensure_ascii=False, indent=2)
    print(f"OK {len(overlays)} overlays rendered & safe-zone checked")

    # Clean speech once
    speech_raw = os.path.join(AUDIO_DIR, "speech_0023_raw.wav")
    speech_clean = os.path.join(WORK_DIR, "speech_clean.wav")
    run_cmd([
        "ffmpeg", "-y", "-i", speech_raw,
        "-af", "highpass=f=80,lowpass=f=12000,afftdn=nf=-22,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=60:makeup=3dB",
        "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le",
        speech_clean,
    ])

    music_raw = os.path.join(AUDIO_DIR, "music_raw.wav")
    mix_final = os.path.join(WORK_DIR, "mix_final_v2.wav")
    build_audio_track(spec["canvas"]["duration_s"], spec["speech_block"]["t_end"], speech_clean, music_raw, mix_final)
    print("OK mix_final_v2.wav")

    # Concat 13 video segments
    concat_txt = os.path.join(WORK_DIR, "concat_v2.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for seg in spec["video_segments"]:
            sp = os.path.join(SEG_DIR, f"seg_{seg['id']:02d}.mp4").replace("\\", "/")
            f.write(f"file '{sp}'\n")
    base_video = os.path.join(WORK_DIR, "base_video_v2.mp4")
    run_cmd(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-c", "copy", base_video])

    # Render preview-v2.mp4 (60fps) using -filter_complex directly
    fc_lines = []
    prev_label = "0:v"
    for idx, ov in enumerate(overlays, start=1):
        out_label = f"v{idx}" if idx < len(overlays) else "vout"
        fc_lines.append(f"[{prev_label}][{idx}:v]overlay=0:0:eof_action=repeat:shortest=0:enable='between(t,{ov['t_start']:.3f},{ov['t_end']:.3f})'[{out_label}]")
        prev_label = out_label
    fc_str = ";".join(fc_lines)

    preview_out = os.path.join(BASE_DIR, "preview-v2.mp4")
    cmd = ["ffmpeg", "-y", "-i", base_video]
    for ov in overlays:
        cmd.extend(["-i", ov["path"]])
    audio_idx = len(overlays) + 1
    cmd.extend([
        "-i", mix_final,
        "-filter_complex", fc_str,
        "-map", "[vout]", "-map", f"{audio_idx}:a",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-movflags", "+faststart", "-shortest",
        preview_out,
    ])
    run_cmd(cmd)
    print(f"OK rendered {preview_out}")

    # Export bang-diem-cat.csv
    export_cut_csv(spec, os.path.join(BASE_DIR, "bang-diem-cat.csv"))
    print("OK bang-diem-cat.csv")

    # Build A/B Test 1 (9.0s @ 60fps): ab_cut_A vs ab_cut_B
    ab_mix_lcut = os.path.join(WORK_DIR, "ab_mix_lcut.wav")
    build_audio_track(9.0, 9.0, speech_clean, music_raw, ab_mix_lcut)

    ab_mix_hard = os.path.join(WORK_DIR, "ab_mix_hard.wav")
    build_audio_track(9.0, 3.933, speech_clean, music_raw, ab_mix_hard)

    s1 = os.path.join(SEG_DIR, "seg_01.mp4")
    s2 = os.path.join(SEG_DIR, "seg_02.mp4")
    s3 = os.path.join(SEG_DIR, "seg_03.mp4")
    s4 = os.path.join(SEG_DIR, "seg_04.mp4")
    s5 = os.path.join(SEG_DIR, "seg_05.mp4")
    abA_1 = os.path.join(SEG_DIR, "abA_0001.mp4")
    abA_5 = os.path.join(SEG_DIR, "abA_0005.mp4")

    concat_and_mux([s1, abA_1, abA_5], ab_mix_lcut, os.path.join(AB_DIR, "ab_cut_A.mp4"))
    concat_and_mux([s1, s2, s3, s4, s5], ab_mix_lcut, os.path.join(AB_DIR, "ab_cut_B.mp4"))

    # Build A/B Test 2 (9.0s @ 60fps, identical video): ab_audio_hard vs ab_audio_lcut
    concat_and_mux([s1, s2, s3, s4, s5], ab_mix_hard, os.path.join(AB_DIR, "ab_audio_hard.mp4"))
    concat_and_mux([s1, s2, s3, s4, s5], ab_mix_lcut, os.path.join(AB_DIR, "ab_audio_lcut.mp4"))
    print("OK 4 A/B comparison clips @ 60fps")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
