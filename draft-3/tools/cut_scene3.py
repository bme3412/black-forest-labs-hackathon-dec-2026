#!/usr/bin/env python3
"""Cut draft 3's scene 3 (the all-hands, draft-3/scene-3.md) into one video.

  python3 draft-3/tools/cut_scene3.py      # -> draft-3/cut/scene-3.mp4

Run tools/voice.py first: it gives Klaus (George) and Voss (his draft 2 voice, through the hall's
PA) their lines, in out/scene-3/dub/. Added here, not by FLUX: the RECORD PROFITS slide on the
giant screen in 4A, the word KLAUS on the index card in 4S, and Voss's line introducing Felix,
heard from the PA over the end of 4J and over 4F. The sound bridge into this scene ("...the
strongest start to a year...") is at the end of scene 2.
Voss's medium shots are punched in (VOSS_IN). The WORKFORCE OPTIMIZATION slide is on a two-second cut back to
the wide in the middle of his line, and the lectern camera is shown on the giant screen before the full-frame insert.
"""
import importlib.util
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import cut_scene1 as A

SCENE = A.D3 / "out/scene-3"
OUT = A.D3 / "cut/scene-3.mp4"
A.PARTS = A.BUILD / "scene-3"

FELIX_INTRO = "And leading our transformation, someone very close to me. My son, Felix."
INTRO_AT = 3.0     # into 4J: after "I love the passion" and as he finishes writing
VOSS = "cjVigY5qzO86Huf0OWal"
PA = "highpass=f=140,lowpass=f=7500,aecho=0.8:0.5:50|110:0.22|0.12"

# Where things sit in the output frame (1920x1080; the 1280x704 drafts fill 1920x1056, 12 px down).
SCREEN = (1005, 87, 1480, 332)      # the giant screen in 4A
CARD = (795, 568, -26)              # centre of the index card in 4S, and its angle in degrees
VOSS_IN = {"zoom": (1.5, 0.38, 0.45)}   # punch in on Voss in his medium shot: his head is small in the frame


def clip(name):
    return SCENE / "video" / f"{name}.draft.mp4"


def dubbed(name):
    """The clip with its speaker in one voice (voice.py)."""
    return SCENE / "dub" / f"{name}.mp4"


def intro_line():
    spec = importlib.util.spec_from_file_location("dub_d2", A.D2 / "cut/dub.py")
    dub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dub)
    dub.VOICE = SCENE / "voice"
    dub.CAST["Voss"]["voice_id"] = VOSS
    return dub.voice_line("Voss", FELIX_INTRO, "4F", "--say" in sys.argv, seed=1)


def font(paths, size):
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return A.font(size, bold=True)


def overlays():
    A.UI.mkdir(parents=True, exist_ok=True)
    # The slide, projected: pale, slightly soft, filling the screen.
    x0, y0, x1, y1 = SCREEN
    img = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle(SCREEN, fill=(236, 240, 246, 235))
    cx, h = (x0 + x1) / 2, y1 - y0
    draw.text((cx, y0 + h * 0.38), "RECORD PROFITS", font=A.font(round(h * 0.17), bold=True), fill=(18, 40, 80, 255), anchor="mm")
    draw.text((cx, y0 + h * 0.66), "€2.4 BILLION", font=A.font(round(h * 0.22), bold=True), fill=(18, 40, 80, 255), anchor="mm")
    img.filter(ImageFilter.GaussianBlur(1.2)).save(A.UI / "slide-record.png")
    img = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle(SCREEN, fill=(236, 240, 246, 235))
    draw.text((cx, y0 + h * 0.42), "WORKFORCE", font=A.font(round(h * 0.2), bold=True), fill=(18, 40, 80, 255), anchor="mm")
    draw.text((cx, y0 + h * 0.66), "OPTIMIZATION", font=A.font(round(h * 0.17), bold=True), fill=(18, 40, 80, 255), anchor="mm")
    img.filter(ImageFilter.GaussianBlur(1.2)).save(A.UI / "slide-workforce.png")

    # KLAUS, in pen, on the card.
    hand = font(["/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf",
                 "/System/Library/Fonts/MarkerFelt.ttc", "/System/Library/Fonts/Noteworthy.ttc"], 64)
    word = Image.new("RGBA", (420, 140), (0, 0, 0, 0))
    ImageDraw.Draw(word).text((210, 70), "KLAUS", font=hand, fill=(20, 30, 90, 225), anchor="mm")
    word = word.rotate(CARD[2], resample=Image.BICUBIC, expand=True).filter(ImageFilter.GaussianBlur(0.6))
    img = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    img.alpha_composite(word, (round(CARD[0] - word.width / 2), round(CARD[1] - word.height / 2)))
    img.save(A.UI / "card-klaus.png")


