#!/usr/bin/env python3
"""Cut a 9:16 vertical teaser (RTL+ vertical drama / social) from the v6 clips.

  python3 cut/vertical.py   -> cut/vertical-v6.mp4 (1080x1920, ~1:00)

Each row is (clip, in, out, cx): cx is the horizontal centre of the 9:16 window as a fraction
of the source width (0 = left edge, 1 = right edge), chosen to keep the speaker in frame.
Uses the enhanced clip out/video/NAME.mp4 when it exists, otherwise the draft.
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = ROOT / "out" / "video"
FONT = "/System/Library/Fonts/Supplemental/Futura.ttc"

EDL = [
    # 2B from 2.125 s, T1 to 4 s and PT ending at 7.33 s: same fixes as the trailer (see assemble.py).
    ("1B", 3, 8, 0.58), ("2A", 0, 5, 0.50), ("2B", 2.125, 6, 0.74),
    ("3A", 0, 6.5, 0.62), ("T1", 1, 4, 0.50), ("3B", 0, 3, 0.55), ("3A", 8.5, 10, 0.62),
    ("7A", 0, 6, 0.33),
    ("8F", 0, 4, 0.50), ("8H", 1, 4.5, 0.52), ("8I", 1, 5, 0.45), ("8J", 1, 5, 0.50),
    ("TITLE", 0, 3, 0.5), ("PT", 0, 7.33, 0.42),
]


def source(clip):
    final = V / f"{clip}.mp4"
    return final if final.exists() else V / f"{clip}.draft.mp4"


def part(tmp, i, clip, t0, t1, cx):
    out = tmp / f"{i:02d}.mp4"
    dur = str(t1 - t0)
    if clip == "TITLE":
        text = ("drawtext=fontfile={f}:text='STÖRTEBEKER':fontsize=120:fontcolor=white:x=(w-tw)/2:y=h/2-150,"
                "drawtext=fontfile={f}:text='& CO.':fontsize=120:fontcolor=white:x=(w-tw)/2:y=h/2-10,"
                "drawtext=fontfile={f}:text='Bald auf RTL+.':fontsize=54:fontcolor=white:x=(w-tw)/2:y=h/2+170"
                ).format(f=FONT)
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-t", dur, "-i", "color=black:s=1080x1920:r=24",
               "-f", "lavfi", "-t", dur, "-i", "anullsrc=r=48000:cl=stereo",
               "-vf", text + ",format=yuv420p", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-shortest", str(out)]
    else:
        # Scale to 1920 high, then take a 1080-wide window centred at cx, clamped to the frame.
        vf = (f"scale=-2:1920,crop=1080:1920:'max(0,min(iw-1080,iw*{cx}-540))':0,"
              "fps=24,format=yuv420p")
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", dur, "-i", str(source(clip)),
               "-vf", vf, "-af", "aresample=48000,aformat=channel_layouts=stereo",
               "-c:v", "libx264", "-crf", "18", "-c:a", "aac", str(out)]
    subprocess.run(cmd, check=True)
    return out


def main():
    tmp = ROOT / "cut" / "parts-vertical"
    tmp.mkdir(parents=True, exist_ok=True)
    parts = [part(tmp, i, *row) for i, row in enumerate(EDL)]
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    out = ROOT / "cut" / "vertical-v6.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", str(out)], check=True)
    print(f"Wrote {out}: {sum(r[2] - r[1] for r in EDL):.1f} s, {len(EDL)} shots")


if __name__ == "__main__":
    main()
