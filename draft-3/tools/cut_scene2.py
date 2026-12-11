#!/usr/bin/env python3
"""Cut draft 3's scene 2 (the job interview, draft-3/scene-2.md) into one video.

  python3 draft-3/tools/cut_scene2.py      # -> draft-3/cut/scene-2.mp4

It uses the part builder and UI helpers from cut_scene1.py. New clips are in
draft-3/out/scene-2/; the boarding shot 3B is draft 1's. Added here, not by FLUX: Sabine's three
off-screen lines (the same ElevenLabs voice as the opening, unfiltered because she is in the room)
the caption, and the title card over a city view of Hamburg that leads into the all-hands (Voss's voice arrives over it). Klaus's two lines are in his one voice (voice.py; run it first). 3A-1 starts and ends on the same keyframe, so it is played again from the top for
as long as her first question needs.
Not yet in: the pen click, music.
"""
import importlib.util
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import cut_scene1 as A

HERE = Path(__file__).resolve().parent
SCENE = A.D3 / "out/scene-2"
OUT = A.D3 / "cut/scene-2.mp4"
A.PARTS = A.BUILD / "scene-2"

Q1 = "So, Klaus. Tell me about your background."
Q2 = "Does this include hostile acquisitions?"
Q3 = "…Great. When can you start?"
BRIDGE = "…the strongest start to a year in our company's history."   # Voss on the all-hands PA, over the cut to scene 3
CAPTION = "SEVEN MONTHS EARLIER"
# After "When can you start?": a title card over a city view of Hamburg (KF-3H, a FLUX still, darkened, with a slow
# push in), four lines, and Voss's voice from the all-hands arrives over it. (First a brick card like HAMBURG, 10 Dec;
# before that his voice came in over the end of the interview itself.)
CITY = SCENE / "keyframes/KF-3H.jpg"
CARD = [("HAMBURG, GERMANY", 112, 24), ("ALL-HANDS CORPORATE MEETING", 60, 12), ("HANSA GLOBAL HEADQUARTERS", 60, 12),
        ("PRESENT DAY", 60, 12)]
CARD_LEAD = 1.9        # the card alone, before Voss's voice arrives: four lines to read
CARD_DIM = 0.55        # how much of the city's brightness is left behind the letters
QUESTION_HOLD = 1.2    # Klaus's still face held this long, so the paint starts only when her question is finished
RED = (200, 16, 46)    # Hamburg's flag red: the caption's bar
ANSWER_ENDS = 3.75     # 3A-2 take 2, George's read fitted to his mouth: "...and divestitures." is over
BACK_IN = 0.0          # where the cut back enters 3C
EXCLUSIVELY_ENDS = 1.45  # 3C, George's read fitted to his mouth: "Almost exclusively." is over


def clip(name, take=1):
    return SCENE / "video" / f"{name}.draft{'' if take == 1 else f'.{take}'}.mp4"


def dubbed(name):
    """The clip with Klaus in his one voice (voice.py)."""
    return SCENE / "dub" / f"{name}.mp4"


def voices():
    spec = importlib.util.spec_from_file_location("dub_d2", A.D2 / "cut/dub.py")
    dub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dub)
    dub.VOICE = SCENE / "voice"
    say = "--say" in sys.argv
    dub.CAST["Voss"]["voice_id"] = "cjVigY5qzO86Huf0OWal"   # as in tools/voice.py
    return [dub.voice_line("Sabine", q, "3A", say) for q in (Q1, Q2, Q3)] + [dub.voice_line("Voss", BRIDGE, "4A", say, seed=1)]


def caption():
    """SEVEN MONTHS EARLIER: large spaced capitals on a dark plate with a red bar, lower left (the desk below is white)."""
    A.UI.mkdir(exist_ok=True)
    img = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    draw, f, gap = ImageDraw.Draw(img), A.font(64, bold=True), 12
    width = sum(draw.textlength(c, font=f) + gap for c in CAPTION) - gap
    x, y = 96, A.H - 110
    draw.rectangle((x - 44, y - 84, x + width + 40, y + 34), fill=(0, 0, 0, 215))
    draw.rectangle((x - 44, y - 84, x - 30, y + 34), fill=RED + (255,))
    for c in CAPTION:
        draw.text((x, y), c, font=f, fill="white", anchor="ls")
        x += draw.textlength(c, font=f) + gap
    img.save(A.UI / "caption-scene-2.png")


