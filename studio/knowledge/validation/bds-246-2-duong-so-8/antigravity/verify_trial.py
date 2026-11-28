import hashlib
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PREVIEW_PATH = os.path.join(BASE_DIR, "preview-v2.mp4")
SHEET_PATH = os.path.join(BASE_DIR, "sheet-v2.png")
AB_DIR = os.path.join(BASE_DIR, "ab_tests")
QC_DIR = os.path.join(BASE_DIR, "work", "qc_frames_v2")
REPORT_PATH = os.path.join(BASE_DIR, "qc_report_v2.json")


def run_cmd(cmd):
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise RuntimeError(f"Command failed ({res.returncode}): {' '.join(cmd)}\n{res.stderr}")
    return res


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_frame(video_path, ts, out_png):
    run_cmd(["ffmpeg", "-y", "-ss", f"{ts:.3f}", "-i", video_path, "-frames:v", "1", out_png])


def make_grid(rows_labels_images, out_path, cell_w=270, cell_h=480):
    rows = len(rows_labels_images)
    cols = max(len(r) for r in rows_labels_images)
    canvas = Image.new("RGB", (cols * cell_w, rows * cell_h), (18, 20, 24))
    draw = ImageDraw.Draw(canvas)
    for r_idx, row in enumerate(rows_labels_images):
        for c_idx, (label, img_path) in enumerate(row):
            im = Image.open(img_path).convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            x0, y0 = c_idx * cell_w, r_idx * cell_h
            canvas.paste(im, (x0, y0))
            draw.rectangle([x0 + 4, y0 + 4, x0 + 250, y0 + 26], fill=(0, 0, 0))
            draw.text((x0 + 10, y0 + 8), label, fill=(245, 196, 81))
    canvas.save(out_path)


def measure_audio_rms_window(mp4_path, t0, t1):
    tmp_wav = mp4_path + ".tmp.wav"
    run_cmd(["ffmpeg", "-y", "-i", mp4_path, "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", tmp_wav])
    sr, data = wavfile.read(tmp_wav)
    os.remove(tmp_wav)
    s0 = int(t0 * sr)
    s1 = int(t1 * sr)
    seg = data[s0:s1].astype(np.float64) / 32768.0
    rms = np.sqrt(np.mean(seg ** 2)) + 1e-12
    return round(20.0 * np.log10(rms), 2)


