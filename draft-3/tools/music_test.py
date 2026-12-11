#!/usr/bin/env python3
"""Music test (10 Dec): one generated theme (out/music/theme-1.mp3, ElevenLabs music) tried in two places.

  python3 draft-3/tools/music_test.py
    -> draft-3/cut/test-music-scene-6.mp4     the plan, with the theme from the 21:9 close-up on
    -> draft-3/cut/test-music-end-title.mp4   a mock-up of the end title: drum hit, STÖRTEBEKER & CO.

The theme: a drum hit at 1.0 s and at 7.0 s (quiet between), the full melody from 13.0 s, a last hit about
26.5 s. Nothing in cut/scene-6.mp4 or the stitched trailer is changed: these are files to listen to.
"""
from PIL import Image, ImageDraw

import cut_scene1 as A

THEME = A.D3 / "out/music/theme-1.mp3"
HIT, FULL = 7.0, 13.0             # in the theme: the second drum hit; where the full melody starts
# Scene 6 (cut/scene-6.mp4): 7K (the frame opens to 21:9) at 19.0 s, "Friday." 22.5 s, "We sail." 24.8 s.
OPEN_AT, SAIL_AT = 19.0, 24.8
AFTER = 0.9                       # the melody comes in this long after "We sail." starts: the words first, then the answer
LINES = [(22.3, 23.3), (24.6, 25.7)]   # the theme dips under his two words
GAIN = 0.55


def scene6():
    src, out = A.D3 / "cut/scene-6.mp4", A.D3 / "cut/test-music-scene-6.mp4"
    length = A.duration(src)
    lead = FULL - (SAIL_AT + AFTER - OPEN_AT)  # theme time at OPEN_AT, so the melody lands just after "We sail."
    start = OPEN_AT - 0.3                      # a short fade in ahead of the hit
    dip = "*".join(f"(1-0.45*between(t\\,{a - start:.2f}\\,{b - start:.2f}))" for a, b in LINES)
    graph = (f"[1:a]atrim={lead - 0.3:.2f}:{lead - 0.3 + length - start:.2f},asetpts=PTS-STARTPTS,aresample=48000,"
             f"afade=t=in:d=0.3,volume=eval=frame:volume='{GAIN}*{dip}',afade=t=out:st={length - start - 1.2:.2f}:d=1.2,"
             f"adelay={int(start * 1000)}:all=1[m];"
             f"[0:a][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
    A.ff("-i", src, "-i", THEME, "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out)
    print(f"Wrote {out}: theme from {start:.1f} s (its hit on the 21:9 close-up at {OPEN_AT:.1f} s), melody at {SAIL_AT + AFTER:.1f} s, after \"We sail.\"")


def end_title():
    out = A.D3 / "cut/test-music-end-title.mp4"
    A.PARTS = A.BUILD / "music-test"
    A.PARTS.mkdir(parents=True, exist_ok=True)
    card = Image.new("RGB", (A.W, A.H), "black")
    d = ImageDraw.Draw(card)
    title, f = "STÖRTEBEKER & CO.", A.font(104, bold=True)
    widths = [d.textlength(c, font=f) + 26 for c in title]
    x = (A.W - sum(widths) + 26) / 2
    for c, cw in zip(title, widths):                      # spaced capitals, like the HAMBURG card
        d.text((x, A.H / 2 - 30), c, font=f, fill="white", anchor="lm")
        x += cw
    plain = A.PARTS / "title.png"
    card.save(plain)
    d.text((A.W / 2, A.H / 2 + 90), "Bald auf RTL+.", font=A.font(44), fill=(200, 200, 200), anchor="mm")
    full = A.PARTS / "title-sub.png"
    card.save(full)
    black, hold, sub = 1.2, 2.0, 3.6                      # black with the drum hit; the title; then the line under it
    total = black + hold + sub
    last = 20.3                                           # theme from here: 6.2 s of melody into the last hit and its tail
    graph = (f"color=black:s={A.W}x{A.H}:r={A.FPS}:d={black}[b];"
             f"[0:v]fps={A.FPS},trim=0:{hold},setpts=PTS-STARTPTS[t1];[1:v]fps={A.FPS},trim=0:{sub},setpts=PTS-STARTPTS[t2];"
             f"[b][t1][t2]concat=n=3:v=1:a=0,format=yuv420p[v];"
             f"[2:a]atrim=0.85:{0.85 + black},asetpts=PTS-STARTPTS,afade=t=out:st={black - 0.25}:d=0.25[hit];"   # the drum hit, alone
             f"[2:a]atrim={last}:30,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,adelay={int(black * 1000)}:all=1[th];"
             f"[hit][th]amix=inputs=2:normalize=0,aresample=48000,atrim=0:{total},alimiter=limit=0.95[a]")
    A.ff("-loop", "1", "-t", hold, "-i", plain, "-loop", "1", "-t", sub, "-i", full, "-i", THEME,
         "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-t", total,
         "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out)
    print(f"Wrote {out}: {total:.1f} s (black + drum hit {black} s, title {hold} s, with \"Bald auf RTL+.\" {sub} s)")


if __name__ == "__main__":
    scene6()
    end_title()
