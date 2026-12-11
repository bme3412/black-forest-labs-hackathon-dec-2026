#!/usr/bin/env python3
"""Cut draft 3's scene 10, the founders and the end card (draft-3/scene-9.md), into one video.

  python3 draft-3/tools/cut_scene9.py      # -> draft-3/cut/scene-9.mp4

Run tools/voice.py first: it gives Voss his voice on the quay (out/scene-9/dub/10Q.mp4).
The ending (10 Dec, late): Voss on the quay, "Get me the founders."; a match cut, phone to phone, to Hinrich, a
painted merchant by one candle with a smartphone at his ear (10P-1, 10P-2; KF-10P is painted in Voss's pose);
"Störtebeker. We took care of him in 1401. We'll take care of him again. Last time, we let him walk."; he blows
the candle out; then the FIN card, with Brendan's track ("Flash Sale 376 - Product Reveal", ElevenLabs music
library) playing for as long as the card is up.
Hinrich's lines are read here in an old, dry voice (ElevenLabs v3) and laid on where his painted mouth moves; the
clips' own FLUX voices are cut, and only 10P-2's own sound from the breath on is kept.
An earlier version, cut the same day, went to a laptop and a nine-tile video call of painted founders with "Gerhard,
you're on mute": its stills and clips (KF-10-*, KF-10L, 10H-1, 10H-2, 10G) are still in out/scene-9/.
"""
import importlib.util

from PIL import Image

import cut_scene1 as A

SCENE = A.D3 / "out/scene-9"
OUT = A.D3 / "cut/scene-9.mp4"
A.PARTS = A.BUILD / "scene-9"

QUAY = (0.0, 7.0)             # the part of 10Q that is played: it ends on the frame KF-10P was matched to
HINRICH_VOICE = "nPczCjzI2devNBz1zQrb"     # "Brian" from the ElevenLabs library: deep and old
# Hinrich's lines: (text for v3, the clip it is in, where his mouth starts it in that clip)
LINES = [("[very old, dry, unhurried] Störtebeker.", "10P-1", 0.0),
         ("[dry, unhurried] We took care of him in 1401.", "10P-1", 3.8),
         ("[quieter, cold] We'll take care of him again.", "10P-1", 8.1),
         ("[very quiet, cold regret] Last time,", "10P-2", 0.0),
         ("[very quiet, cold regret] we let him walk.", "10P-2", 1.95)]
P1, P2 = (0.0, 10.0), (0.0, 7.0)   # 10P-2 is cut on the breath: FLUX darkens the room after it but leaves the flame burning
BLACK = 1.0                   # black after the breath, before FIN
BREATH = 5.0                  # 10P-2's own sound is let in from here: the phone set down, the breath
MUSIC = SCENE / "music/Flash_Sale_376_-_Product_Reveal.mp3"
MUSIC_GAIN = 0.7
FIN_LEN = 6.0                 # the FIN card, and the music under it (7S, inside the letters, is 6 s long)
FIN_FADE = 1.5
SAIL = A.D3 / "out/scene-6/video/7S.draft.mp4"   # inside the letters: the cog pulling away


def clip(name):
    return SCENE / "video" / f"{name}.draft.mp4"


def hinrich_lines():
    spec = importlib.util.spec_from_file_location("dub_d2", A.D2 / "cut/dub.py")
    dub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dub)
    dub.VOICE = SCENE / "voice"
    dub.CAST["Hinrich"] = {"voice_id": HINRICH_VOICE, "say": "Fred"}
    return [dub.voice_line("Hinrich", text, "10H", False, model="eleven_v3", seed=1) for text, _, _ in LINES]


def main():
    A.PARTS.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    A.UI.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (A.W, A.H), "black").save(A.UI / "black.png")
    reads = hinrich_lines()
    # 10P-2 with its own sound only from the breath on (before that it is FLUX's voice)
    quiet = A.PARTS / "10P-2.quiet.mov"
    A.ff("-i", clip("10P-2"), "-af", f"volume=eval=frame:volume='clip((t-{BREATH})/0.2\\,0\\,1)'", "-c:v", "copy", "-c:a", "pcm_s16le", quiet)
    rows = [("full", (SCENE / "dub/10Q.mp4", *QUAY), "clip", {}),
            ("full", (clip("10P-1"), *P1), None, {}),
            ("full", (quiet, *P2), ("clip", 0, 1.6), {}),
            ("card", ("black", 0, BLACK), None, {})]
    parts, starts, t = [], {}, 0.0
    for i, (layout, picture, sound, extra) in enumerate(rows):
        length = A.snap(picture[2] - picture[1])
        starts[i] = t
        parts.append(A.part(i, layout, picture, sound, extra, length))
        t += length
    t_fin = t
    parts.append(A.title_card(len(rows), SAIL, 0.0, FIN_LEN, title="FIN", credit=("ALL HANDS", ""), tag="fin", width=0.30))
    total = t_fin + FIN_LEN

    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)

    at = [starts[1] + (a - P1[0]) if src == "10P-1" else starts[2] + (a - P2[0]) for _, src, a in LINES]
    inputs, chains, mix = ["-i", joined], [], ["[0:a]"]
    for k, (read, start) in enumerate(zip(reads, at), 1):
        inputs += ["-i", read]
        chains.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,aecho=0.8:0.4:60|140:0.18|0.1,volume=1.5,"   # a stone room
                      f"adelay={int(start * 1000)}:all=1[h{k}]")
        mix.append(f"[h{k}]")
    n = len(reads) + 1
    inputs += ["-i", MUSIC, "-f", "lavfi", "-t", str(total), "-i", "anoisesrc=color=brown:amplitude=0.02"]
    chains.append(f"[{n}:a]atrim=0:{FIN_LEN},aresample=48000,aformat=channel_layouts=stereo,volume={MUSIC_GAIN},"
                  f"afade=t=out:st={FIN_LEN - FIN_FADE}:d={FIN_FADE},adelay={int(t_fin * 1000)}:all=1[mu]")
    chains.append(f"[{n + 1}:a]aresample=48000,aformat=channel_layouts=stereo,lowpass=f=900,"
                  f"volume=eval=frame:volume='between(t\\,{starts[1]}\\,{t_fin - BLACK})'[room]")              # the chamber's air
    mix += ["[mu]", "[room]"]
    graph = (";".join(chains) + f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,alimiter=limit=0.95[a];"
             f"[0:v]setsar=1,format=yuv420p[v]")
    A.ff(*inputs, "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {total:.1f} s; Hinrich from {starts[1]:.1f} s, FIN at {t_fin:.1f} s")
    for (text, _, _), s in zip(LINES, at):
        print(f"  {s:6.2f} s  {text}")


if __name__ == "__main__":
    main()
