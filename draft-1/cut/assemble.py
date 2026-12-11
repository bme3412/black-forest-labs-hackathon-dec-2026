#!/usr/bin/env python3
"""Cut the v6 clips into a single video.

  python3 cut/assemble.py            # trailer cut  -> cut/trailer-v6.mp4 (~2:27)
  python3 cut/assemble.py assembly   # long assembly -> cut/assembly-v6.mp4 (~3:20)

Each row is (clip, in, out) in seconds, optionally followed by a dict of options:
  xfade: s          crossfade from the previous shot over s seconds (picture and sound)
  zoom: z, cx, cy   punch in by z, with the crop centred at (cx, cy) as fractions of the frame
  fade_out: s       fade picture and sound to black over the last s seconds
The enhanced clip out/video/NAME.mp4 is used when it exists, otherwise the draft
out/video/NAME.draft.mp4. Every shot is fitted into 1920x1080: 21:9 shots are letterboxed, 16:9
shots fill the frame. Clip audio (dialogue and effects) is kept; music, title design and the
lower third are added in the edit.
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
# Fixes from the v6 frame audit (see "v7 retake" notes in prompts.md for the causes):
#   2B from 2.15 s: drops the bodiless arm that taps the keyboard.
#   T1 runs to 4 s and dissolves in from 3A: his pose differs from 3A's last frame, and the
#     paint now nearly finishes spreading before 3B.
#   Second 4A piece punched in: hides the jump cut where the applause was removed.
#   Second 5A piece from 7.0 s: skips the clip's own wide-to-close cut at 6.96 s.
#   5C dissolves in from T2: the hands do not match.
#   9C from 1.5 s, faded to black: skips the sword and hooded figure popping in.
#   PT split at 4.3 s and punched in: hides the stretched crossed leg; ends at 7.33 s, after
#     "I'm surrounded by them" (which ends at 7.14 s), just as the sip that garbles the mug text begins.
TRAILER = [
    ("1A", 1, 6), ("1B", 3, 8), ("2A", 0, 5), ("2B", 2.15, 6), ("2C", 0, 5),
    ("3A", 0, 6.5), ("T1", 1, 4, {"xfade": 0.5}), ("3B", 0, 3), ("3A", 8.5, 10),
    ("4A", 0, 3.5), ("4A", 6, 10, {"zoom": 1.3, "cx": 0.42, "cy": 0.5}),
    ("4B", 4, 8), ("4C", 0, 3.5), ("4D", 0, 3),
    ("5A", 0, 5), ("5B", 1, 4), ("5A", 7, 8), ("T2", 1, 3), ("5C", 0, 3.5, {"xfade": 0.4}),
    ("6A", 0, 4), ("6B", 0, 8), ("6C", 0, 6), ("6D", 3, 8),
    ("7A", 0, 6),
    ("8A", 0, 2), ("8B", 0, 2), ("8C", 0, 2), ("8D", 0, 3), ("8E", 0, 2),
    ("8F", 0, 3.5), ("8G", 0, 3), ("8H", 1, 4.5), ("8I", 1, 5), ("8J", 1, 5),
    ("9A", 0, 3), ("9B", 0, 2.5), ("9C", 1.5, 5, {"fade_out": 0.75}),
    ("TITLE", 0, 4),
    ("PT", 0, 4.3), ("PT", 4.3, 7.33, {"zoom": 1.5, "cx": 0.42, "cy": 0.33}),
]

FPS = 24
VF = ("scale=1920:1080:force_original_aspect_ratio=decrease,"
      "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,fps=24,format=yuv420p")


def snap(t):
    """Round a time to the 24 fps frame grid, so picture and sound stay the same length."""
    return round(t * FPS) / FPS


def rows(edl):
    """Yield (clip, t0, t1, opts) for rows with or without an options dict, snapped to frames."""
    for row in edl:
        clip, t0, t1, *rest = row
        o = dict(rest[0]) if rest else {}
        for k in ("xfade", "fade_out"):
            if k in o:
                o[k] = snap(o[k])
        yield clip, snap(t0), snap(t1), o


def source(clip):
    final = V / f"{clip}.mp4"
    return final if final.exists() else V / f"{clip}.draft.mp4"


def zoom_filter(o):
    z, cx, cy = o["zoom"], o.get("cx", 0.5), o.get("cy", 0.5)
    return (f"crop=iw/{z}:ih/{z}:'max(0,min(iw-iw/{z},iw*{cx}-iw/{z}/2))':"
            f"'max(0,min(ih-ih/{z},ih*{cy}-ih/{z}/2))',")


def part(tmp, i, clip, t0, t1, o):
    out = tmp / f"{i:02d}.mp4"
    dur = t1 - t0
    vfade = afade = ""
    if "fade_out" in o:
        f = o["fade_out"]
        vfade = f",fade=t=out:st={dur - f}:d={f}"
        afade = f",afade=t=out:st={dur - f}:d={f}"
    enc = ["-c:v", "libx264", "-crf", "18", "-color_range", "tv", "-c:a", "aac", str(out)]
    if clip == "TITLE":
        img = ROOT / "storyboard" / "frames" / "42-TITLE.jpg"
        if not img.exists():
            img = next((ROOT / "storyboard" / "frames").glob("*TITLE.jpg"))
        # The JPG is full range (black = 0); convert so its black matches the clips (16).
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(dur), "-i", str(img),
               "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
               "-vf", "scale=in_range=pc:out_range=tv," + VF + vfade, "-shortest", *enc]
    else:
        vf = (zoom_filter(o) if "zoom" in o else "") + VF + vfade
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(dur), "-i", str(source(clip)),
               "-vf", vf, "-af", "aresample=48000,aformat=channel_layouts=stereo" + afade, *enc]
    subprocess.run(cmd, check=True)
    return out


def join(parts, durs, xfades, out):
    """Join parts: hard cuts with concat, crossfades with xfade/acrossfade."""
    inputs, chains = [], []
    for i, (p, d) in enumerate(zip(parts, durs)):
        inputs += ["-i", str(p)]
        # Pin every input to its exact length so picture and sound never drift apart.
        chains.append(f"[{i}:v]trim=0:{d},setpts=PTS-STARTPTS,settb=AVTB,fps={FPS}[v{i}];"
                      f"[{i}:a]apad,atrim=0:{d},asetpts=PTS-STARTPTS[a{i}]")
    # Group runs of hard cuts; each crossfade starts a new group.
    groups, cur = [], [0]
    for i in range(1, len(parts)):
        if xfades[i]:
            groups.append(cur)
            cur = [i]
        else:
            cur.append(i)
    groups.append(cur)
    labels = []
    for g, members in enumerate(groups):
        ins = "".join(f"[v{i}][a{i}]" for i in members)
        chains.append(f"{ins}concat=n={len(members)}:v=1:a=1[gv{g}][ga{g}]")
        labels.append((f"gv{g}", f"ga{g}", sum(durs[i] for i in members)))
    v, a, total = labels[0]
    for g in range(1, len(groups)):
        x = xfades[groups[g][0]]
        gv, ga, gd = labels[g]
        # xfade starts on the first frame at or after offset: aim just under the frame boundary so
        # rounding can never push the dissolve (and all the picture after it) one frame late.
        chains.append(f"[{v}][{gv}]xfade=transition=fade:duration={x}:offset={total - x - 1e-4:.6f}[xv{g}];"
                      f"[{a}][{ga}]acrossfade=d={x}[xa{g}]")
        v, a, total = f"xv{g}", f"xa{g}", total + gd - x
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(chains),
                    "-map", f"[{v}]", "-map", f"[{a}]",
                    "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-color_range", "tv",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    return total


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "trailer"
    edl = list(rows(ASSEMBLY if name == "assembly" else TRAILER))
    tmp = ROOT / "cut" / f"parts-{name}"
    tmp.mkdir(parents=True, exist_ok=True)
    for old in tmp.glob("[0-9][0-9].mp4"):
        old.unlink()
    parts = [part(tmp, i, *row) for i, row in enumerate(edl)]
    durs = [t1 - t0 for _, t0, t1, _ in edl]
    xfades = [o.get("xfade", 0) if i else 0 for i, (_, _, _, o) in enumerate(edl)]
    (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    out = ROOT / "cut" / f"{name}-v6.mp4"
    total = join(parts, durs, xfades, out)
    finals = sorted({c for c, _, _, _ in edl if c != "TITLE" and (V / f"{c}.mp4").exists()})
    print(f"Wrote {out}: {total:.1f} s, {len(edl)} shots; enhanced: {', '.join(finals) or 'none'}")


if __name__ == "__main__":
    main()
