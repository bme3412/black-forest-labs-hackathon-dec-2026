#!/usr/bin/env python3
"""Cut draft 3's scene 5 (the bargain, draft-3/scene-5.md) into one video.

  python3 draft-3/tools/cut_scene5.py      # -> draft-3/cut/scene-5.mp4

Reused: draft 1's 6C (Sabine at the HR desk) and draft 2's 6D
take 1 (Klaus at the desk; its "And my crew?" is cut out). New, in out/scene-5/video/: 6S (he stands and
walks out, from 6D's last frame), 6R (the corridor: the eleven fall in; split around 6V) and 6V take 2
(Voss on the phone, first 4 s).
Added here: Sabine's two lines and Voss's one, in their ElevenLabs voices (draft 2's dub.py), and a
faint, far-off echo of the opening's "STÖRTEBEKER!" roar under the fall-in. Klaus says nothing.
"""
import importlib.util

import cut_scene1 as A
import roar

SCENE = A.D3 / "out/scene-5"
OUT = A.D3 / "cut/scene-5.mp4"
A.PARTS = A.BUILD / "scene-5"
ROAR = A.SCENE / "sfx/roar.wav"     # scene 1's roar (tools/roar.py)

OFFER = "We're pleased to offer you a very generous exit package..."
JUST_YOU = "...Just you."
VOSS_LINE = "No, no. It's all handled."

ROOM = SCENE / "sfx/office-day.wav"   # ElevenLabs sound effect, cached: under the office rows that have no sound of their own
ROOM_TONE = ("A quiet modern open-plan office in the morning: air-conditioning hum, distant muffled keyboards and a phone "
             "ringing far away, no voices")
ROOM_GAIN = 0.45
ECHO_IN = 2.6       # into 6R: the first box goes down, the roar starts far away
ECHO_GAIN = 0.22


def d3(name, take=1):
    return SCENE / "video" / f"{name}.draft{'' if take == 1 else f'.{take}'}.mp4"


D1_6C = A.ROOT / "draft-1/out/video/6C.mp4"   # the 1400 flashback (draft 1 6A/6B) was cut 10 Dec
D2_6D = A.D2 / "out/video/6D.draft.mp4"

# (layout, picture (src, in, out), sound, extra); "line" = (text key, offset into the row)
CUT = [
    ("full", (D1_6C, 0.3, 3.9), None, {"line": ("offer", 0.6)}),   # she slides the letter: "We're pleased..."
    ("full", (D1_6C, 3.9, 6.0), None, {"line": ("justyou", 0.9)}),                      # a beat, then "...Just you." (the 1400 flashback was cut here, 10 Dec)
    ("full", (D2_6D, 0.0, 1.0), (D2_6D, 3.6, 1.0), {}),                                  # he looks at the letter (its own sound
                                                                                         # from 3.6 s: "And my crew?" starts at 1.0 s)
    ("full", (D2_6D, 4.6, 8.0), "clip", {}),                                             # looks back at the eleven; slides it back
    ("full", (d3("6S"), 0.0, 5.5), "clip", {}),                                          # stands, walks out
    ("full", (d3("6R"), 0.0, 5.5), "clip", {"mark": "corridor"}),                        # past the eleven; they fall in
    ("full", (d3("6V", 2), 0.0, 4.0), None, {"line": ("voss", 0.5)}),                    # Voss laughs on, his back to the glass (take 2;
                                                                                         # past 4 s the line grows and the desk changes)
    ("full", (d3("6R"), 5.5, 8.0), "clip", {}),                                          # the twelve walk on
]


def voices():
    spec = importlib.util.spec_from_file_location("dub_d2", A.D2 / "cut/dub.py")
    dub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dub)
    dub.VOICE = SCENE / "voice"
    v = lambda who, text: dub.voice_line(who, text, "6C", False)
    return {"offer": v("Sabine", OFFER), "justyou": v("Sabine", JUST_YOU), "voss": v("Voss", VOSS_LINE)}


def main():
    lines = voices()
    for k, f in lines.items():
        print(f"  {k}: {A.duration(f):.2f} s")
    A.PARTS.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    parts, marks, at, t = [], {}, [], 0.0
    for i, (layout, picture, sound, extra) in enumerate(CUT):
        if "mark" in extra:
            marks[extra["mark"]] = t
        if "line" in extra:
            key, off = extra["line"]
            at.append((key, t + off))
        length = A.snap(picture[2] - picture[1])
        if sound == "clip" and "gain" in extra:
            sound = ("clip", 0, extra["gain"])
        parts.append(A.part(i, layout, picture, sound, extra, length))
        t += length

    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)

    inputs, chains, mix = ["-i", joined], [], ["[0:a]"]
    for n, (key, start) in enumerate(at, 1):
        inputs += ["-i", lines[key]]
        fx = ""
        chains.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,{fx}volume=1.1,adelay={int(start * 1000)}:all=1[l{n}]")
        mix.append(f"[l{n}]")
    r = len(at) + 1
    inputs += ["-i", ROAR]
    e0 = marks["corridor"] + ECHO_IN
    length = 7.0
    chains.append(f"[{r}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=1.7:{1.7 + length},asetpts=PTS-STARTPTS,"
                  f"lowpass=f=1800,highpass=f=180,aecho=0.8:0.7:400|900:0.5|0.35,volume={ECHO_GAIN},"
                  f"afade=t=in:d=2.0,afade=t=out:st={length - 3.0}:d=3.0,adelay={int(e0 * 1000)}:all=1[echo]")
    mix.append("[echo]")
    room = roar.fetch("https://api.elevenlabs.io/v1/sound-generation",
                      {"text": ROOM_TONE, "duration_seconds": 12, "prompt_influence": 0.6}, ROOM)
    inputs += ["-i", room]
    chains.append(f"[{r + 1}:a]aresample=48000,aformat=channel_layouts=stereo,aloop=loop=-1:size=2e9,atrim=0:{t:.2f},volume={ROOM_GAIN}[room]")
    mix.append("[room]")
    graph = ";".join(chains) + f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,alimiter=limit=0.95[a]"
    A.ff(*inputs, "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {t:.1f} s, {len(CUT)} shots; corridor at {marks['corridor']:.1f} s, echo from {e0:.1f} s")


if __name__ == "__main__":
    main()
