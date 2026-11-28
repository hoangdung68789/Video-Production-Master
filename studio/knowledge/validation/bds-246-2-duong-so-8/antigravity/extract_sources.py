import hashlib
import json
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SPEC_PATH = os.path.join(BASE_DIR, "spec_v2.json")
WORK_DIR = os.path.join(BASE_DIR, "work")
SEG_DIR = os.path.join(WORK_DIR, "segments_60p")
AUDIO_DIR = os.path.join(WORK_DIR, "segments")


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


def probe_source(path):
    res = run_cmd([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height,avg_frame_rate",
        "-show_entries", "format=duration",
        "-of", "json", path,
    ])
    j = json.loads(res.stdout)
    s = j["streams"][0] if j.get("streams") else {}
    return {
        "file": os.path.basename(path),
        "bytes": os.path.getsize(path),
        "sha256": sha256_file(path),
        "codec": s.get("codec_name"),
        "width": s.get("width"),
        "height": s.get("height"),
        "fps": s.get("avg_frame_rate"),
        "duration_s": round(float(j["format"]["duration"]), 3),
    }


def extract_video_seg(src_path, out_path, src_start, frames, zoom, fps=60):
    pre_seek = max(0.0, src_start - 2.0)
    delta = src_start - pre_seek
    if abs(zoom - 1.15) < 1e-3:
        # 1728 / 1.15 = 1502, 3072 / 1.15 = 2672; y=80 keeps host head safely inside top frame
        vf = f"fps={fps},crop=1502:2672:113:80,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
    else:
        vf = f"fps={fps},scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"

    cmd = [
        "ffmpeg", "-y",
        "-ss", f"{pre_seek:.6f}",
        "-i", src_path,
        "-ss", f"{delta:.6f}",
        "-map", "0:v:0",
        "-vf", vf,
        "-frames:v", str(frames),
        "-c:v", "libx264",
        "-crf", "14",
        "-preset", "fast",
        "-pix_fmt", "yuv420p",
        "-colorspace", "bt709",
        "-color_primaries", "bt709",
        "-color_trc", "bt709",
        "-an",
        out_path,
    ]
    run_cmd(cmd)
    if not os.path.isfile(out_path) or os.path.getsize(out_path) == 0:
        raise RuntimeError(f"Empty output segment: {out_path}")


def main():
    os.makedirs(SEG_DIR, exist_ok=True)
    with open(SPEC_PATH, "r", encoding="utf-8") as f:
        spec = json.load(f)

    src_dir = spec["source_dir"]
    sources = spec["sources"]

    inventory = {}
    for key, fname in sources.items():
        p = os.path.join(src_dir, fname)
        if not os.path.isfile(p):
            raise FileNotFoundError(f"Missing source {key}: {p}")
        inventory[key] = probe_source(p)

    with open(os.path.join(WORK_DIR, "source_inventory.json"), "w", encoding="utf-8") as f:
        json.dump(inventory, f, ensure_ascii=False, indent=2)
    print("OK source_inventory.json")

    fps = int(spec["canvas"]["fps"])
    for seg in spec["video_segments"]:
        sid = seg["id"]
        src_path = os.path.join(src_dir, sources[seg["clip"]])
        out_path = os.path.join(SEG_DIR, f"seg_{sid:02d}.mp4")
        extract_video_seg(src_path, out_path, float(seg["src_start"]), int(seg["frames"]), float(seg["zoom"]), fps=fps)
        print(f"OK seg_{sid:02d}.mp4 ({seg['clip']}, {seg['frames']}f @ {fps}fps)")

    for ex in spec["ab_extra_segments"]:
        src_path = os.path.join(src_dir, sources[ex["clip"]])
        out_path = os.path.join(SEG_DIR, f"{ex['id']}.mp4")
        extract_video_seg(src_path, out_path, float(ex["src_start"]), int(ex["frames"]), float(ex["zoom"]), fps=fps)
        print(f"OK {ex['id']}.mp4 ({ex['clip']}, {ex['frames']}f @ {fps}fps)")

    os.makedirs(AUDIO_DIR, exist_ok=True)
    speech_raw = os.path.join(AUDIO_DIR, "speech_0023_raw.wav")
    if not os.path.isfile(speech_raw):
        speech_src = os.path.join(src_dir, sources["0023"])
        run_cmd([
            "ffmpeg", "-y", "-i", speech_src,
            "-map", "0:a:0", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
            speech_raw,
        ])
    print("OK speech_0023_raw.wav")

    music_raw = os.path.join(AUDIO_DIR, "music_raw.wav")
    if not os.path.isfile(music_raw):
        music_src = os.path.join(src_dir, sources["music"])
        run_cmd([
            "ffmpeg", "-y", "-i", music_src,
            "-t", "35.0", "-map", "0:a:0", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
            music_raw,
        ])
    print("OK music_raw.wav")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
