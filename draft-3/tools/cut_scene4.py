#!/usr/bin/env python3
"""Cut draft 3's scene 4 (the list, draft-3/scene-4.md) into one video.

  python3 draft-3/tools/cut_scene4.py      # -> draft-3/cut/scene-4.mp4

Run tools/voice.py first: it gives Anna her voice and Klaus his (George) in draft 2's night-office
takes 5A-1, 5A-2 and 5D, in out/scene-4/dub/. New clips are in out/scene-4/video/.
The way into 1400 is a thought zoom, built here: after "You are on it." the camera rushes into
Klaus's painted head, accelerating, his V.O. starts as inner monologue, his face dissolves into the
1400 deck, and the deck pulls back from Anna to the whole crew. Added here too: the V.O. itself,
"I have lost a ship. I have never lost a crew."
Not used: 5T's tear (only its first 1.6 s, the sheet being laid down) and 5X (the palm on the list).
"""
import cut_scene1 as A
import roar
import voice

SCENE = A.D3 / "out/scene-4"
ROOM = SCENE / "sfx/night-office.wav"   # ElevenLabs sound effect, cached: the scene opens on near silence without it
ROOM_TONE = ("An empty open-plan office late at night: low air-conditioning hum, faint computer fans, "
             "a distant fridge buzz, the muffled city and harbour far outside the windows, no voices")
ROOM_GAIN = 0.5
OUT = A.D3 / "cut/scene-4.mp4"
A.PARTS = A.BUILD / "scene-4"

VO = "I have lost a ship. I have never lost a crew."
VO_IN = 0.7        # into the thought zoom: the inner monologue starts as we go in

# The thought zoom: into Klaus's head in 5D, then out of 1400 from Anna to the crew.
ZOOM_IN = dict(t0=1.3, length=2.0, peak=5.0, cx=0.29, cy=0.52, power=2.5)   # accelerating into his temple
ZOOM_OUT = dict(length=5.0, start=3.0, settle=1.8, cx=0.10, cy=0.40)        # decelerating back from Anna
DISSOLVE = 0.5


def clip(name):
    return SCENE / "video" / f"{name}.draft.mp4"


def dubbed(name):
    return SCENE / "dub" / f"{name}.mp4"


def vo_line():
    """Klaus's V.O., part 1 of scene 4's one read (tools/voice.py READS["list"]), in his voice."""
    return voice.shared_read("list", 1)


def zoom(w, h, z, cx, cy):
    """Per-frame zoom (Z is an expression in seconds, s) around (cx, cy), at the source size w x h.
    zoompan keeps the frame size fixed, so the crop centre stays where it is asked to be."""
    s = "(on/24)"
    z = z.replace("t", s)
    return (f"zoompan=z='{z}':d=1:s={w}x{h}:fps=24:"
            f"x='min(max(iw*{cx}-iw/zoom/2\\,0)\\,iw-iw/zoom)':y='min(max(ih*{cy}-ih/zoom/2\\,0)\\,ih-ih/zoom)'")


def thought():
    """5D rushing into Klaus's head, dissolving into 5C pulling back from Anna to the crew. One part,
    built in three passes (zoom in, zoom out, dissolve): one graph doing all three ran out of memory."""
    i, o = ZOOM_IN, ZOOM_OUT
    z_in = f"1+{i['peak'] - 1}*(t/{i['length']})^{i['power']}"
    z_out = f"1+{o['start'] - 1}*(1-min(t/{o['settle']}\\,1))^2"
    zin, zout, out = A.PARTS / "thought-in.mov", A.PARTS / "thought-out.mov", A.PARTS / "thought.mov"
    A.ff("-ss", i["t0"], "-t", i["length"], "-i", dubbed("5D"), "-f", "lavfi", "-t", i["length"], "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", f"[0:v]setpts=PTS-STARTPTS,{zoom(1280, 704, z_in, i['cx'], i['cy'])},{A.FIT},setsar=1[v]",
         "-map", "[v]", "-map", "1:a", "-t", i["length"], "-c:v", "libx264", "-crf", "16", "-c:a", "pcm_s16le", zin)
    A.ff("-t", o["length"], "-i", clip("5C"),
         "-filter_complex", f"[0:v]setpts=PTS-STARTPTS,{zoom(1440, 608, z_out, o['cx'], o['cy'])},{A.FIT},setsar=1[v];"
                            f"[0:a]volume=0.6,aresample=48000,aformat=channel_layouts=stereo[a]",
         "-map", "[v]", "-map", "[a]", "-t", o["length"], "-c:v", "libx264", "-crf", "16", "-c:a", "pcm_s16le", zout)
    A.ff("-i", zin, "-i", zout, "-filter_complex",
         f"[0:v][1:v]xfade=transition=fade:duration={DISSOLVE}:offset={i['length'] - DISSOLVE},format=yuv420p[v];"
         f"[0:a][1:a]acrossfade=d={DISSOLVE}[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-c:a", "pcm_s16le", out)
    return out, i["length"] + o["length"] - DISSOLVE


CUT = [
    ("full", (clip("5M"), 0, 4.5), "clip", {}),                     # Anna's face: night, her monitor
    ("full", (clip("5W"), 0, 6.0), "clip", {}),                     # the empty floor; she prints, the printer wakes
    ("full", (dubbed("5A-1"), 0, 3.6), "clip", {"mark": "anna"}),               # "The executive bonus pool. Forty million."
    ("full", (dubbed("5A-2"), 0, 2.75), "clip", {}),                # "And the eleven salaries that pay for it."
    ("full", (clip("5L"), 0, 5.0), "clip", {}),                     # his finger runs up the list to 1. ANNA WEBER
    ("full", (dubbed("5D"), 0, 1.3), "clip", {}),                   # "You are on it."
    ("full", (clip("5T"), 0, 1.6), "clip", {"zoom": (1.4, 0.6, 0.4)}),   # she lays the exit package beside the list
    ("full", (None, 0, 0), None, {"thought": True, "mark": "thought"}),  # into his head; 1400, his crew
]


def main():
    vo = vo_line()
    A.PARTS.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    parts, marks, t = [], {}, 0.0
    for i, (layout, picture, sound, extra) in enumerate(CUT):
        if "mark" in extra:
            marks[extra["mark"]] = t
        if extra.get("thought"):
            part, length = thought()
        else:
            length = A.snap(picture[2] - picture[1])
            part = A.part(i, layout, picture, sound, extra, length)
        parts.append(part)
        t += length

    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)

    at = marks["thought"] + VO_IN
    room = roar.fetch("https://api.elevenlabs.io/v1/sound-generation",
                      {"text": ROOM_TONE, "duration_seconds": 12, "prompt_influence": 0.6}, ROOM)
    tone = marks["anna"] + 0.5                            # under her face and the empty floor, out under her first line
    graph = (f"[1:a]volume=1.1,adelay={int(at * 1000)}:all=1[vo];"
             f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tone},volume={ROOM_GAIN},"
             f"afade=t=in:d=0.3,afade=t=out:st={tone - 1.0}:d=1.0[rm];"
             f"[0:a][vo][rm]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95[a]")
    A.ff("-i", joined, "-i", vo, "-i", room, "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {t:.1f} s, {len(CUT)} shots; thought zoom at {marks['thought']:.1f} s, V.O. {at:.1f}-{at + A.duration(vo):.1f} s")


if __name__ == "__main__":
    main()