def live_screen(length=1.6):
    """The wide, with the lectern camera (4S, card and all) playing on the giant screen: how Anna sees it."""
    out = A.PARTS / "live-screen.mov"
    x0, y0, x1, y1 = SCREEN
    graph = (f"[0:v]{A.FIT}[wide];[1:v]{A.FIT}[cam];[cam][2:v]overlay=0:0,scale={x1 - x0}:{y1 - y0}[small];"
             f"[wide][small]overlay={x0}:{y0},format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo[a]")
    A.ff("-ss", 2.4, "-t", length, "-i", clip("4A"), "-ss", 0, "-t", length, "-i", clip("4S"), "-i", A.UI / "card-klaus.png",
         "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-t", length, "-c:v", "libx264", "-crf", "18", "-c:a", "pcm_s16le", out)
    return out


CUT = [
    ("full", (dubbed("4A"), 0, 4.9), "clip", {"ui": "slide-record"}),     # applause, "Record profits..."
    ("full", (dubbed("4B"), 0, 4.5), "clip", VOSS_IN),                         # hand on the case: "...responsible stewardship."
    ("full", (clip("4K"), 1.0, 4.0), "clip", {}),                         # Klaus looks at the chest
    ("full", (dubbed("4C"), 0, 1.4), "clip", VOSS_IN),                    # the click: "Which is why..."
    ("full", (clip("4A"), 2.0, 4.0), (dubbed("4C"), 1.4, 1.0), {"ui": "slide-workforce"}),   # the wide, the new slide, his line running on
    ("full", (dubbed("4C"), 3.4, 5.8), "clip", VOSS_IN),                  # "...rightsize."
    ("full", (dubbed("4D"), 0.8, 6.0), "clip", {}),                       # Klaus stands: "The hold is full..."
    ("full", (dubbed("4G"), 0, 5.9), "clip", VOSS_IN),                         # "Nobody is being cut..."
    ("full", (dubbed("4H"), 0, 5.6), "clip", {}),                         # "...standing on a plank." Then a silence.
    ("full", (dubbed("4J"), 0, 5.0), "clip", {**VOSS_IN, "mark": "thanks"}),         # "Thank you, Klaus. I love the passion." He writes.
    ("full", (clip("4F"), 0, 3.4), "clip", {"mark": "felix"}),            # Felix waves; cut before he sits
    ("full", (None, 0, 1.6), "clip", {"live": True}),                     # the giant screen cuts to the lectern camera
    ("full", (clip("4S"), 0, 2.2), "clip", {"ui": "card-klaus"}),         # the lectern camera, full frame: KLAUS
    ("full", (clip("4E"), 0, 4.6), "clip", {}),                           # Anna looks at Klaus; he stares at Felix
]


def main():
    intro = intro_line()
    overlays()
    A.PARTS.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    live = live_screen()
    parts, marks, t = [], {}, 0.0
    for i, (layout, picture, sound, extra) in enumerate(CUT):
        if extra.get("live"):
            picture, extra = (live, 0, picture[2]), {}
        length = A.snap(picture[2] - picture[1])
        if "mark" in extra:
            marks[extra["mark"]] = t
        parts.append(A.part(i, layout, picture, sound, extra, length))
        t += length

    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)

    at = marks["thanks"] + INTRO_AT
    graph = (f"[1:a]{PA},volume=0.9,adelay={int(at * 1000)}:all=1[i];"
             f"[0:a][i]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
    A.ff("-i", joined, "-i", intro, "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {t:.1f} s, {len(CUT)} shots; Felix intro {at:.1f}-{at + A.duration(intro):.1f} s, 4F starts {marks['felix']:.1f} s")


if __name__ == "__main__":
    main()
