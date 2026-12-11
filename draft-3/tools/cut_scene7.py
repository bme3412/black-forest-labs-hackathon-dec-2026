#!/usr/bin/env python3
"""Cut draft 3's scene 8, the boarding (draft-3/scene-7.md), into one video.

  python3 draft-3/tools/cut_scene7.py      # -> draft-3/cut/scene-7.mp4

Run tools/voice.py first: it gives Anna, Felix, Klaus and the accountant their voices in 8N, 8T, 8L and 8R
(out/scene-7/dub/). New clips are in out/scene-7/video/. Reused from draft 2: 8B (the sun deck, Voss raises
his glass) and 8F take 4 (the water turns to paint, the cog comes alongside). Draft 2's 8G ("Wait. This is
piracy.") was replaced on 10 Dec by 8V, Voss's longer line to Felix.
Fixed here after the 10 Dec audit: each shot's own sound is levelled (they came out up to 20 dB apart); 8L is
graded cooler to match the grey daylight; the hook
hand-over holds half a second. 8R is take 2 (in take 1 the row talked through the silence), with a murmur in its first 2.6 s turned down.\nThe chase (8F, then 8C, new, filmed from 8F's last frame) is long on purpose: it carries the chase track.
The scene opens on a 3 s card, FRIDAY / PORT OF HAMBURG, over a view of the port.
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import cut_scene1 as A

SCENE = A.D3 / "out/scene-7"
OUT = A.D3 / "cut/scene-7.mp4"
A.PARTS = A.BUILD / "scene-7"


def clip(name):
    return SCENE / "video" / f"{name}.draft.mp4"


def dubbed(name):
    return SCENE / "dub" / f"{name}.mp4"


D2_8B = A.D2 / "out/video/8B.draft.mp4"
D2_8F = A.D2 / "out/video/8F.draft.4.mp4"
D2_8G = A.D2 / "out/dub/8G.t1.mp4"
# The chase track: Brendan's pick from the ElevenLabs music library, "Flash Sale 645 - Streetwear Drop". It plays from
# the cog's first appearance to the hooks, turned down under Anna's line, and stops dead on the first hook.
MUSIC_DIR = SCENE / "music"
MUSIC_GAIN, MUSIC_UNDER = 0.6, 0.3      # over the chase; under the dialogue on the cog's deck
MUSIC_DROP = 14.3             # in the track: the drop, after a 0.8 s break. It lands on the cut to 8C (the cog closing in),
                              # so the break falls as Klaus hands Anna the hook.
COOL = "colorbalance=rs=-0.10:bs=0.10:rm=-0.08:bm=0.08:rh=-0.05:bh=0.06,eq=saturation=0.78:brightness=0.02"
HUSH = (0.0, 2.35, 0.12)      # in 8R take 2: a murmur FLUX put into the silence before "...Arr?"; from, to, what is left of it
QUIET_8R = A.BUILD / "scene-7" / "8R.quiet.mov"
COOL_8L = A.BUILD / "scene-7" / "8L.cool.mov"     # 8L came out in warm evening light; graded to the scene's grey daylight

# The card that opens the scene (10 Dec): FRIDAY in the title card's tall condensed capitals over a grey-morning view
# of the port (KF-8H, a FLUX still, dimmed, pushing in slowly), a red rule, and PORT OF HAMBURG in the spaced capitals
# of the all-hands card. Harbour wind under it.
PORT = SCENE / "keyframes/KF-8H.jpg"
PORT_CARD = 3.0
PORT_DIM = 0.6
PORT_WIND = A.D3 / "out/scene-6/sfx/harbour-wind.wav"


def port_card(i, length):
    text = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0))
    big = ImageFont.truetype(A.TITLE_FONT, 330)
    for layer, fill, off in ((shadow, (0, 0, 0, 235), 6), (text, "white", 0)):
        ImageDraw.Draw(layer).text((A.W / 2 + off, A.H * 0.44 + off), "FRIDAY", font=big, fill=fill, anchor="mm")
    box = text.getbbox()
    d = ImageDraw.Draw(text)
    y = box[3] + 40
    d.rectangle((box[0], y, box[2], y + 6), fill=A.TITLE_RED + (255,))
    line, f, gap = "PORT OF HAMBURG", A.font(64, bold=True), 22
    widths = [d.textlength(c, font=f) + gap for c in line]
    x = (A.W - sum(widths) + gap) / 2
    for c, cw in zip(line, widths):
        ImageDraw.Draw(shadow).text((x + 3, y + 74), c, font=f, fill=(0, 0, 0, 235), anchor="lm")
        d.text((x, y + 70), c, font=f, fill="white", anchor="lm")
        x += cw
    png = A.PARTS / "port-text.png"
    Image.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(6)), text).save(png)
    out = A.PARTS / f"{i:02d}.mov"
    n = int(round(length * A.FPS))
    A.ff("-loop", "1", "-t", length, "-i", PORT, "-i", png, "-t", length, "-i", PORT_WIND,
         "-filter_complex",
         f"[0:v]scale=3840:2160,zoompan=z='1+0.05*on/{n}':d=1:s={A.W}x{A.H}:fps={A.FPS}:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2',"
         f"colorchannelmixer=rr={PORT_DIM}:gg={PORT_DIM}:bb={PORT_DIM}[bg];"
         f"[bg][1:v]overlay=0:0,scale=in_range=full:out_range=tv,{A.FIT},setsar=1,format=yuv420p[v];"
         f"[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.5,afade=t=in:d=0.3,apad,atrim=0:{length}[a]",
         "-map", "[v]", "-map", "[a]", "-t", length, "-c:v", "libx264", "-crf", "18", "-color_range", "tv",
         "-c:a", "pcm_s16le", out)
    return out


# The fourth item is the clip's own sound and its gain: the shots came out at very different levels.
# "speed" plays a row faster; "hold" freezes its last frame.
CUT = [
    ("port", (None, 0, PORT_CARD), None, {}),                     # the card: FRIDAY / PORT OF HAMBURG
    ("full", (D2_8B, 0.5, 3.0), ("clip", 0, 4.0), {}),            # the yacht; Voss raises his glass
    ("full", (D2_8F, 0.5, 6.0), "clip", {"mark": "chase"}),       # from above: the cog appears in the yacht's wake and gives chase
    ("full", (dubbed("8N"), 0.0, 6.0), ("clip", 0, 1.25), {"hold": 0.5, "mark": "deck"}),   # "Klaus... how old are you, exactly?"; the hook
    ("full", (clip("8C"), 0.3, 8.0), "clip", {"mark": "close"}),  # the chase goes on: the cog gains and draws alongside, hull to hull
    ("full", (clip("8K"), 1.0, 4.2), "clip", {"mark": "hooks"}),  # the hooks bite the chrome rail
    ("full", (clip("8S"), 1.5, 6.0), "clip", {}),                 # over the rail; the trolley goes over
    ("full", (dubbed("8T"), 2.4, 5.0), ("clip", 0, 1.2), {}),     # Felix: "Is this the team-building?"
    ("full", (dubbed("8V"), 0.0, 10.0), "clip", {}),             # Voss: "No, Felix. These are aggrieved former employees.
                                                                  # We are paying them to go away. ...They're pirates."
    ("full", (COOL_8L, 1.0, 5.0), ("clip", 0, 0.56), {}),         # Klaus steps aboard: "Finally. Something we agree on."
    ("full", (QUIET_8R, 0.0, 6.0), "clip", {}),                   # the awkward row: "...Arr?" / "Don't."
]


def main():
    A.PARTS.mkdir(parents=True, exist_ok=True)
    for old in A.PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    A.ff("-i", dubbed("8L"), "-vf", COOL, "-c:v", "libx264", "-crf", "14", "-c:a", "pcm_s16le", COOL_8L)
    a, b, left = HUSH
    A.ff("-i", dubbed("8R"), "-af", f"volume=eval=frame:volume='{left}+{1 - left}*clip((t-{b})/0.15\\,0\\,1)'",
         "-c:v", "copy", "-c:a", "pcm_s16le", QUIET_8R)
    parts, marks, t = [], {}, 0.0
    for i, (layout, picture, sound, extra) in enumerate(CUT):
        if "mark" in extra:
            marks[extra["mark"]] = t
        length = A.snap((picture[2] - picture[1]) / extra.get("speed", 1) + extra.get("hold", 0))
        parts.append(port_card(i, length) if layout == "port" else A.part(i, layout, picture, sound, extra, length))
        t += length
    listing = A.PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = A.PARTS / "joined.mov"
    A.ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)
    tracks = sorted(MUSIC_DIR.glob("*645*")) + sorted(MUSIC_DIR.glob("*treetwear*"))
    if tracks:
        m0, m1 = marks["chase"], marks["hooks"] + 0.35                      # the first hook lands about 0.35 s into 8K
        d0, d1 = marks["deck"] - m0, marks["close"] - m0                    # the cog's deck, in music time
        vol = f"{MUSIC_GAIN}-{MUSIC_GAIN - MUSIC_UNDER}*clip(min((t-{d0:.2f})/0.4\\,({d1:.2f}-t)/0.4)\\,0\\,1)"
        lead = MUSIC_DROP - (marks["close"] - m0)                           # where in the track the chase starts
        graph = (f"[1:a]atrim={lead:.2f}:{lead + m1 - m0:.2f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.15,"
                 f"volume=eval=frame:volume='{vol}',adelay={int(m0 * 1000)}:all=1[m];"
                 f"[0:a][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
        # the picture is encoded again, so the card (from a still) and the clips are one uniform stream for the stitch
        A.ff("-i", joined, "-i", tracks[0], "-filter_complex", graph + ";[0:v]setsar=1,format=yuv420p[v]", "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
        note = f"; {tracks[0].name} from {m0:.1f} to {m1:.1f} s"
    else:
        A.ff("-i", joined, "-af", "alimiter=limit=0.95", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
        note = f"; NO MUSIC: put the Streetwear Drop track in {MUSIC_DIR}"
    print(f"Wrote {OUT}: {t:.1f} s, {len(CUT)} rows{note}")


if __name__ == "__main__":
    main()
