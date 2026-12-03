"""Build a 1080x1920 libass overlay from timed, editable phrase layouts."""
import json
import math
import sys
from functools import lru_cache
from pathlib import Path

from PIL import ImageFont
from fontTools.ttLib import TTFont

PRESETS = Path(__file__).resolve().parents[1] / "assets/templates.json"
HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Type,Arial,72,&H00FFFFFF,&H00FFFFFF,&H00231C18,&H50231C18,0,0,0,0,100,100,0,0,1,1,0,4,0,0,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""


def stamp(t):
    cs = round(t * 100)
    return f"{cs // 360000}:{cs // 6000 % 60:02}:{cs // 100 % 60:02}.{cs % 100:02}"


def ease(t):
    return (1 - math.cos(math.pi * min(1, max(0, t)))) / 2


@lru_cache(None)
def metrics(path):
    with TTFont(path) as font:
        ratio = (font['OS/2'].usWinAscent + font['OS/2'].usWinDescent) / font['head'].unitsPerEm
        return font['name'].getDebugName(1), ratio, set(font.getBestCmap())


def bgr(rgb):
    if len(rgb) != 7 or rgb[0] != '#':
        raise ValueError(rgb)
    int(rgb[1:], 16)
    return rgb[5:7] + rgb[3:5] + rgb[1:3]


def compose(spec, output):
    presets = json.loads(PRESETS.read_text(encoding="utf-8"))
    fps = spec["fps"]
    if not 1 <= fps <= 100:
        raise ValueError("ASS cần timebase ít nhất một phần trăm giây mỗi khung")
    lines, boxes = [], []
    for phrase in spec["phrases"]:
        preset = presets[phrase["template"]]
        for index, row in enumerate(phrase["rows"]):
            role = row["role"]
            path = spec["fonts"][role]
            family, ratio, cmap = metrics(path)
            size = row.get("size", preset["sizes"][role])
            words = row["words"]
            left = phrase.get("left", 116)
            maxwidth = 1080 - 2 * left
            while size > 8:
                font = ImageFont.truetype(path, size)
                widths = [font.getlength(word) for _, word in words]
                space = font.getlength(" ")
                width = sum(widths) + space * (len(words) - 1)
                if width <= maxwidth:
                    break
                size -= 1
            x = left if preset["align"] == "left" else (1080 - width) / 2
            y = phrase["y"] + index * phrase.get("gap", preset["gap"])
            for (start, word), w in zip(words, widths):
                if not word or any(c in word for c in "{}\\\r\n") or not all(ord(c) in cmap for c in word):
                    raise ValueError(f"Chữ hoặc glyph không hợp lệ: {word}")
                stop = phrase["end"]
                first, last = math.ceil(start*fps-1e-7), round(stop*fps)
                if last <= first:
                    raise ValueError(f"Mốc từ sai: {word}")
                duration = (last-first)/fps
                attack = min(preset["enter"], duration / 3)
                release = min(preset["exit"], duration / 3)
                frame = first
                while frame < last:
                    t = frame / fps
                    a = ease((t-start) / attack)
                    r = ease((stop-t-1/fps) / release)
                    alpha = round(255*(1-min(a,r)))
                    next_frame = frame + 1
                    if a >= 1 and r >= 1:
                        next_frame = max(next_frame, int((stop-release)*fps))
                    mode = preset["mode"]
                    dx = 20*(1-a) if mode=="slide" else 0
                    dy = preset["lift"] * (r-a)
                    scale = 100 - (1-a)*5 if mode=="rise" else 100
                    tags = fr"\an4\fn{family}\fs{size*ratio:.2f}\pos({x+dx:.2f},{y+dy:.2f})"
                    tags += fr"\fscx{scale:.2f}\fscy{scale:.2f}\c&H{bgr(row['color'])}&\alpha&H{alpha:02X}&"
                    border = row.get("outline", "#302431")
                    tags += fr"\3c&H{bgr(border)}&\bord1.7\shad1\blur{(1-a)*1.3+0.22:.2f}"
                    if mode=="wipe" and role=="display" and a<1:
                        tags += fr"\clip({int(x-4)},0,{int(x-4+(w+9)*a)},1920)"
                    lines.append(f"Dialogue: 0,{stamp(t)},{stamp(next_frame/fps)},Type,,0,0,0,,{{{tags}}}{word}")
                    frame = next_frame
                boxes.append(dict(text=word,start=first/fps,end=stop,x=x,y=y,size=size,font=path,color=row["color"],template=phrase["template"],bbox=[x,y-size*.72,x+w,y+size*.72]))
                x += w + space
    Path(output).write_text(HEADER + "\n".join(lines) + "\n", encoding="utf-8-sig")
    return boxes


if __name__ == "__main__":
    compose(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")), sys.argv[2])
