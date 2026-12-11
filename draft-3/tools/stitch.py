#!/usr/bin/env python3
"""Join draft 3's scene cuts into one video.

  python3 draft-3/tools/stitch.py          # every cut/scene-N.mp4 in order -> cut/stitched-1-N.mp4
  python3 draft-3/tools/stitch.py 1 4      # scenes 1 to 4 -> cut/stitched-1-4.mp4

Each scene is brought to the same loudness (TARGET, measured with EBU R128) with a plain gain,
so the mix inside a scene is untouched and only the jumps between scenes go. A limiter catches
peaks. Picture is re-encoded once; audio is resampled to 48 kHz (scene 1's is 44.1 kHz).
"""
import re
import subprocess
import sys
from pathlib import Path

D3 = Path(__file__).resolve().parent.parent
CUT = D3 / "cut"
TARGET = -21.0     # LUFS


def loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
                       capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])


def duration(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(path)]))


def main():
    have = sorted(int(m.group(1)) for p in CUT.glob("scene-*.mp4") if (m := re.fullmatch(r"scene-(\d+)\.mp4", p.name)))
    first, last = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (have[0], have[-1])
    scenes = [CUT / f"scene-{n}.mp4" for n in range(first, last + 1)]
    missing = [p.name for p in scenes if not p.exists()]
    if missing:
        sys.exit(f"Missing: {', '.join(missing)}")

    inputs, chains, t = [], [], 0.0
    for i, path in enumerate(scenes):
        gain = TARGET - loudness(path)
        inputs += ["-i", str(path)]
        chains.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain:.2f}dB[a{i}]")
        print(f"  {path.name}: starts {t:6.2f} s, gain {gain:+.1f} dB")
        t += duration(path)
    joined = "".join(f"[{i}:v][a{i}]" for i in range(len(scenes)))
    graph = ";".join(chains) + f";{joined}concat=n={len(scenes)}:v=1:a=1[v][a0];[a0]alimiter=limit=0.95[a]"
    out = CUT / f"stitched-{first}-{last}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out)], check=True)
    print(f"Wrote {out}: {duration(out):.1f} s")


if __name__ == "__main__":
    main()
