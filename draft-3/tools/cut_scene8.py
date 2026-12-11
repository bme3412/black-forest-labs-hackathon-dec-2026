#!/usr/bin/env python3
"""Cut draft 3's scene 9, the plank (draft-3/scene-8.md), into one video.

  python3 draft-3/tools/cut_scene8.py      # -> draft-3/cut/scene-8.mp4

Run tools/voice.py first: it gives Klaus and Voss their voices in 9P-3, 9P-3B and 9P-2 (out/scene-8/dub/).
All six clips are new, in out/scene-8/video/: 9P-1 (the wide: Voss on the plank between the two ships), 9P-3
(Klaus: "Nobody is being cut. You're being invited to explore other opportunities."), 9P-2 (Voss: "Klaus. Can we
take this offline?"), 9P-3B (Klaus: "Thank you, Voss. I love your passion.", the nod to Anna), 9P-4 take 2 (Anna tips
the plank; the splash) and 9P-5 (Anna sips champagne). No music.
"""
import cut_scene1 as A

SCENE = A.D3 / "out/scene-8"
OUT = A.D3 / "cut/scene-8.mp4"
A.PARTS = A.BUILD / "scene-8"


def clip(name, take=1):
    return SCENE / "video" / f"{name}.draft{'' if take == 1 else f'.{take}'}.mp4"


def dubbed(name):
    return SCENE / "dub" / f"{name}.mp4"


HUSH = (3.4, 0.15)            # in 9P-2: FLUX's murmur while he looks down, before his line; until when, and what is left of it
QUIET_9P2 = A.BUILD / "scene-8" / "9P-2.quiet.mov"

# (layout, picture (src, in, out), sound, extra). The sound's third item is the clip's own level.
CUT = [
    ("full", (clip("9P-1"), 0.0, 4.0), ("clip", 0, 3.0), {}),         # the plank between the ships; Voss on it
    ("full", (dubbed("9P-3"), 0.0, 7.6), ("clip", 0, 0.8), {}),         # "Nobody is being cut. ... other opportunities."
    ("full", (QUIET_9P2, 0.8, 6.0), ("clip", 0, 1.6), {}),         # he looks down: "Klaus. Can we take this offline?"
    ("full", (dubbed("9P-3B"), 0.0, 4.6), ("clip", 0, 0.8), {}),         # "Thank you, Voss. I love your passion."; the nod to Anna
    # take 2, from KF-9P-4: in take 1 Klaus stood on the plank's end and fell in with Voss
    ("full", (clip("9P-4", 2), 0.3, 6.0), "clip", {}),         # Anna shoves the plank off the deck; Voss drops; the splash
    ("full", (clip("9P-5"), 0.5, 5.0), ("clip", 0, 6.0), {}),         # she sips
]


def main():
    A.PARTS.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    until, left = HUSH
    A.ff("-i", dubbed("9P-2"), "-af", f"volume=eval=frame:volume='{left}+{1 - left}*clip((t-{until})/0.15\\,0\\,1)'",
         "-c:v", "copy", "-c:a", "pcm_s16le", QUIET_9P2)
    parts, t = [], 0.0
    for i, (layout, picture, sound, extra) in enumerate(CUT):
        length = A.snap((picture[2] - picture[1]) / extra.get("speed", 1) + extra.get("hold", 0))
        parts.append(A.part(i, layout, picture, sound, extra, length))
        t += length
    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)
    A.ff("-i", joined, "-af", "alimiter=limit=0.95", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {t:.1f} s, {len(CUT)} rows")


if __name__ == "__main__":
    main()
