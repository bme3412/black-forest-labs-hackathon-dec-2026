#!/usr/bin/env python3
"""Cut the rough cut into 1-second clips (picture and sound), sorted by scene.

  python3 draft-2/cut/seconds.py

Writes draft-2/cut/seconds/:
  scene-1 ... scene-9, title/   one clip per second from the scene's first frame, named
                                START-END_SHOTS.mp4 (e.g. 0022.0-0023.0s_2B-t1.mp4, or
                                0024.0-0025.0s_2B-t1+2C-t1.mp4 when a cut falls inside it);
                                a scene's last clip can be shorter than a second
  index.html                    every scene's clips as small players, click to play
Scenes and shots come from assemble.py's ROUGH list (via frames.py), so rerun after reassembling.
"""
import html
import shutil
import subprocess
from pathlib import Path

from frames import NAMES, VIDEO, scene_of, timeline

HERE = Path(__file__).resolve().parent
OUT = HERE / "seconds"
STEP = 1.0


def main():
    spans = timeline()
    scenes = {}   # scene -> [start, end]
    for start, end, shot, _ in spans:
        s = scenes.setdefault(scene_of(shot), [start, end])
        s[1] = end
    if OUT.exists():
        shutil.rmtree(OUT)
    page = ["<!doctype html><meta charset=utf-8><title>Rough cut, second by second</title><style>"
            "body{font:14px system-ui;background:#111;color:#ddd;margin:24px}h2{margin:36px 0 4px}"
            ".g{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:8px}"
            "figure{margin:0}video{width:100%;display:block;background:#000}figcaption{font-size:12px;color:#aaa}"
            ".cut figcaption{color:#9cf}</style>"
            f"<h1>Rough cut v7, second by second</h1><p>{html.escape(VIDEO.name)}, {spans[-1][1]:.1f} s. "
            "Blue captions mark seconds that contain a cut between shots.</p>"]
    for scene, (s0, s1) in scenes.items():
        folder = OUT / (f"scene-{scene}" if scene != "title" else "title")
        folder.mkdir(parents=True)
        name = f"Scene {scene}: {NAMES[scene]}" if scene != "title" else NAMES[scene]
        page.append(f"<h2>{html.escape(name)} <small>{s0:.1f}-{s1:.1f} s</small></h2><div class=g>")
        t, n = s0, 0
        while t < s1 - 0.02:
            e = min(t + STEP, s1)
            shots = [f"{shot}-{'d1' if take == 'd1' else f't{take}'}" if take is not None else shot
                     for a, b, shot, take in spans if a < e - 0.01 and b > t + 0.01]
            dst = folder / f"{t:06.1f}-{e:06.1f}s_{'+'.join(shots)}.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-t", f"{e - t:.3f}", "-i", str(VIDEO),
                            "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac", "-b:a", "160k",
                            "-movflags", "+faststart", str(dst)], check=True)
            cls = " class=cut" if len(shots) > 1 else ""
            page.append(f"<figure{cls}><video src='{dst.relative_to(OUT)}' preload=metadata controls></video>"
                        f"<figcaption>{t:.1f}-{e:.1f} s · {html.escape(' + '.join(shots))}</figcaption></figure>")
            t, n = e, n + 1
        page.append("</div>")
        print(f"  {scene:>5}: {n:3d} clips, {s0:.1f}-{s1:.1f} s")
    (OUT / "index.html").write_text("\n".join(page))
    print(OUT / "index.html")


if __name__ == "__main__":
    main()
