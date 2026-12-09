#!/usr/bin/env python3
"""Build the storyboard assets and the animatic from shots.json.

  python3 storyboard/build.py

Writes storyboard/frames/*.jpg (one 1920x1080 animatic frame per shot),
storyboard/thumbs/*.jpg (960px panels for the storyboard page) and
storyboard/animatic.mp4 (each frame held for its on-screen time).
"""
import json
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
ROOT = HERE.parent
KF = ROOT / "out" / "keyframes"
FRAMES, THUMBS = HERE / "frames", HERE / "thumbs"
W, H = 1920, 1080
FONT = "/System/Library/Fonts/Supplemental/Futura.ttc"
SERIF = "/System/Library/Fonts/Supplemental/Georgia.ttf"


def font(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)


def source(shot):
    kf = shot["kf"]
    if not kf:
        return None
    if kf == "1A":
        p = HERE / "1A.jpg"
        if not p.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.5", "-i",
                            str(ROOT / "out/video/1A.draft.mp4"), "-frames:v", "1",
                            "-q:v", "2", str(p)], check=True)
        return p
    p = KF / f"{kf}.jpg"
    if p.exists():
        return p
    plate = FALLBACK.get(kf)
    return ROOT.parent / "cast" / "plates" / f"{plate}.jpg" if plate else None


# Keyframes FLUX moderation refused ("Protected Content"), stood in by their location plate.
FALLBACK = {
    "KF-1B": "P-DECK", "KF-2B": "P-OFFICE-DAY", "KF-4F": "P-OFFICE-DAY",
    "KF-5A": "P-OFFICE-NIGHT", "KF-6B": "P-SQUARE", "KF-6C": "P-HR",
    "KF-6D-1": "P-CORRIDOR", "KF-6D-2": "P-HR", "KF-7A": "P-BREAK-NIGHT",
    "KF-8G": "P-HALL", "KF-8J": "P-HALL", "KF-9A": "P-SQUARE",
    "KF-9B": "P-SQUARE", "KF-9C": "P-SQUARE",
}


def is_plate(shot):
    return shot["kf"] in FALLBACK and not (KF / f"{shot['kf']}.jpg").exists()


def fit(img, ratio):
    """Crop to the shot's ratio and scale to full width."""
    target = 21 / 9 if ratio == "21:9" else 16 / 9
    w, h = img.size
    if w / h > target:
        nw = int(h * target)
        img = img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif w / h < target:
        nh = int(w / target)
        img = img.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return img.resize((W, round(W / target)), Image.LANCZOS)


def frame(shot):
    canvas = Image.new("RGB", (W, H), "black")
    d = ImageDraw.Draw(canvas)
    src = source(shot)
    if shot["id"] == "TITLE":
        f1, f2 = font(FONT, 120, 2), font(SERIF, 48)
        for txt, f, y in (("STÖRTEBEKER & CO.", f1, 430), ("Bald auf RTL+.", f2, 600)):
            tw = d.textlength(txt, font=f)
            d.text(((W - tw) / 2, y), txt, font=f, fill="white")
        return canvas
    if src:
        img = fit(Image.open(src).convert("RGB"), shot["ratio"])
        canvas.paste(img, (0, (H - img.height) // 2))
    else:
        d.text((80, H / 2 - 30), f"[{shot['kf']} not generated yet]", font=font(FONT, 48), fill="#888")
    # shot id and timecode, top left
    t0, t1 = shot["t"]
    tag = f"{shot['id']}   {int(t0 // 60)}:{t0 % 60:04.1f}–{int(t1 // 60)}:{t1 % 60:04.1f}   {shot['ratio']}"
    d.rectangle((40, 30, 60 + d.textlength(tag, font=font(FONT, 30)), 80), fill=(0, 0, 0))
    d.text((50, 36), tag, font=font(FONT, 30), fill="#f2c14e")
    if is_plate(shot):
        note = "LOCATION PLATE · keyframe pending"
        nw = d.textlength(note, font=font(FONT, 26))
        d.rectangle((W - nw - 70, 30, W - 40, 76), fill=(120, 20, 20))
        d.text((W - nw - 55, 36), note, font=font(FONT, 26), fill="white")
    # dialogue, bottom
    line = shot["line"]
    if line:
        f = font(SERIF, 40)
        rows = textwrap.wrap(line.replace(" · ", "  /  "), 70)[:3]
        bh = 30 + 52 * len(rows)
        overlay = Image.new("RGBA", (W, bh), (0, 0, 0, 170))
        canvas.paste(overlay, (0, H - bh - 20), overlay)
        for i, r in enumerate(rows):
            tw = d.textlength(r, font=f)
            d.text(((W - tw) / 2, H - bh - 5 + i * 52), r, font=f, fill="white")
    return canvas


def main():
    shots = json.loads((HERE / "shots.json").read_text())
    FRAMES.mkdir(exist_ok=True)
    THUMBS.mkdir(exist_ok=True)
    concat = []
    for i, s in enumerate(shots):
        fr = frame(s)
        name = f"{i:02d}-{s['id'].replace('·', 'b')}"
        fp = FRAMES / f"{name}.jpg"
        fr.save(fp, quality=88)
        src = source(s)
        if src:
            th = fit(Image.open(src).convert("RGB"), s["ratio"])
            th.thumbnail((960, 960))
            th.save(THUMBS / f"{s['kf'] or 'title'}.jpg", quality=80)
        concat += [f"file '{fp}'", f"duration {s['t'][1] - s['t'][0]}"]
    concat.append(f"file '{fp}'")  # concat demuxer needs the last file repeated
    lst = HERE / "concat.txt"
    lst.write_text("\n".join(concat) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-vf", "fps=24,format=yuv420p", "-c:v", "libx264", "-crf", "23",
                    "-t", "120", "-movflags", "+faststart", str(HERE / "animatic.mp4")], check=True)
    print("wrote", HERE / "animatic.mp4")


if __name__ == "__main__":
    main()
