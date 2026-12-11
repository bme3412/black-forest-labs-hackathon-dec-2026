#!/usr/bin/env python3
"""Cut draft 3's scene 7, the plan (draft-3/scene-6.md), into one video.

  python3 draft-3/tools/cut_scene6.py      # -> draft-3/cut/scene-6.mp4

Run tools/voice.py first: it gives Anna her voice and Klaus his in 7E and 7F (out/scene-6/dub/).
New clips, in out/scene-6/video/: 7E (the pavement, "So we all lost our jobs..." / "No. Mutinies get you
hanged."), 7F ("Then what?", the phone buzzes, Klaus takes it) and 7K take 2 (close on Klaus reading;
the smile). 7P, the phone insert, is a still (KF-7P) with the calendar reminder drawn on its blank screen
here, so the text is exact, and a slow push in. 7K is 21:9, so the frame opens there.
Klaus's last line, "Friday. We sail.", plays over the end of 7K as the smile peaks, its pause tightened;
FLUX never moved his mouth for it (7K takes 1 and 2), so it plays as his thought. The scene ends on his face.
Under it all: a windy harbour-front bed (ElevenLabs sound effect). Music: the theme (out/scene-6/music/theme-1.mp3)
comes in on the 21:9 close-up and its melody lands just after "We sail."; the street part of the scene stays dry.
"""
from PIL import Image, ImageDraw, ImageFilter

import cut_scene1 as A
import roar
import voice

SCENE = A.D3 / "out/scene-6"
OUT = A.D3 / "cut/scene-6.mp4"
A.PARTS = A.BUILD / "scene-6"
KF_7P = SCENE / "keyframes/KF-7P.jpg"
SCREEN = [(1024, 172), (1240, 180), (1150, 745), (921, 717)]   # the phone's blank screen in KF-7P (1920x1080): TL, TR, BR, BL
PUSH = 3.0                    # the insert's length; it pushes in from 1.0x to PUSH_TO
PUSH_TO = 1.18
DISSOLVE = 0.7               # the match dissolve on his face, 7K into 7S
FRIDAY_AT = 3.5               # "Friday." this far into 7K, on the smile
SAIL_AT = 1.5                 # "We sail." this far into 7S, as the pull-back starts
SAIL_SPLIT = 1.2              # the read's pause: "Friday." before it, "We sail." (from 1.48 s) after
WIND = SCENE / "sfx/harbour-wind.wav"
WIND_TEXT = "Strong wind on a city harbour front on a grey morning, seagulls, distant ship horn, flags flapping, no voices"
WIND_GAIN = 0.35
THEME = SCENE / "music/theme-1.mp3"   # ElevenLabs music, generated 10 Dec: a drum hit at 7.0 s, the full melody from 13.0 s
THEME_FULL = 13.0             # in the theme: where the melody comes in
THEME_AFTER = 0.9             # the melody lands this long after "We sail." starts: the words first, then the answer
THEME_GAIN = 0.55
THEME_DIP = 0.45              # the theme dips by this much under his two words

REMINDER = [("CALENDAR · now", 24, False, (110, 110, 118)),
            ("Reminder", 30, False, (40, 40, 46)),
            ("EXECUTIVE", 58, True, (12, 12, 16)),
            ("OFFSITE", 58, True, (12, 12, 16)),
            ("", 20, False, (0, 0, 0)),
            ("Fri 09:00", 40, True, (12, 12, 16)),
            ("aboard MY SYNERGY", 36, False, (30, 30, 36)),
            ("", 20, False, (0, 0, 0)),
            ("Board + CEO only", 32, False, (60, 60, 66)),
            ("No staff", 32, True, (190, 40, 40))]   # was "Catering: unconfirmed" until the boarding replaced the catering plan


def clip(name, take=1):
    return SCENE / "video" / f"{name}.draft{'' if take == 1 else f'.{take}'}.mp4"


def dubbed(name):
    return SCENE / "dub" / f"{name}.mp4"


