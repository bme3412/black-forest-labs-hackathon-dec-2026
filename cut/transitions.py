#!/usr/bin/env python3
"""Frame grabs for reviewing the cuts in trailer-v6.mp4.

  python3 cut/transitions.py

Writes three folders:
  cut/transitions/             one image per cut, e.g. 07_3A-to-T1.jpg: four frames side by side,
                               0.5 s before the cut, last frame out | first frame in, 0.5 s after
                               (for a dissolve: the last and first clean frames either side of it)
  cut/transitions/every-0.5s/  a frame every 0.5 s of the whole trailer, named by timestamp
  cut/transitions/sheets/      the 0.5 s frames as labelled contact sheets, 16 per sheet (8 s)

Cut times come from the TRAILER list in assemble.py (in and out points, minus crossfade
overlaps), so rerun this after re-rendering the trailer.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from assemble import TRAILER, rows  # noqa: E402

VIDEO = HERE / "trailer-v6.mp4"
PARTS = HERE / "parts-trailer"
OUT = HERE / "transitions"
EVERY = OUT / "every-0.5s"
SHEETS = OUT / "sheets"
FPS = 24
W = 640  # width of each frame in the per-cut images


def grab(n, out):
    """Grab frame number n. Seeking returns the first frame at or after the time given, so aim
    just before the frame's own timestamp."""
    t = max(0.0, n / FPS - 0.001)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.4f}", "-i", str(VIDEO),
                    "-frames:v", "1", "-vf", f"scale={W}:-2", "-q:v", "3", str(out)], check=True)
    return Image.open(out).convert("RGB")


def font(size):
    for name in ("/System/Library/Fonts/Helvetica.ttc", "/Library/Fonts/Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def label(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main():
    parts = sorted(PARTS.glob("[0-9][0-9].mp4"))
    if len(parts) != len(TRAILER):
        sys.exit(f"{len(parts)} parts in {PARTS} but {len(TRAILER)} rows in TRAILER: re-render first")

    for d in (OUT, EVERY, SHEETS):
        d.mkdir(exist_ok=True)
    for old in OUT.glob("*.jpg"):
        old.unlink()
    big, small = font(28), font(20)

    edl = list(rows(TRAILER))
    end = 0  # frame where the current part ends in the trailer
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for i in range(len(edl) - 1):
            end += round((edl[i][2] - edl[i][1]) * FPS)
            a, b = edl[i][0], edl[i + 1][0]
            x = edl[i + 1][3].get("xfade", 0)  # a crossfade overlaps the two parts by x
            xf = round(x * FPS)
            end -= xf
            cut = (end + xf / 2) / FPS  # middle of the crossfade, or the hard cut itself
            out_n, in_n = end - 1, end + xf  # last clean frame out, first clean frame in
            kind = f"{x:g} s dissolve" if x else "cut"
            half_s = FPS // 2
            shots = [(out_n - half_s, f"{a} -0.5s"), (out_n, f"{a} last"),
                     (in_n, f"{b} first"), (in_n + half_s, f"{b} +0.5s")]
            frames = [grab(n, tmp / f"{k}.jpg") for k, (n, _) in enumerate(shots)]
            h = frames[0].height
            sheet = Image.new("RGB", (W * 4 + 30, h + 90), "black")
            d = ImageDraw.Draw(sheet)
            d.text((10, 10), f"Cut {i + 1:02d}: {a} -> {b} at {label(cut)} ({kind})", fill="white", font=big)
            for k, (img, (t, text)) in enumerate(zip(frames, shots)):  # t is a frame number
                px = k * W + (30 if k >= 2 else 0)  # gap marks the cut
                sheet.paste(img, (px, 50))
                d.text((px + 6, 55 + h), f"{text}  ({label(t / FPS)})", fill="#bbbbbb", font=small)
            d.rectangle((W * 2 + 12, 50, W * 2 + 17, 50 + h), fill="red")
            name = f"{i + 1:02d}_{a}-to-{b}.jpg"
            sheet.save(OUT / name, quality=88)
            print(name)

    # Every 0.5 s across the whole trailer.
    for old in EVERY.glob("*.jpg"):
        old.unlink()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(VIDEO), "-vf", "fps=2,scale=1280:-2",
                    "-q:v", "3", str(EVERY / "%04d.jpg")], check=True)
    for f in sorted(EVERY.glob("[0-9][0-9][0-9][0-9].jpg")):
        t = (int(f.stem) - 1) / 2
        f.rename(EVERY / f"t{int(t // 60)}m{t % 60:04.1f}s.jpg")
    print(f"{len(list(EVERY.glob('*.jpg')))} frames in {EVERY}")
    contact_sheets(font(22))


def stamp(p):
    m, s = re.match(r"t(\d+)m([\d.]+)s", p.stem).groups()
    return int(m) * 60 + float(s)


def contact_sheets(f, per=16, cols=4, w=640, h=360):
    """Lay the 0.5 s frames out in order, 16 to a sheet, each labelled with its timestamp."""
    for old in SHEETS.glob("*.jpg"):
        old.unlink()
    files = sorted(EVERY.glob("t*.jpg"), key=stamp)
    for k in range(0, len(files), per):
        chunk = files[k:k + per]
        sheet = Image.new("RGB", (w * cols, (h + 30) * -(-len(chunk) // cols)), "black")
        d = ImageDraw.Draw(sheet)
        for i, p in enumerate(chunk):
            x, y = (i % cols) * w, (i // cols) * (h + 30)
            sheet.paste(Image.open(p).convert("RGB").resize((w, h)), (x, y + 30))
            d.text((x + 6, y + 4), p.stem[1:], fill="yellow", font=f)
        sheet.save(SHEETS / f"sheet{k // per + 1:02d}.jpg", quality=85)
    print(f"{-(-len(files) // per)} contact sheets in {SHEETS}")


if __name__ == "__main__":
    main()
