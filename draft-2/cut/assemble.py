#!/usr/bin/env python3
"""Cut draft 2 (v7) into a single video.

  python3 draft-2/cut/assemble.py          # rough cut -> draft-2/cut/rough-v7.mp4

Each row is (shot, take, in, out) in seconds, optionally followed by a dict of options:
  xfade: s          crossfade from the previous shot over s seconds (picture and sound)
  zoom: z, cx, cy   punch in by z, with the crop centred at (cx, cy) as fractions of the frame
  fade_out: s       fade picture and sound to black over the last s seconds
take "d1" reads draft 1's enhanced clip (draft-1/out/video/NAME.mp4). A number reads draft 2's
take: its dub mix out/dub/SHOT.tN.mp4 when there is one (dub.py; FLUX's audio with only the ticked
lines dubbed), otherwise the draft out/video/SHOT.draft[.N].mp4. Out points past a clip's end are
clamped. Every shot is fitted into 1920x1080: 21:9 is letterboxed, 16:9 fills the frame.
Not yet in: music, the burp, voice-over for 1A and 5C, the call UI, the lower third, slides,
the invoice insert, and the 7A widening to 21:9.
"""
import importlib.util
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
D2 = HERE.parent
D1 = D2.parent / "draft-1"
# Draft 1's cutting tools, loaded under their own name (this file is also called assemble.py).
_spec = importlib.util.spec_from_file_location("assemble_d1", D1 / "cut/assemble.py")
_d1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d1)
VF, join, snap, zoom_filter = _d1.VF, _d1.join, _d1.snap, _d1.zoom_filter

# Takes: Brendan's ticks on the dub page where he made them; otherwise the best Keep from the grades
# (4B uses take 1 because he ticked it; 5C, 8F and 9B use their pass 2 takes).
ROUGH = [
    # Scene 1: the legend
    ("1A", "d1", 1, 6), ("1B", "d1", 3, 6.5), ("1C", 2, 0, 5),
    # Scene 2: the office
    ("2A", 1, 0, 5), ("2B", 1, 0, 6), ("2C", 1, 0, 6), ("2D", 1, 0, 6), ("2E", 1, 0, 5),
    # Scene 3: meet Klaus
    ("3A", "d1", 0, 6.5), ("T1", 2, 0, 5), ("3B", "d1", 0, 3), ("3A", "d1", 8.5, 10),
    # Scene 4: record profits
    ("4A", "d1", 0, 3.5), ("4B", 1, 0, 4.2), ("4C", 1, 0, 5), ("4D", 1, 0, 5),
    ("4G", 1, 0, 6), ("4H", 1, 0, 6), ("4E", 1, 0, 4.8), ("4F", 1, 0, 7),
    # Scene 5: the list
    ("5A-1", 2, 0, 6), ("5A-2", 2, 0, 4.5), ("5B", "d1", 1, 4), ("5D", 1, 0, 5),
    ("T2", "d1", 1, 3), ("5C", 4, 0, 3.8, {"xfade": 0.4}),
    # Scene 6: the bargain
    ("6A", "d1", 0, 4), ("6B", "d1", 0, 8), ("6C", "d1", 0, 6), ("6D", 1, 0, 8),
    # Scene 7: the plan
    ("7A", 1, 0, 5), ("7B", 1, 0, 6),
    # Scene 8: the offsite
    ("8A", 1, 0, 3.5), ("8B", 1, 0, 5), ("8C-1", 1, 0, 5), ("8C-2", 1, 0, 5), ("8D", 2, 0, 6),
    ("8E", 2, 0, 5), ("8F", 4, 0, 6), ("8G", 2, 0, 5), ("8H", 1, 0, 5),
    # Scene 9: the invoice
    ("9A", 1, 0, 5), ("9B", 4, 0, 6), ("9C", 1, 0, 5), ("9D", 2, 0, 5, {"fade_out": 0.3}),
    ("TITLE", None, 0, 4),
]


def source(shot, take):
    if take == "d1":   # draft 1's enhanced clip, or its draft where it was never enhanced
        final = D1 / "out/video" / f"{shot}.mp4"
        return final if final.exists() else D1 / "out/video" / f"{shot}.draft.mp4"
    mix = D2 / "out/dub" / f"{shot}.t{take}.mp4"
    return mix if mix.exists() else D2 / "out/video" / f"{shot}.draft{'' if take == 1 else f'.{take}'}.mp4"


def duration(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(path)]))


def rows():
    for shot, take, t0, t1, *rest in ROUGH:
        o = dict(rest[0]) if rest else {}
        if shot != "TITLE":
            t1 = min(t1, duration(source(shot, take)) - 0.05)
        for k in ("xfade", "fade_out"):
            if k in o:
                o[k] = snap(o[k])
        yield shot, take, snap(t0), snap(t1), o


def part(tmp, i, shot, take, t0, t1, o):
    out = tmp / f"{i:02d}.mp4"
    dur = t1 - t0
    vfade = afade = ""
    if "fade_out" in o:
        f = o["fade_out"]
        vfade, afade = f",fade=t=out:st={dur - f}:d={f}", f",afade=t=out:st={dur - f}:d={f}"
    enc = ["-c:v", "libx264", "-crf", "18", "-color_range", "tv", "-c:a", "aac", str(out)]
    if shot == "TITLE":
        img = D1 / "storyboard/frames/42-TITLE.jpg"
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(dur), "-i", str(img),
               "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
               "-vf", "scale=in_range=pc:out_range=tv," + VF + vfade, "-shortest", *enc]
    else:
        vf = (zoom_filter(o) if "zoom" in o else "") + VF + vfade
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(dur), "-i", str(source(shot, take)),
               "-vf", vf, "-af", "aresample=48000,aformat=channel_layouts=stereo" + afade, *enc]
    subprocess.run(cmd, check=True)
    return out


def main():
    edl = list(rows())
    tmp = HERE / "parts-rough"
    tmp.mkdir(exist_ok=True)
    for old in tmp.glob("[0-9][0-9].mp4"):
        old.unlink()
    parts = [part(tmp, i, *row) for i, row in enumerate(edl)]
    durs = [t1 - t0 for _, _, t0, t1, _ in edl]
    xfades = [o.get("xfade", 0) if i else 0 for i, (*_, o) in enumerate(edl)]
    out = HERE / "rough-v7.mp4"
    total = join(parts, durs, xfades, out)
    dubbed = sorted({f"{s} t{t}" for s, t, *_ in edl if t not in ("d1", None) and (D2 / "out/dub" / f"{s}.t{t}.mp4").exists()})
    print(f"Wrote {out}: {total:.1f} s, {len(edl)} shots; dub mixes used for {len(dubbed)}")


if __name__ == "__main__":
    main()