def main():
    if not os.path.isfile(PREVIEW_PATH):
        raise FileNotFoundError(f"Missing preview: {PREVIEW_PATH}")

    pr = run_cmd(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", PREVIEW_PATH])
    probe = json.loads(pr.stdout)
    vs = [s for s in probe["streams"] if s.get("codec_type") == "video"][0]
    aus = [s for s in probe["streams"] if s.get("codec_type") == "audio"][0]

    assert vs["width"] == 1080 and vs["height"] == 1920
    assert vs["r_frame_rate"] == "60/1", f"Expected 60/1, got {vs['r_frame_rate']}"
    assert int(vs["nb_frames"]) == 1840, f"Expected 1840 frames, got {vs['nb_frames']}"
    dv, da = float(vs["duration"]), float(aus["duration"])
    assert abs(dv - da) < 0.05, f"A/V diff: {dv} vs {da}"

    dec = run_cmd(["ffmpeg", "-v", "error", "-i", PREVIEW_PATH, "-f", "null", "-"])
    assert dec.stderr.strip() == "", f"Decode error: {dec.stderr}"

    eb = subprocess.run(
        ["ffmpeg", "-i", PREVIEW_PATH, "-af", "ebur128=peak=true", "-f", "null", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
    )
    m_i = re.findall(r"I:\s+([-\d.]+)\s+LUFS", eb.stderr)
    m_tp = re.findall(r"Peak:\s+([-\d.]+)\s+dBFS", eb.stderr)
    lufs = float(m_i[-1])
    tp = float(m_tp[-1])
    assert -16.0 <= lufs <= -12.0, f"LUFS out of range: {lufs}"
    assert tp <= -1.0, f"True peak too hot: {tp}"

    run_cmd(["ffmpeg", "-y", "-i", PREVIEW_PATH, "-vf", "fps=1,scale=160:-1,tile=8x4", SHEET_PATH])

    os.makedirs(QC_DIR, exist_ok=True)
    qc_points = [
        ("qc_01_hook.jpg", 1.20),
        ("qc_02_gate.jpg", 5.50),
        ("qc_03_living.jpg", 6.80),
        ("qc_04_bed.jpg", 11.20),
        ("qc_05_alley.jpg", 13.40),
        ("qc_06_punchin.jpg", 18.80),
        ("qc_07_end.jpg", 28.50),
    ]
    for fn, ts in qc_points:
        run_cmd(["ffmpeg", "-y", "-ss", f"{ts:.2f}", "-i", PREVIEW_PATH, "-frames:v", "1", "-q:v", "2", os.path.join(QC_DIR, fn)])

    # A/B Comparison grid 1: ab_cut_A (cut at 7.50s) vs ab_cut_B (cut at 6.10s)
    tmp_dir = os.path.join(BASE_DIR, "work", "ab_frames")
    os.makedirs(tmp_dir, exist_ok=True)
    ab_cut_A = os.path.join(AB_DIR, "ab_cut_A.mp4")
    ab_cut_B = os.path.join(AB_DIR, "ab_cut_B.mp4")

    row_a = []
    for off, lbl in [(-0.40, "A -0.40s (0001)"), (-0.05, "A -0.05s (0001)"), (0.05, "A +0.05s (0005)"), (0.50, "A +0.50s (0005)")]:
        fp = os.path.join(tmp_dir, f"a_{off:+.2f}.png")
        extract_frame(ab_cut_A, 7.50 + off, fp)
        row_a.append((lbl, fp))

    row_b = []
    for off, lbl in [(-0.40, "B -0.40s (0001)"), (-0.05, "B -0.05s (0001)"), (0.05, "B +0.05s (0005)"), (0.50, "B +0.50s (0005)")]:
        fp = os.path.join(tmp_dir, f"b_{off:+.2f}.png")
        extract_frame(ab_cut_B, 6.10 + off, fp)
        row_b.append((lbl, fp))

    ab_compare_png = os.path.join(AB_DIR, "ab_compare_cut.png")
    make_grid([row_a, row_b], ab_compare_png)

    # QC Text transitions grid (3-point check: label on -> label off before cut -> new label on after cut)
    t_checks = [
        [(3.20, "3.20s Hook ON"), (3.60, "3.60s Hook OFF pre-cut"), (4.30, "4.30s 50M2 ON")],
        [(12.10, "12.10s 2PN ON"), (12.50, "12.50s 2PN OFF pre-cut"), (13.10, "13.10s HEM ON")],
    ]
    t_rows = []
    for r_i, row in enumerate(t_checks):
        r_imgs = []
        for ts, lbl in row:
            fp = os.path.join(tmp_dir, f"tr_{r_i}_{ts:.2f}.png")
            extract_frame(PREVIEW_PATH, ts, fp)
            r_imgs.append((lbl, fp))
        t_rows.append(r_imgs)
    qc_text_png = os.path.join(AB_DIR, "qc_text_transitions.png")
    make_grid(t_rows, qc_text_png)

    # Measure audio RMS in 4.0-7.0s (right after 3.93s cut) for Hard vs L-cut
    ab_hard = os.path.join(AB_DIR, "ab_audio_hard.mp4")
    ab_lcut = os.path.join(AB_DIR, "ab_audio_lcut.mp4")
    rms_hard = measure_audio_rms_window(ab_hard, 4.0, 7.0)
    rms_lcut = measure_audio_rms_window(ab_lcut, 4.0, 7.0)

    report = {
        "preview_path": PREVIEW_PATH,
        "preview_sha256": sha256_file(PREVIEW_PATH),
        "sheet_path": SHEET_PATH,
        "sheet_sha256": sha256_file(SHEET_PATH),
        "video": {
            "codec": vs["codec_name"],
            "width": vs["width"],
            "height": vs["height"],
            "fps": vs["r_frame_rate"],
            "nb_frames": vs.get("nb_frames"),
            "duration_s": round(dv, 3),
        },
        "audio": {
            "codec": aus["codec_name"],
            "sample_rate": aus["sample_rate"],
            "channels": aus["channels"],
            "duration_s": round(da, 3),
            "av_diff_ms": round(abs(dv - da) * 1000.0, 2),
            "integrated_LUFS": lufs,
            "true_peak_dBTP": tp,
        },
        "ab_audio_rms_4_to_7s_dBFS": {
            "ab_audio_hard": rms_hard,
            "ab_audio_lcut": rms_lcut,
        },
        "full_decode_clean": True,
        "ab_compare_cut_png": ab_compare_png,
        "qc_text_transitions_png": qc_text_png,
    }
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