def city_card(i, length):
    """The card: the city view, dimmed, pushing in slowly; the four lines centred on it, white with a soft shadow."""
    text = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    y = A.H / 2 - sum(size * 1.5 for _, size, _ in CARD) / 2
    for line, size, gap in CARD:
        f = A.font(size, bold=True)
        d = ImageDraw.Draw(text)
        widths = [d.textlength(c, font=f) + gap for c in line]
        x = (A.W - sum(widths) + gap) / 2
        for c, cw in zip(line, widths):
            ImageDraw.Draw(shadow).text((x + 3, y + size * 0.75 + 4), c, font=f, fill=(0, 0, 0, 230), anchor="lm")
            d.text((x, y + size * 0.75), c, font=f, fill="white", anchor="lm")
            x += cw
        y += size * 1.5
        if line == CARD[0][0]:                              # a red rule under the place name
            ImageDraw.Draw(text).rectangle((A.W / 2 - 90, y - 4, A.W / 2 + 90, y + 2), fill=RED + (255,))
            y += 22
    from PIL import ImageFilter
    over = Image.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(5)), text)
    png = A.PARTS / "allhands-text.png"
    over.save(png)
    out = A.PARTS / f"{i:02d}.mov"
    n = int(round(length * A.FPS))
    A.ff("-loop", "1", "-t", length, "-i", CITY, "-i", png, "-f", "lavfi", "-t", length, "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex",
         f"[0:v]scale=3840:2160,zoompan=z='1+0.06*on/{n}':d=1:s={A.W}x{A.H}:fps={A.FPS}:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2',"
         f"eq=brightness=-0.02:saturation=0.9,colorchannelmixer=rr={CARD_DIM}:gg={CARD_DIM}:bb={CARD_DIM}[bg];"
         f"[bg][1:v]overlay=0:0,scale=in_range=full:out_range=tv,setsar=1,format=yuv420p[v]",   # the same range and shape as
         # the clips' parts: a still's full-range frames mid-file made the stitch's filters reset and drop 48 s
         "-map", "[v]", "-map", "2:a", "-t", length, "-c:v", "libx264", "-crf", "18", "-color_range", "tv",
         "-c:a", "pcm_s16le", out)
    return out


def main():
    q1, q2, q3, bridge = voices()
    caption()
    A.PARTS.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()

    listen = 0.2 + A.duration(q1) + 0.3                # her question, with a breath each side
    first = min(listen, 5.0)
    cut = [("full", (clip("3A-1"), 0, first), ("clip", None, 0.6), {"ui": "caption-scene-2"})]
    if listen > first:
        cut.append(("full", (clip("3A-1"), 0, listen - first), ("clip", None, 0.6), {}))
    cut += [
        # his answer; her follow-up plays over his still face, held until she has finished (the paint came 1-2 s too soon)
        ("full", (dubbed("3A-2"), 0, 5.0 + QUESTION_HOLD), "clip", {"mark": "answer", "hold": QUESTION_HOLD}),
        # take 3: the paint spreads outward from Klaus, 1.3x, under the end of her question; the desk is covered by 4.2 s
        ("full", (clip("3T", 3), 1.0, 4.25), "clip", {"mark": "paint", "speed": 1.3}),
        ("full", (A.D1 / "out/video/3B.draft.mp4", 0, 3.6), "clip", {}),          # starts early and runs long: about 5 s from her question to his answer
        ("full", (dubbed("3C"), BACK_IN, 5.0), "clip", {"mark": "back"}),         # "Almost exclusively."; the sip; "When can you start?"
        ("city", (None, 0, CARD_LEAD + A.duration(bridge) + 0.05), None, {"mark": "card"}),   # the card; Voss arrives over it
    ]
    parts, marks, t = [], {}, 0.0
    for i, (layout, picture, sound, extra) in enumerate(cut):
        length = A.snap((picture[2] - picture[1]) / extra.get("speed", 1))
        if "mark" in extra:
            marks[extra["mark"]] = t
        parts.append(city_card(i, length) if layout == "city" else A.part(i, layout, picture, sound, extra, length))
        t += length

    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)

    ms = lambda s: int(round(s * 1000))
    at = {"q1": 0.2, "q2": marks["answer"] + ANSWER_ENDS + 0.2, "q3": marks["back"] + EXCLUSIVELY_ENDS - BACK_IN + 0.3}
    at["bridge"] = t - A.duration(bridge) - 0.05             # ends on the cut
    pa = "highpass=f=140,lowpass=f=7500,aecho=0.8:0.5:50|110:0.22|0.12"
    graph = (f"[1:a]adelay={ms(at['q1'])}:all=1[a1];[2:a]adelay={ms(at['q2'])}:all=1[a2];"
             f"[3:a]adelay={ms(at['q3'])}:all=1[a3];[4:a]{pa},adelay={ms(at['bridge'])}:all=1[a4];"
             f"[0:a][a1][a2][a3][a4]amix=inputs=5:normalize=0:duration=first,alimiter=limit=0.95[a]")
    A.ff("-i", joined, "-i", q1, "-i", q2, "-i", q3, "-i", bridge, "-filter_complex", graph + ";[0:v]setsar=1,format=yuv420p[v]",
         "-map", "[v]", "-map", "[a]",           # the picture is encoded again, so the card and the clips are one uniform stream
         "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {t:.1f} s, {len(cut)} shots")
    for name, when in {**at, **marks}.items():
        print(f"  {name:8s} {when:6.2f} s")
    print(f"  her lines run {A.duration(q1):.1f}, {A.duration(q2):.1f} and {A.duration(q3):.1f} s")


if __name__ == "__main__":
    main()
