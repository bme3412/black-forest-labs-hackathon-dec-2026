#!/usr/bin/env python3
"""A frame every 0.5 s of the rough cut, sorted by scene, for planning the edit.

  python3 draft-2/cut/frames.py

Writes draft-2/cut/frames/:
  scene-1 ... scene-9, title/   every frame, named TIME_SHOT-TAKE.jpg (e.g. 0012.5s_2B-t1.jpg)
  sheets/scene-N.jpg            each scene's frames as one labelled contact sheet
  index.html                    every scene's frames in a grid, with its shots and running time
Shot and scene come from the ROUGH list in assemble.py, so rerun this after reassembling.
"""
import html
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import assemble

HERE = Path(__file__).resolve().parent
VIDEO = HERE / "rough-v7.mp4"
OUT = HERE / "frames"
STEP = 0.5
NAMES = {"1": "The legend", "2": "The office", "3": "Meet Klaus", "4": "Record profits", "5": "The list",
         "6": "The bargain", "7": "The plan", "8": "The offsite", "9": "The invoice", "title": "Title card"}


def scene_of(shot):
    if shot == "TITLE":
        return "title"
    return {"T1": "3", "T2": "5"}.get(shot, shot[0])


def timeline():
    """(start, end, shot, take) of each shot in the cut, allowing for crossfade overlaps."""
    t, spans = 0.0, []
    for shot, take, t0, t1, o in assemble.rows():
        t -= o.get("xfade", 0)
        spans.append((t, t + t1 - t0, shot, take))
        t += t1 - t0
    return spans


def font(size):
    for f in ("/System/Library/Fonts/Helvetica.ttc", "/System/Library/Fonts/SFNS.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    spans = timeline()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "sheets").mkdir(parents=True)
    by_scene = {}
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(VIDEO), "-vf", f"fps=1/{STEP}:start_time=0,scale=640:-1",
                        f"{d}/%05d.jpg"], check=True)
        for k, f in enumerate(sorted(Path(d).glob("*.jpg"))):
            t = k * STEP
            start, end, shot, take = next((s for s in spans if s[0] <= t < s[1]), spans[-1])
            scene = scene_of(shot)
            label = f"{shot}" + ("" if take is None else f"-t{take}" if take != "d1" else "-d1")
            folder = OUT / (f"scene-{scene}" if scene != "title" else "title")
            folder.mkdir(exist_ok=True)
            dst = folder / f"{t:06.1f}s_{label}.jpg"
            shutil.move(str(f), dst)
            by_scene.setdefault(scene, []).append((t, label, t - start, dst))
    small, big = font(18), font(30)
    page = ["<!doctype html><meta charset=utf-8><title>Rough cut frames</title><style>"
            "body{font:14px system-ui;background:#111;color:#ddd;margin:24px}h2{margin:36px 0 4px}"
            ".g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:6px}"
            "figure{margin:0}img{width:100%;display:block}figcaption{font-size:12px;color:#aaa}"
            ".new{border-left:3px solid #9cf;padding-left:4px}.shots{color:#9cf}</style>"
            f"<h1>Rough cut v7: a frame every {STEP} s</h1><p>{html.escape(str(VIDEO.name))}, "
            f"{spans[-1][1]:.1f} s. A blue edge marks the first frame of a new shot.</p>"]
    for scene, frames in by_scene.items():
        name = f"Scene {scene}: {NAMES[scene]}" if scene != "title" else NAMES[scene]
        t0, t1 = frames[0][0], frames[-1][0] + STEP
        shots = list(dict.fromkeys(label for _, label, _, _ in frames))
        # contact sheet: 8 across, timestamp and shot on each frame
        cols, w, h = 8, 320, 180
        rows = -(-len(frames) // cols)
        sheet = Image.new("RGB", (cols * w, 50 + rows * h), "black")
        draw = ImageDraw.Draw(sheet)
        draw.text((10, 10), f"{name}   {t0:.1f}-{t1:.1f} s   {', '.join(shots)}", fill="white", font=big)
        for i, (t, label, into, path) in enumerate(frames):
            im = Image.open(path)
            im.thumbnail((w - 4, h - 4))
            x, y = (i % cols) * w, 50 + (i // cols) * h
            sheet.paste(im, (x + 2, y + 2))
            draw.rectangle((x + 2, y + 2, x + 200, y + 24), fill="black")
            draw.text((x + 6, y + 4), f"{t:.1f}s {label} +{into:.1f}", fill="yellow", font=small)
        sheet_path = OUT / "sheets" / f"scene-{scene}.jpg"
        sheet.save(sheet_path, quality=85)
        page.append(f"<h2>{html.escape(name)} <small>{t0:.1f}-{t1:.1f} s ({t1 - t0:.1f} s)</small></h2>"
                    f"<div class=shots>{html.escape(' · '.join(shots))}</div><div class=g>")
        prev = None
        for t, label, into, path in frames:
            cls = " class=new" if label != prev else ""
            page.append(f"<figure{cls}><img src='{path.relative_to(OUT)}' loading=lazy>"
                        f"<figcaption>{t:.1f} s · {html.escape(label)} +{into:.1f} s</figcaption></figure>")
            prev = label
        page.append("</div>")
    (OUT / "index.html").write_text("\n".join(page))
    for scene, frames in by_scene.items():
        print(f"  {scene:>5}: {len(frames):3d} frames, {frames[0][0]:.1f}-{frames[-1][0] + STEP:.1f} s")
    print(OUT / "index.html")


if __name__ == "__main__":
    main()