def phone_still():
    """KF-7P with the reminder drawn on its blank screen, perspective-fitted to the screen's corners."""
    w, h = 520, 1040                                     # the screen, upright, before the warp
    card = Image.new("RGB", (w, h), (246, 246, 248))
    d = ImageDraw.Draw(card)
    d.text((40, 36), "09:41", font=A.font(34, True), fill=(20, 20, 24))
    d.rounded_rectangle((26, 150, w - 26, 830), radius=34, fill=(255, 255, 255), outline=(222, 222, 228), width=2)
    y = 196
    for text, size, bold, colour in REMINDER:
        if text:
            d.text((62, y), text, font=A.font(size, bold), fill=colour)
        y += int(size * 1.35)
    base = Image.open(KF_7P).convert("RGB")
    coeffs = A.perspective(SCREEN, [(0, 0), (w, 0), (w, h), (0, h)])
    warped = card.transform(base.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    mask = Image.new("L", (w, h), 255).transform(base.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    warped = warped.filter(ImageFilter.GaussianBlur(0.7))           # sit it in the picture's softness
    base.paste(warped, (0, 0), mask.filter(ImageFilter.GaussianBlur(1.2)))
    out = A.PARTS / "7P.png"
    base.save(out)
    return out


def push(i, still, length):
    """The insert: a slow push in on the phone, no sound of its own."""
    out = A.PARTS / f"{i:02d}.mov"
    n = int(round(length * A.FPS))
    cx, cy = 1085 / 1920, 460 / 1080                     # the screen's centre
    z = f"1+{PUSH_TO - 1}*on/{n}"
    A.ff("-loop", "1", "-t", length, "-i", still, "-f", "lavfi", "-t", length, "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex",
         f"[0:v]scale=3840:2160,zoompan=z='{z}':d=1:s=1920x1080:fps={A.FPS}:"
         f"x='iw*{cx}-iw/zoom/2':y='ih*{cy}-ih/zoom/2',{A.FIT},setsar=1,format=yuv420p[v]",
         "-map", "[v]", "-map", "1:a", "-t", length, "-c:v", "libx264", "-crf", "18", "-c:a", "pcm_s16le", out)
    return out


CUT = [
    ("full", (dubbed("7E"), 0.0, 8.0), "clip", {}),                 # "So we all lost our jobs..." / "No. Mutinies get you hanged."
    ("full", (dubbed("7F"), 0.0, 8.0), "clip", {}),                 # "Then what?" ... the phone ... he takes it
    ("insert", (None, 0, PUSH), None, {}),                          # the reminder
    ("match", (clip("7K", 2), 0.0, 5.0), "clip", {}),               # 21:9: he reads; the smile; "Friday."
    ("full", (clip("7S"), 0.0, 6.0), "clip", {}),                   # dissolved in on his face: 1400, the cog under sail; "We sail."
]


def main():
    A.PARTS.mkdir(parents=True, exist_ok=True)
    A.UI.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    parts, marks, t = [], {}, 0.0
    for i, (layout, picture, sound, extra) in enumerate(CUT):
        if "mark" in extra:
            marks[extra["mark"]] = t
        length = A.snap(picture[2] - picture[1])
        if layout == "insert":
            part = push(i, phone_still(), length)
        elif layout == "match":
            continue                                       # built with the next row: one part, dissolved
        elif CUT[i - 1][0] == "match":
            first = CUT[i - 1]
            l0 = A.snap(first[1][2] - first[1][1])
            marks["smile"] = t
            a = A.part(90, "full", first[1], first[2], first[3], l0)
            b = A.part(91, layout, picture, sound, extra, length)
            part = A.PARTS / f"{i:02d}.mov"
            A.ff("-i", a, "-i", b, "-filter_complex",
                 f"[0:v][1:v]xfade=transition=fade:duration={DISSOLVE}:offset={l0 - DISSOLVE},format=yuv420p[v];"
                 f"[0:a][1:a]acrossfade=d={DISSOLVE}[a]",
                 "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-c:a", "pcm_s16le", part)
            marks["sail"] = t + l0 - DISSOLVE
            length += l0 - DISSOLVE
        else:
            part = A.part(i, layout, picture, sound, extra, length)
        parts.append(part)
        t += length

    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)

    read = voice.shared_read("plan", 1)                   # "Friday. ... We sail."
    line = A.PARTS / "friday-we-sail.wav"                 # the read's two halves, moved onto the smile and the ship
    f_at, s_at = marks["smile"] + FRIDAY_AT, marks["sail"] + SAIL_AT
    A.ff("-i", read, "-filter_complex",
         f"[0:a]atrim=0:{SAIL_SPLIT},asetpts=PTS-STARTPTS,adelay={int(f_at * 1000)}:all=1[f];"
         f"[0:a]atrim={SAIL_SPLIT},asetpts=PTS-STARTPTS,volume=1.6,adelay={int((s_at - 0.28) * 1000)}:all=1[w];"   # "We" is 0.28 s past the split
         f"[f][w]amix=inputs=2:normalize=0[a]", "-map", "[a]", line)
    at = 0.0
    wind = roar.fetch("https://api.elevenlabs.io/v1/sound-generation",
                      {"text": WIND_TEXT, "duration_seconds": 12, "prompt_influence": 0.5}, WIND)
    # The theme: from the 21:9 close-up (its drum hit lands on the cut), quiet under the smile, the melody after "We sail."
    m0 = marks["smile"] - 0.3
    lead = THEME_FULL - (s_at + THEME_AFTER - marks["smile"]) - 0.3
    dip = "*".join(f"(1-{THEME_DIP}*between(t\\,{a - m0:.2f}\\,{b - m0:.2f}))"
                   for a, b in ((f_at - 0.2, f_at + 0.8), (s_at - 0.2, s_at + 0.9)))
    music = (f"[3:a]atrim={lead:.2f}:{lead + t - m0:.2f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
             f"afade=t=in:d=0.3,volume=eval=frame:volume='{THEME_GAIN}*{dip}',afade=t=out:st={t - m0 - 1.2:.2f}:d=1.2,"
             f"adelay={int(m0 * 1000)}:all=1[m];")
    graph = (music +
             f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.15,adelay={int(at * 1000)}:all=1[k];"
             f"[2:a]aresample=48000,aformat=channel_layouts=stereo,aloop=loop=-1:size=2e9,atrim=0:{t:.2f},"
             f"volume={WIND_GAIN},afade=t=out:st={marks['sail']:.2f}:d=1.5[w];"   # the harbour wind gives way to the sea
             f"[0:a][k][w][m]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.95[a]")
    A.ff("-i", joined, "-i", line, "-i", wind, "-i", THEME, "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {t:.1f} s, {len(CUT)} shots; the smile at {marks['smile']:.1f} s, \"Friday.\" {f_at:.1f} s, \"We sail.\" {s_at:.1f} s")


if __name__ == "__main__":
    main()
