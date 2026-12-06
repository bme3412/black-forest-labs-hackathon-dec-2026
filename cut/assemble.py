#!/usr/bin/env python3
"""Cut the v6 clips into a single video.

  python3 cut/assemble.py            # trailer cut  -> cut/trailer-v6.mp4 (~2:30)
  python3 cut/assemble.py assembly   # long assembly -> cut/assembly-v6.mp4 (~3:20)

Each row is (clip, in, out) in seconds. The enhanced clip out/video/NAME.mp4 is used when it
exists, otherwise the draft out/video/NAME.draft.mp4. Every shot is fitted into 1920x1080:
21:9 shots are letterboxed, 16:9 shots fill the frame. Clip audio (dialogue and effects) is kept;
music, title design and the lower third are added in the edit.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = ROOT / "out" / "video"

ASSEMBLY = [
    ("1A", 0, 6), ("1B", 2, 8), ("2A", 0, 5), ("2B", 0, 6), ("2C", 0, 8),
    ("3A", 0, 7), ("T1", 0.5, 3), ("3B", 0, 4), ("3A", 8.5, 10),
    ("4A", 0, 10), ("4B", 0, 8), ("4C", 0, 3.5), ("4D", 0, 3.5), ("4C", 5, 8),
    ("4E", 0, 8), ("4F", 0, 8),
    ("5A", 0, 5), ("5B", 0, 4), ("5A", 6.5, 8), ("T2", 0.5, 3.5), ("5C", 0, 5),
    ("6A", 0, 5), ("6B", 0, 8), ("6C", 0, 6), ("6D", 0, 8),
    ("7A", 0, 6),
    ("8A", 0, 2.5), ("8B", 0, 2.5), ("8C", 0, 2.5), ("8D", 0, 3.5), ("8E", 0, 2.5),
    ("8F", 0, 4), ("8G", 0, 3), ("8H", 0, 5), ("8I", 0, 5), ("8J", 0, 5),
    ("9A", 0, 3), ("9B", 0, 2.5), ("9C", 0, 5),
    ("TITLE", 0, 4), ("PT", 0, 8),
]

# Trailer: the Felix beat (4E, 4F) and the boardroom sip are out; long takes are trimmed.
TRAILER = [
    ("1A", 1, 6), ("1B", 3, 8), ("2A", 0, 5), ("2B", 0, 6), ("2C", 0, 5),
    ("3A", 0, 6.5), ("T1", 1, 2.5), ("3B", 0, 3), ("3A", 8.5, 10),
    ("4A", 0, 3.5), ("4A", 6, 10), ("4B", 4, 8), ("4C", 0, 3.5), ("4D", 0, 3),
    ("5A", 0, 5), ("5B", 1, 4), ("5A", 6.5, 8), ("T2", 1, 3), ("5C", 0, 3.5),
    ("6A", 0, 4), ("6B", 0, 8), ("6C", 0, 6), ("6D", 3, 8),
    ("7A", 0, 6),
    ("8A", 0, 2), ("8B", 0, 2), ("8C", 0, 2), ("8D", 0, 3), ("8E", 0, 2),
    ("8F", 0, 3.5), ("8G", 0, 3), ("8H", 1, 4.5), ("8I", 1, 5), ("8J", 1, 5),
    ("9A", 0, 3), ("9B", 0, 2.5), ("9C", 0, 5),
    ("TITLE", 0, 4), ("PT", 0, 8),
]

VF = ("scale=1920:1080:force_original_aspect_ratio=decrease,"
      "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,fps=24,format=yuv420p")


def source(clip):
    final = V / f"{clip}.mp4"
    return final if final.exists() else V / f"{clip}.draft.mp4"


def part(tmp, i, clip, t0, t1):
    out = tmp / f"{i:02d}.mp4"
    if clip == "TITLE":
        img = ROOT / "storyboard" / "frames" / "42-TITLE.jpg"
        if not img.exists():
            img = next((ROOT / "storyboard" / "frames").glob("*TITLE.jpg"))
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(t1 - t0), "-i", str(img),
               "-f", "lavfi", "-t", str(t1 - t0), "-i", "anullsrc=r=48000:cl=stereo",
               "-vf", VF, "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-shortest", str(out)]
    else:
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(t1 - t0), "-i", str(source(clip)),
               "-vf", VF, "-af", "aresample=48000,aformat=channel_layouts=stereo",
               "-c:v", "libx264", "-crf", "18", "-c:a", "aac", str(out)]
    subprocess.run(cmd, check=True)
    return out


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "trailer"
    edl = ASSEMBLY if name == "assembly" else TRAILER
    tmp = ROOT / "cut" / f"parts-{name}"
    tmp.mkdir(parents=True, exist_ok=True)
    parts = [part(tmp, i, *row) for i, row in enumerate(edl)]
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    out = ROOT / "cut" / f"{name}-v6.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", str(out)], check=True)
    finals = sorted({c for c, _, _ in edl if c != "TITLE" and (V / f"{c}.mp4").exists()})
    print(f"Wrote {out}: {sum(t1 - t0 for _, t0, t1 in edl):.1f} s, {len(edl)} shots; "
          f"enhanced: {', '.join(finals) or 'none'}")


if __name__ == "__main__":
    main()
