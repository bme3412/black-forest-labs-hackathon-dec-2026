#!/usr/bin/env python3
"""Cut draft 3's opening (draft-3/scene-1.md, beats 1a-1f) into one video, and one video per beat.

  python3 draft-3/tools/cut_scene1.py      # -> draft-3/cut/scene-1.mp4 and cut/scene-1a.mp4 ... scene-1f.mp4

Run tools/voice.py first (Klaus's lines in out/scene-1/dub/) and tools/roar.py (the crew's roar).
The scene is one timeline with one mix, because Sabine's speech runs across beats; the beat files are
cut from it at the beat marks, to judge and redo one beat at a time. stitch.py uses scene-1.mp4.
  1a  the legend: 1A (V.O.), 1R (the raid), 1K (the crew roars), 1B, 1C ("Hear me...")
  1b  the roar stops dead: glitch() breaks 1C's frozen last frame up into 2T, his live call tile (21:9,
      cropped to 16:9 around his face); he waits; call_part() shrinks his tile into the grid of seven
  1c  out of the laptop: pull_out() takes the grid onto his laptop screen in the office wide 2W
  1d  the chug   1e  the belch, "you're not on mute"   1f  HAMBURG
Each row of CUT is (layout, picture, sound, extra):
  layout   "full" (one clip fills the frame), "card" (a still), or "pull" (the pull-out, built by pull_out())
  picture  (source, in, out)
  sound    None for silence, "clip" for the picture's own sound, or (source, in, gain)
  extra    beat: the beat the row starts or continues; ui: overlay name; mark: a name the mix refers to;
           speed: play the row faster; boost: (from, gain) on the row's own sound;
           hold: freeze the last frame for this long; zoom: (factor, cx, cy) punch-in;
           fill: crop a wide frame to 16:9 around this horizontal centre (fraction of the width)
Added here, not by FLUX: the call UI (name label, live microphone), Sabine's voice, the open-line hiss,
the roar, Anna's off-screen line over the chug, the title music and the HAMBURG card. Sabine's voice is
clean inside the call and goes thin (a laptop speaker) as we pull out into the room.
The title music plays for exactly the HAMBURG card (one bar) and stops with it.
"""
import importlib.util
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
D3 = HERE.parent
ROOT = D3.parent
D1, D2 = ROOT / "draft-1", ROOT / "draft-2"
SCENE = D3 / "out/scene-1"   # draft 3 files its renders by scene; scene-1.md is the opening
BUILD = D3 / "build"         # intermediates, safe to delete; rebuilt on every run
PARTS = BUILD / "scene-1"
UI = BUILD / "ui"
OUT = D3 / "cut/scene-1.mp4"
FPS = 24
W, H = 1920, 1080
BG = (17, 18, 20)
FIT = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
       f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,fps={FPS},format=yuv420p")

SABINE_DRONE = ("…Great. Thanks, Klaus. So, circling back on the action items from our last alignment session, "
                "I'd love to get some visibility on where we landed with the Q3 deliverables. I know bandwidth is "
                "tight across the team, so let's make sure we're all rowing in the same direction. If we can "
                "socialise the roadmap by end of week, and take the blockers offline, I think we'll be in a really "
                "good place going into the next sprint. Any thoughts, any builds, any concerns?")
ANNA_COFFEE = "Did you just have that entire coffee in one pull?"
COFFEE_AT = 5.0            # Anna's line, in seconds after the chug shot starts: after the tankard comes down
HOLD = 1.5                 # extra time on the end of the chug so her line finishes before "Yes."
MUSIC = SCENE / "music/Flash_Sale_161_-_Phonk_Flash_Sale_Ad.mp3"   # Brendan's pick from the ElevenLabs library
BELCH = SCENE / "sfx/belch-1.wav"   # ElevenLabs sound effect, 0.6 s: short and deep (belch-2.wav is a softer alternative)
BELCH_GAIN = 1.0
BELCH_SPEED = 1.7          # his open-mouthed second and a half, played in one second
BELCH_AT = 4.68            # where the belch starts in the 2D shot; Sabine stops talking here
LITRE = (-0.15, 3.5)       # in the 2D shot: Sabine's laptop voice drops under "Yes." / "That was a litre." / "Aye."
BRICK = SCENE / "keyframes/KF-1F-BRICK.jpg"   # the wall behind the HAMBURG card
ROAR = SCENE / "sfx/roar.wav"   # tools/roar.py
ROAR_GAIN = 1.6            # the loudest thing in the legend, so the silence after it hits
ROAR_SWELL = 3.45          # the third chant in roar.wav: full strength from here
RAID = SCENE / "sfx/raid.wav"   # tools/roar.py: fire, splintering, steel under 1R
RAID_GAIN = 0.9
PRELAP = 0.6               # the crowd swells this long before 1K, under the end of the raid
HISS = 0.04                # the open headset mic: just audible in the dead air after the roar
DRONE_IN = 3.5             # Sabine's "...Great. Thanks, Klaus." this far into his tile: on top of his "We will-"
YELL_CUT = 4.05            # his yell ends here (the end of "will"), pushed under her; 2TY's dub, through his headset
GREAT_GAP = (0.68, 1.47)   # cut from Sabine's read: most of the pause after "...Great.", so she rolls straight on
FACE_X = 0.40              # his face's centre in 2T, as a fraction of the width: the 16:9 crop centres here
PULL = 1.75                # the pull-out, seconds
SCREEN = [(641, 274), (737, 268), (743, 360), (646, 366)]   # his laptop screen in 2W (1280x704): TL, TR, BR, BL


def d1(name):
    return D1 / "out/video" / f"{name}.mp4"


def d2(name, take=1):
    mix = D2 / "out/dub" / f"{name}.t{take}.mp4"
    return mix if mix.exists() else D2 / "out/video" / f"{name}.draft{'' if take == 1 else f'.{take}'}.mp4"


def d3(name, take=1):
    return SCENE / "video" / f"{name}.draft{'' if take == 1 else f'.{take}'}.mp4"


TILE = d3("2TY")           # his call tile: he yells on, "We TAKE what is OURS! ... We will-", then stops
TILE_DUB = SCENE / "dub/2TY.mp4"   # the same, with his voice (tools/voice.py, read "yell")
GRID = d3("2G")            # the call grid; only its first second, before anyone moves
OFFICE = d3("2W")
CHUG_BED = D2 / "out/stems/2C.t1.bed.wav"   # 2C without FLUX's version of Sabine
LIVE = {"ui": "full-live", "fill": FACE_X}
GRID_TILES = [(0, 0, 424, 351), (427, 0, 852, 351), (856, 0, 1280, 351),     # the six tiles in 2G (1280x704)
              (0, 354, 424, 704), (427, 354, 852, 704), (856, 354, 1280, 704)]
GLITCH = 0.5               # 1C freezes and breaks up into his call tile (2T 0-0.5 s)
TILE_WAIT = 4.4            # his tile full frame until here: the yell, cut off, and a beat of him frozen
SHRINK = 1.0               # his tile shrinks into its place in the grid
TILE_OUT = 6.4             # the grid holds until here, then the pull-out through the laptop
LAST_FRAME = SCENE / "dub/1C.mp4", 4.95   # where 1a ends: the frame that freezes, mid "we-"

CUT = [
    # 1a The legend. 1B ends before he shouts (4.6 s) and 1C starts after its stray first words (1.2 s).
    ("full", (SCENE / "dub/1A.mp4", 1.0, 5.5), "clip", {"beat": "1a"}),          # the wave; "I have robbed..." (V.O.)
    ("full", (d3("1R"), 0.3, 3.3), ("clip", None, 0.5), {"mark": "raid"}),       # the raid (raid.wav over it in the mix)
    ("full", (d3("1K"), 0.0, 3.4), None, {"mark": "roar"}),                      # "STÖRTEBEKER!" (the roar runs on from here)
    ("full", (d1("1B"), 2.5, 4.5), "clip", {}),                                  # Klaus at the bow
    ("full", (SCENE / "dub/1C.mp4", 1.2, 4.95), "clip", {"mark": "hearme"}),     # "Hear me, all of you! Today, we-"
    # 1b The roar stops dead: the picture freezes and breaks up into his call tile. He was never muted.
    # From here to the office the camera only pulls back: tile -> grid -> laptop -> room.
    ("glitch", (TILE, 0.0, GLITCH), None, {"beat": "1b", "mark": "call"}),      # resolves on 2TY's first frame
    ("full", (TILE, 0.0, TILE_WAIT), None, {**LIVE, "mark": "drone"}),           # he yells on; Sabine talks over him
    ("call", (TILE, TILE_WAIT, TILE_WAIT + SHRINK), None, {"shrink": True}),     # into the grid
    ("call", (TILE, TILE_WAIT + SHRINK, TILE_OUT), None, {}),                    # seven tiles; nobody moves
    # 1c Out of the laptop, into the room
    ("pull", (TILE, TILE_OUT, TILE_OUT + 4.6), None, {"beat": "1c", "mark": "office"}),   # 2W 1.0-5.6 s, the grid on its screen
    # 1d-1f
    ("full", (PARTS / "2C-held.mov", 0, 6 + HOLD), "clip", {"beat": "1d", "mark": "chug"}),
    ("full", (SCENE / "dub/2D.mp4", 0, 4.6), "clip", {"beat": "1e", "mark": "belch-shot"}),   # "Yes." / "That was a litre." / "Aye."
    # the belch: FLUX's own ran 1.5 s and dragged, so its picture plays at 1.7x without its sound, and a short one is laid on
    # (its sound is the same shot's quiet room from 3.45 s, so the beat after the belch is a silence with air in it)
    ("full", (SCENE / "dub/2D.mp4", 4.6, 6.3), (SCENE / "dub/2D.mp4", 3.45, 1.5), {"speed": BELCH_SPEED}),
    ("full", (d2("2E"), 2.3, 4.9), "clip", {"ui": "sabine-live"}),   # back on the call: her tile; her line starts at 2.7 s
    # (not later: she blinks 2.49-2.55 s, and an eyes-shut first frame reads as her laughing)
    # The title card (10 Dec: ALL HANDS and the credit, in place of HAMBURG; the place is now on the card before the
    # all-hands, cut_scene2.py). The raid plays inside the letters. One bar of the track: its next hit lands at 3.5 s.
    ("title", (d3("1R"), 0.8, 4.3), None, {"beat": "1f", "mark": "title"}),
]


def snap(t):
    return round(t * FPS) / FPS


def duration(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(path)]))


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


# ---- voices ---------------------------------------------------------------------------------

def voices():
    """Sabine's speech and Anna's off-screen line, from ElevenLabs through draft 2's dub.py."""
    spec = importlib.util.spec_from_file_location("dub_d2", D2 / "cut/dub.py")
    dub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dub)
    dub.VOICE = SCENE / "voice"
    say = "--say" in sys.argv
    return {"drone": dub.voice_line("Sabine", SABINE_DRONE, "2W", say),
            "coffee": dub.voice_line("Anna", ANNA_COFFEE, "2C", say)}


# ---- call UI --------------------------------------------------------------------------------

def font(size, bold=False):
    for path, index in (("/System/Library/Fonts/HelveticaNeue.ttc", 1 if bold else 0),
                        ("/System/Library/Fonts/Helvetica.ttc", 1 if bold else 0)):
        try:
            return ImageFont.truetype(path, size, index=index)
        except OSError:
            continue
    return ImageFont.load_default()


def mic(draw, cx, cy, s, muted):
    """A microphone glyph of height about 2*s centred at (cx, cy); red disc and a slash when muted."""
    draw.ellipse((cx - 1.6 * s, cy - 1.6 * s, cx + 1.6 * s, cy + 1.6 * s), fill=(226, 44, 44) if muted else (60, 62, 66))
    w = max(2, round(s * 0.16))
    draw.rounded_rectangle((cx - 0.32 * s, cy - 0.95 * s, cx + 0.32 * s, cy + 0.2 * s), radius=0.32 * s, fill="white")
    draw.arc((cx - 0.62 * s, cy - 0.5 * s, cx + 0.62 * s, cy + 0.55 * s), 0, 180, fill="white", width=w)
    draw.line((cx, cy + 0.55 * s, cx, cy + 0.95 * s), fill="white", width=w)
    if muted:
        draw.line((cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s), fill=(226, 44, 44), width=w * 3)
        draw.line((cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s), fill="white", width=w)


def label(draw, x, y, name, scale, muted=None):
    """A name pill with its bottom-left corner at (x, y); muted None leaves the microphone out."""
    f = font(round(24 * scale))
    h = round(48 * scale)
    text_w = draw.textlength(name, font=f)
    icon = h if muted is not None else 0
    draw.rounded_rectangle((x, y - h, x + icon + text_w + 28 * scale, y), radius=h // 4, fill=(0, 0, 0, 170))
    if muted is not None:
        mic(draw, x + h / 2, y - h / 2, h * 0.26, muted)
    draw.text((x + icon + 12 * scale, y - h / 2), name, font=f, fill="white", anchor="lm")


def brick_card(name, lines, spacing=1.45, wear=(120, 1.6)):
    """A title card (10 Dec): LINES of (text, size, letter gap) in worn off-white paint on a Speicherstadt brick wall
    (KF-1F-BRICK, a FLUX still), like old warehouse lettering. The mortar lines show through the paint.
    WEAR is how much of the paint is left in the darkest mortar and how fast it fills in: cards with small lines
    use a fresher coat, (185, 1.0), so they stay readable. Saved as UI/NAME.png for a "card" row."""
    UI.mkdir(parents=True, exist_ok=True)
    brick = ImageEnhance.Brightness(Image.open(BRICK).convert("RGB").resize((W, H), Image.LANCZOS)).enhance(0.72)
    letters = Image.new("L", (W, H), 0)
    draw = ImageDraw.Draw(letters)
    y = H / 2 - sum(size * spacing for _, size, _ in lines) / 2
    for text, size, gap in lines:
        f = font(size, bold=True)
        widths = [draw.textlength(c, font=f) + gap for c in text]
        x = (W - sum(widths) + gap) / 2
        for c, cw in zip(text, widths):
            draw.text((x, y + size * spacing / 2), c, font=f, fill=255, anchor="lm")
            x += cw
        y += size * spacing
    worn = brick.convert("L").filter(ImageFilter.GaussianBlur(0.6)).point(lambda v: min(255, int(wear[0] + v * wear[1])))
    card = brick.copy()
    card.paste(Image.new("RGB", (W, H), (238, 232, 218)), (0, 0), ImageChops.multiply(letters, worn))
    card.save(UI / f"{name}.png")


TITLE = "ALL HANDS"
CREDIT = ("BUILT WITH BLACK FOREST LABS FLUX MODELS", "DECEMBER 2026")
TITLE_FONT = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
TITLE_RED = (200, 16, 46)


def title_card(i, src, t0, length, title=TITLE, credit=CREDIT, tag="title", width=0.86):
    """A title card: TITLE (ALL HANDS by default) in tall condensed capitals across the frame, with SRC (the raid) playing
    inside the letters, WIDTH of the frame wide; under a red rule, the two CREDIT lines. Everything else is black.
    The footage is lifted so the letters never go darker than about a third of full brightness, and they have a thin white
    outline: on 10 Dec both cards were too dark to read.
    cut_scene9.py uses it for the FIN card."""
    size = 100
    probe = ImageDraw.Draw(Image.new("L", (10, 10)))
    while probe.textlength(title, font=ImageFont.truetype(TITLE_FONT, size + 10)) < W * width:
        size += 10
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).text((W / 2, H * 0.44), title, font=ImageFont.truetype(TITLE_FONT, size), fill=255, anchor="mm")
    box = mask.getbbox()
    # a thin white outline round the letters, so they read even where the footage inside them is dark
    ring = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(9)), mask).filter(ImageFilter.GaussianBlur(0.8))
    mask.save(PARTS / f"{tag}-mask.png")
    text = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    text.paste(Image.new("RGBA", (W, H), (255, 255, 255, 235)), (0, 0), ring)
    d = ImageDraw.Draw(text)
    y = box[3] + 50
    d.rectangle((box[0], y, box[2], y + 6), fill=TITLE_RED + (255,))
    for line, fsize, gap, fill, bold, dy in ((credit[0], 52, 12, "white", True, 70), (credit[1], 44, 16, (225, 225, 225), True, 150)):
        f = font(fsize, bold=bold)
        widths = [d.textlength(c, font=f) + gap for c in line]
        x = (W - sum(widths) + gap) / 2
        for c, cw in zip(line, widths):
            d.text((x, y + dy), c, font=f, fill=fill, anchor="lm")
            x += cw
    text.save(PARTS / f"{tag}-text.png")
    out = PARTS / f"{i:02d}.mov"
    ff("-ss", t0, "-t", length, "-i", src, "-loop", "1", "-t", length, "-i", PARTS / f"{tag}-mask.png",
       "-loop", "1", "-t", length, "-i", PARTS / f"{tag}-text.png", "-f", "lavfi", "-t", length, "-i", "anullsrc=r=48000:cl=stereo",
       "-filter_complex",
       f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=saturation=1.25,lutrgb=r='val*0.66+86':g='val*0.66+86':b='val*0.66+86',"
       f"format=rgb24[fill];[1:v]fps={FPS},format=gray[m];[fill][m]alphamerge[lit];"
       f"color=black:s={W}x{H}:r={FPS}:d={length}[bg];[bg][lit]overlay=0:0[a];[2:v]fps={FPS}[t];"
       f"[a][t]overlay=0:0,{FIT},setsar=1,format=yuv420p[v]",
       "-map", "[v]", "-map", "3:a", "-t", length, "-c:v", "libx264", "-crf", "18", "-c:a", "pcm_s16le", out)
    return out


def build_ui():
    UI.mkdir(parents=True, exist_ok=True)
    full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    label(ImageDraw.Draw(full), 36, H - 36, "Klaus Störtebeker", 1.5, False)
    full.save(UI / "full-live.png")
    sabine = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    label(ImageDraw.Draw(sabine), 36, H - 36, "Sabine", 1.5, False)
    sabine.save(UI / "sabine-live.png")

    brick_card("HAMBURG", [("HAMBURG", 150, 40)])


# ---- picture and clip sound, one part per row -------------------------------------------------

def fill(cx):
    """Crop a wide frame to 16:9 around horizontal centre CX (keeping its full height)."""
    return f"crop=w=ih*16/9:h=ih:x='min(max({cx}*iw-ih*8/9\\,0)\\,iw-ih*16/9)':y=0,"


def part(i, layout, picture, sound, extra, length):
    out = PARTS / f"{i:02d}.mp4"
    inputs, n = [], 0

    def add(*args):
        nonlocal n
        inputs.extend(args)
        n += 1
        return n - 1

    if layout == "card":
        v = add("-loop", "1", "-t", length, "-i", UI / f"{picture[0]}.png")
        chain = f"[{v}:v]{FIT}[v]"
    else:
        src, t0, _ = picture
        speed = extra.get("speed", 1)              # play the row faster; LENGTH is its length on screen
        hold = extra.get("hold", 0)                # freeze the last frame for this long (inside LENGTH)
        v = add("-ss", t0, "-t", (length - hold) * speed, "-i", src)
        pad = f",tpad=stop_mode=clone:stop_duration={hold}" if hold else ""
        crop = fill(extra["fill"]) if "fill" in extra else ""
        if "zoom" in extra:                        # punch in: (factor, centre x, centre y) as fractions of the frame
            z, cx, cy = extra["zoom"]
            crop += (f"crop=w=iw/{z}:h=ih/{z}:x='min(max({cx}*iw-iw/{z}/2\\,0)\\,iw-iw/{z})'"
                     f":y='min(max({cy}*ih-ih/{z}/2\\,0)\\,ih-ih/{z})',")
        chain = f"[{v}:v]setpts=PTS/{speed},{crop}{FIT}{pad}[v0]"
        if "ui" in extra:
            u = add("-i", UI / f"{extra['ui']}.png")
            chain += f";[v0][{u}:v]overlay=0:0,format=yuv420p[v]"
        else:
            chain += ";[v0]null[v]"

    tidy = f"aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{length}"
    if sound is None:
        s = add("-f", "lavfi", "-t", length, "-i", "anullsrc=r=48000:cl=stereo")
        chain += f";[{s}:a]{tidy}[a]"
    elif sound == "clip":
        lift = ""
        if "boost" in extra:                       # louder from a given moment in the row, ramped over 0.1 s
            at, gain = extra["boost"]
            lift = f"volume=eval=frame:volume='1+{gain - 1}*clip((t-{at})/0.1\\,0\\,1)',"
        if extra.get("speed", 1) != 1:
            lift += f"atempo={extra['speed']},"
        chain += f";[0:a]{lift}{tidy}[a]"
    else:
        src, t0, gain = sound
        if src == "clip":
            chain += f";[0:a]volume={gain},{tidy}[a]"
        else:
            s = add("-ss", t0, "-t", length, "-i", src)
            chain += f";[{s}:a]volume={gain},{tidy}[a]"
    ff(*inputs, "-filter_complex", chain, "-map", "[v]", "-map", "[a]", "-t", length,
       "-c:v", "libx264", "-crf", "18", "-c:a", "pcm_s16le", out.with_suffix(".mov"))
    return out.with_suffix(".mov")


def held_chug():
    """2C take 1 with its sound bed, then its last frame held for HOLD with a slow 3 % push-in, so
    Klaus sits dead still with the empty tankard while Anna's line finishes. (Playing the last half
    second back and forth made him tap the tankard twice.) The room tone under the hold is a clean
    stretch of the same clip's room, 2.95-3.55 s, repeated: until 11 Dec it was the clip's last half
    second, which holds the tail of the tankard's thud, so the hold knocked three more times."""
    out, end = PARTS / "2C-held.mov", 6.0
    a, b = 2.95, 3.55                                      # quiet room, no taps
    n = math.ceil(HOLD / (b - a))
    push = f"(1+0.03*max(0\\,t-{end})/{HOLD})"
    v = (f"[0:v]trim=0:{end},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={HOLD},"
         f"scale=w='trunc(iw*{push}/2)*2':h='trunc(ih*{push}/2)*2':eval=frame,crop=1280:704,setsar=1[v]")
    s = [f"[1:a]atrim=0:{end},asetpts=PTS-STARTPTS,afade=t=out:st={end - 0.12}:d=0.12[a0]"]   # and the small tap at 5.9 s fades under
    for i in range(1, n + 1):
        s.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b - a - 0.05}:d=0.05[a{i}]")
    graph = ";".join([v] + s) + ";" + "".join(f"[a{i}]" for i in range(n + 1)) + f"concat=n={n + 1}:v=0:a=1,atrim=0:{end + HOLD}[a]"
    ff("-i", d2("2C"), "-i", CHUG_BED, "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-t", end + HOLD,
       "-c:v", "libx264", "-crf", "16", "-c:a", "pcm_s16le", out)


# ---- 1b: the glitch, his tile, the grid ------------------------------------------------------

KLAUS_SLOT = 5             # bottom row, centre
SABINE_SLOT = 0            # top left (2G's first tile)
SPEAKER = (98, 210, 140)   # the call app's active-speaker outline
CALL = BUILD / "call"      # raw frames of 2T, 2G and the frozen 1C frame
SPEAK_AT = None            # when Sabine starts talking (scene time), set by main(): the outline moves to her


def grid_slots():
    """Seven tiles, four on top and three centred below, each 2G's tile shape: (x, y, w, h) on the frame."""
    gap, margin = 12, 24
    tw = (W - 2 * margin - 3 * gap) // 4
    th = round(tw * 351 / 424)
    y0 = (H - 2 * th - gap) // 2
    x1 = (W - 3 * tw - 2 * gap) // 2
    return ([(margin + k * (tw + gap), y0, tw, th) for k in range(4)] +
            [(x1 + k * (tw + gap), y0 + th + gap, tw, th) for k in range(3)])


def call_sources():
    """Every frame of 2T and 2G's first second as PNGs, and 1C's last frame, for the frame-built rows."""
    CALL.mkdir(parents=True, exist_ok=True)
    for old in CALL.glob("*.png"):
        old.unlink()
    ff("-i", TILE, "-vf", f"fps={FPS}", CALL / "t-%03d.png")
    ff("-t", 1.0, "-i", GRID, "-vf", f"fps={FPS}", CALL / "g-%03d.png")
    ff("-ss", LAST_FRAME[1] - 1 / FPS, "-i", LAST_FRAME[0], "-frames:v", 1, CALL / "last.png")


def frame_at(prefix, t):
    """The source frame at time T (held at the clip's end)."""
    files = sorted(CALL.glob(f"{prefix}-*.png"))
    return Image.open(files[min(max(round(t * FPS), 0), len(files) - 1)]).convert("RGB")


def klaus_crop(img, w, h):
    """His tile's picture at W x H: the full height of 2T, cropped to that shape around his face."""
    cw = min(img.height * w / h, img.width)
    x = min(max(FACE_X * img.width - cw / 2, 0), img.width - cw)
    return img.resize((round(w), round(h)), Image.BICUBIC, box=(x, 0, x + cw, img.height))


def call_frame(t_tile, t_grid, e, speaker):
    """The call as he sees it. E = 0: his tile fills the frame (speaker view); E = 1: the grid of seven.
    In between his tile shrinks into its slot while the six others close in around it, the way a call
    app animates from speaker view to the grid, and his name label shrinks with it."""
    slots = grid_slots()
    x1, y1, tw, th = slots[KLAUS_SLOT]
    we, he = W * (tw / W) ** e, H * (th / H) ** e        # his tile's size now
    s = (W / we - 1) / (W / tw - 1)                       # how far along the move is, matched to the size
    c1 = (x1 + tw / 2, y1 + th / 2)
    cx, cy = W / 2 + (c1[0] - W / 2) * s, H / 2 + (c1[1] - H / 2) * s
    S = he / th                                           # the others' scale
    frame = Image.new("RGB", (W, H), BG)
    grid = frame_at("g", t_grid)
    draw = ImageDraw.Draw(frame)
    rects = {}
    for k, (x, y, w, h) in enumerate(slots):
        if k == KLAUS_SLOT:
            continue
        dx = (x + w / 2 - c1[0]) / (tw + 12) * ((we + tw * S) / 2 + 12 * S)
        dy = (y + h / 2 - c1[1]) * S
        r = (cx + dx - w * S / 2, cy + dy - h * S / 2, cx + dx + w * S / 2, cy + dy + h * S / 2)
        if r[2] < 0 or r[0] > W or r[3] < 0 or r[1] > H:
            continue
        src = GRID_TILES[k if k < KLAUS_SLOT else k - 1]
        tile = grid.resize((max(1, round(r[2] - r[0])), max(1, round(r[3] - r[1]))), Image.BICUBIC, box=src)
        frame.paste(tile, (round(r[0]), round(r[1])))
        rects[k] = r
    kr = (cx - we / 2, cy - he / 2, cx + we / 2, cy + he / 2)
    frame.paste(klaus_crop(frame_at("t", t_tile), we, he), (round(kr[0]), round(kr[1])))
    rects[KLAUS_SLOT] = kr
    if e > 0:                                             # the outline: on whoever is talking (or just was)
        r = rects.get(SABINE_SLOT if speaker == "sabine" else KLAUS_SLOT)
        if r:
            width = max(2, round(4 * S))
            draw.rectangle((round(r[0]), round(r[1]), round(r[2]) - 1, round(r[3]) - 1), outline=SPEAKER, width=width)
    m, sc = 36 + (12 - 36) * e, 1.5 + (0.75 - 1.5) * e   # his name label: full size in speaker view, small in the grid
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    label(ImageDraw.Draw(overlay), kr[0] + m, kr[3] - m, "Klaus Störtebeker", sc, False)
    frame.paste(overlay, (0, 0), overlay)
    return frame


def blocky(img, size):
    """Video-call compression breaking up: the picture in SIZE-pixel blocks."""
    return img.resize((max(1, W // size), max(1, H // size)), Image.BILINEAR).resize((W, H), Image.NEAREST)


def glitch(i, length):
    """1a ends: his shouting face freezes, judders, and breaks up into blocks, which arrive as his call
    tile, block by block, headset and name label and all. The last syllable stutters, crushed, under it."""
    import random
    rng = random.Random(1400)
    last = Image.open(CALL / "last.png").convert("RGB")
    cw = last.height * 16 / 9
    x = min(max(FACE_X * last.width - cw / 2, 0), last.width - cw)
    a = last.resize((W, H), Image.BICUBIC, box=(x, 0, x + cw, last.height))   # cropped as the tile is: same face, same place
    work = PARTS / "glitch"
    work.mkdir(parents=True, exist_ok=True)
    nf = round(length * FPS)
    bs = 64
    for k in range(nf):
        b = call_frame(0, 0, 0, "klaus")         # 2TY starts after the glitch, with his yell
        if k < 3:                                         # frozen; a judder on the third frame
            f = a if k < 2 else a.transform((W, H), Image.AFFINE, (1, 0, -10, 0, 1, 0))
        elif k < nf - 2:                                  # breaking up: blocks of the tile replace blocks of the frame
            p = (k - 2) / (nf - 4)
            size = rng.choice([24, 32, 48, 64])
            pa, pb = blocky(a, size), blocky(b, size if p < 0.8 else 12)
            f = pa.copy()
            for by in range(0, H, bs):
                shift = rng.choice([0, 0, 0, rng.randint(-48, 48)])
                for bx in range(0, W, bs):
                    src = pb if rng.random() < p else pa
                    f.paste(src.crop((bx, by, bx + bs, by + bs)), (bx + shift, by))
        else:
            f = b
        f.save(work / f"g-{k + 1:03d}.png")
    out = PARTS / f"{i:02d}.mov"
    src, t1 = LAST_FRAME                                  # "we-": its last 0.1 s, three times, crushed
    ff("-framerate", FPS, "-i", work / "g-%03d.png", "-ss", t1 - 0.11, "-t", 0.1, "-i", src, "-filter_complex",
       f"[0:v]format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,aloop=loop=2:size=4800,"
       f"acrusher=bits=6:samples=8:mix=0.8,volume=0.9,afade=t=out:st=0.12:d=0.18,apad,atrim=0:{length}[a]",
       "-map", "[v]", "-map", "[a]", "-t", length, "-c:v", "libx264", "-crf", "16", "-c:a", "pcm_s16le", out)
    return out


def call_part(i, picture, extra, start, length):
    """His tile shrinking into the grid (extra["shrink"]), or the grid holding: frame by frame."""
    _, t0, _ = picture
    work = PARTS / f"call-{i:02d}"
    work.mkdir(parents=True, exist_ok=True)
    nf = round(length * FPS)
    for k in range(nf):
        t = k / FPS
        u = min(t / length, 1.0)
        e = u * u * (3 - 2 * u) if extra.get("shrink") else 1.0
        speaker = "sabine" if start + t >= SPEAK_AT else "klaus"
        g = (t if extra.get("shrink") else SHRINK + t)    # the grid's own clock; held at 1 s, nobody moves
        call_frame(t0 + t, g, e, speaker).save(work / f"c-{k + 1:03d}.png")
    out = PARTS / f"{i:02d}.mov"
    ff("-framerate", FPS, "-i", work / "c-%03d.png", "-f", "lavfi", "-t", length, "-i", "anullsrc=r=48000:cl=stereo",
       "-map", "0:v", "-map", "1:a", "-t", length, "-vf", "format=yuv420p",
       "-c:v", "libx264", "-crf", "16", "-c:a", "pcm_s16le", out)
    return out


# ---- 1c: out of the laptop -------------------------------------------------------------------

def perspective(dst, src):
    """Coefficients for Image.transform(PERSPECTIVE): output points DST map to source points SRC."""
    rows, rhs = [], []
    for (x, y), (u, v) in zip(dst, src):
        rows.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); rhs.append(u)
        rows.append([0, 0, 0, x, y, 1, -v * x, -v * y]); rhs.append(v)
    n = 8                                               # solve the 8x8 system (Gaussian elimination)
    m = [r + [b] for r, b in zip(rows, rhs)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        for r in range(n):
            if r != c:
                f = m[r][c] / m[c][c]
                m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return [m[r][n] / m[r][r] for r in range(n)]


def pull_out(i, src, t0, start, length):
    """The camera pulls back out of the call grid: over PULL seconds the grid (call_frame, his tile
    still live in it) shrinks into his laptop screen in the office wide, and the room fills in around
    it; then the wide plays on for the rest of LENGTH with the call still on that screen. The call is
    drawn sharp at every size, warped onto the screen; it starts square to the frame and takes on the
    screen's angle as it shrinks.
    The room tone fades in under the move."""
    work = PARTS / "pull"
    work.mkdir(parents=True, exist_ok=True)
    for old in work.glob("*.png"):
        old.unlink()
    nf = round(length * FPS)
    ff("-ss", 1.0, "-t", length, "-i", OFFICE, "-vf", f"fps={FPS}", "-frames:v", nf, work / "room-%03d.png")

    rw, rh = Image.open(work / "room-001.png").size
    qw = (SCREEN[1][0] - SCREEN[0][0] + SCREEN[2][0] - SCREEN[3][0]) / 2
    qh = (SCREEN[3][1] - SCREEN[0][1] + SCREEN[2][1] - SCREEN[1][1]) / 2
    sc = (sum(p[0] for p in SCREEN) / 4, sum(p[1] for p in SCREEN) / 4)
    fc = (rw / 2, rh / 2)
    z0 = rw / qw                                         # at the start the screen is exactly the frame's width
    sw, sh = W, round(W * qh / qw)                       # the call window, the screen's shape: the tile across its middle
    square = [(sc[0] - qw / 2, sc[1] - qh / 2), (sc[0] + qw / 2, sc[1] - qh / 2),
              (sc[0] + qw / 2, sc[1] + qh / 2), (sc[0] - qw / 2, sc[1] + qh / 2)]
    for k in range(nf):
        u = min(k / (PULL * FPS - 1), 1.0)
        e = u * u * (3 - 2 * u)
        z = z0 ** (1 - e)
        s = (1 - 1 / z) / (1 - 1 / z0)
        ww, wh = rw / z, rh / z
        cx = min(max(fc[0] + (sc[0] - fc[0]) * s, ww / 2), rw - ww / 2)
        cy = min(max(fc[1] + (sc[1] - fc[1]) * s, wh / 2), rh - wh / 2)
        box = (cx - ww / 2, cy - wh / 2, cx + ww / 2, cy + wh / 2)
        frame = Image.open(work / f"room-{k + 1:03d}.png").convert("RGB").resize((W, H), Image.BICUBIC, box=box)
        a = min(1.0, e * 3)                              # square to the frame at first, then the screen's angle
        quad = [(p[0] + (q[0] - p[0]) * a, p[1] + (q[1] - p[1]) * a) for p, q in zip(square, SCREEN)]
        dst = [((x - box[0]) * W / ww, (y - box[1]) * H / wh) for x, y in quad]
        tile = call_frame(t0 + k / FPS, 1.0, 1.0, "sabine" if start + k / FPS >= SPEAK_AT else "klaus")
        # the call window's bands above and below: the call itself, blurred and dark, so no hard bars travel
        cover = max(sw / W, sh / H)
        small = tile.resize((round(W * cover / 24), round(H * cover / 24)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2))
        win = ImageEnhance.Brightness(small.resize((round(W * cover), round(H * cover)), Image.BICUBIC)).enhance(0.35)
        win = win.crop(((win.width - sw) // 2, (win.height - sh) // 2, (win.width - sw) // 2 + sw, (win.height - sh) // 2 + sh))
        win.paste(tile, (0, (sh - H) // 2))
        win = ImageEnhance.Brightness(win).enhance(1 - 0.12 * e)   # a laptop screen, a little dimmer than the call
        coeffs = perspective(dst, [(0, 0), (sw, 0), (sw, sh), (0, sh)])
        warped = win.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
        mask = Image.new("L", (sw, sh), 255).transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
        frame.paste(warped, (0, 0), mask)
        frame.save(work / f"out-{k + 1:03d}.png")
    out = PARTS / f"{i:02d}.mov"
    ff("-framerate", FPS, "-i", work / "out-%03d.png", "-ss", 1.0, "-t", length, "-i", OFFICE, "-filter_complex",
       f"[0:v]format=yuv420p[v];[1:a]volume=0.5,afade=t=in:d={PULL},aresample=48000,aformat=channel_layouts=stereo,"
       f"apad,atrim=0:{length}[a]", "-map", "[v]", "-map", "[a]", "-t", length,
       "-c:v", "libx264", "-crf", "18", "-c:a", "pcm_s16le", out)
    return out


def main():
    wav = voices()
    tight = BUILD / "sabine-drone.wav"                     # her read without the long pause after "...Great."
    BUILD.mkdir(parents=True, exist_ok=True)
    ff("-i", wav["drone"], "-filter_complex",
       f"[0:a]atrim=0:{GREAT_GAP[0]}[a];[0:a]atrim={GREAT_GAP[1]},asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1", tight)
    wav["drone"] = tight
    for need, how in ((CHUG_BED, "python3.13 draft-2/cut/separate.py 2C 1"), (ROAR, "python3 draft-3/tools/roar.py"),
                      (RAID, "python3 draft-3/tools/roar.py")):
        if not need.exists():
            sys.exit(f"Missing {need}. Run: {how}")
    build_ui()
    PARTS.mkdir(parents=True, exist_ok=True)
    for old in PARTS.glob("[0-9][0-9].mov"):
        old.unlink()
    held_chug()
    call_sources()
    global SPEAK_AT
    t = 0.0
    for layout, picture, sound, extra in CUT:                # when Sabine starts: the call's outline moves to her
        if extra.get("mark") == "drone":
            SPEAK_AT = t + DRONE_IN
        t += snap((picture[2] - picture[1]) / extra.get("speed", 1))

    parts, marks, beats, t = [], {}, [], 0.0
    for i, (layout, picture, sound, extra) in enumerate(CUT):
        length = snap((picture[2] - picture[1]) / extra.get("speed", 1))
        if "mark" in extra:
            marks[extra["mark"]] = t
        if "beat" in extra:
            beats.append((extra["beat"], t))
        if layout == "title":
            parts.append(title_card(i, picture[0], picture[1], length))
        elif layout == "pull":
            parts.append(pull_out(i, picture[0], picture[1], t, length))
        elif layout == "glitch":
            parts.append(glitch(i, length))
        elif layout == "call":
            parts.append(call_part(i, picture, extra, t, length))
        else:
            parts.append(part(i, layout, picture, sound, extra, length))
        t += length
    total = t

    # Join the parts, then lay the added sound over the top.
    listing = PARTS / "parts.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = PARTS / "joined.mov"
    ff("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", joined)

    drone_at = marks["drone"] + DRONE_IN
    office = marks["office"] - drone_at                    # where in her speech the pull-out starts
    stop = marks["belch-shot"] + BELCH_AT - drone_at       # she breaks off when the belch starts
    card = total - marks["title"]
    anna0 = marks["chug"] + COFFEE_AT                     # Sabine ducks under Anna's line so it can be heard
    anna1 = anna0 + duration(wav["coffee"])
    litre0, litre1 = marks["belch-shot"] + LITRE[0], marks["belch-shot"] + LITRE[1]
    roar = marks["call"] - marks["roar"]                   # the roar runs until the call, and stops dead
    duck = marks["hearme"] - marks["roar"]
    raid = marks["roar"] - marks["raid"]
    hiss = marks["office"] + PULL - marks["call"]   # until the move is over
    ms = lambda s: int(round(s * 1000))
    call = "highpass=f=180,lowpass=f=6500"                 # inside the call: a headset, close and clear
    laptop = "highpass=f=500,lowpass=f=2800,volume=0.45"   # in the room: a small laptop speaker
    graph = (
        f"[1:a]atrim=0:{office + PULL},{call},afade=t=out:st={office}:d={PULL},adelay={ms(drone_at)}:all=1[c];"
        f"[1:a]atrim={office}:{stop},asetpts=PTS-STARTPTS,{laptop},afade=t=in:d={PULL},afade=t=out:st={stop - office - 0.06}:d=0.06,"
        f"volume=eval=frame:volume='1-0.75*clip(min((t-{anna0 - marks['office'] - 0.2})/0.2\\,({anna1 - marks['office'] + 0.2}-t)/0.2)\\,0\\,1)',"
        # and under the exchange in the belch shot, where "That was a litre." was lost under her
        f"volume=eval=frame:volume='1-0.8*clip(min((t-{litre0 - marks['office']})/0.2\\,({litre1 - marks['office']}-t)/0.2)\\,0\\,1)',"
        f"adelay={ms(marks['office'])}:all=1[l];"
        f"[2:a]volume=1.8,adelay={ms(anna0)}:all=1[an];"
        f"[3:a]atrim=0:{card},afade=t=out:st={card - 0.15}:d=0.15,volume=0.7,adelay={ms(marks['title'])}:all=1[mu];"
        # the crew's roar, under his "Hear me" a little, cut dead (10 ms) at the call
        f"[4:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{roar},volume={ROAR_GAIN},"
        # it swells chant by chant (x0.7 at the first, x1.4 by the third), then ducks under "Hear me"
        f"volume=eval=frame:volume='(0.7+0.7*clip(t/{ROAR_SWELL}\\,0\\,1))*(1-0.6*clip((t-{duck})/0.2\\,0\\,1))',"
        f"afade=t=out:st={roar - 0.01}:d=0.01,"
        f"adelay={ms(marks['roar'])}:all=1[r];"
        # the open line: his headset mic's hiss, from the call until we are out in the room
        f"[5:a]atrim=0:{hiss},{call},afade=t=out:st={hiss - PULL}:d={PULL},aformat=channel_layouts=stereo,"
        f"adelay={ms(marks['call'])}:all=1[h];"
        # the raid: fire, splintering, steel, running 0.4 s into the roar shot
        f"[6:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{raid + 0.4},volume={RAID_GAIN},"
        f"afade=t=out:st={raid}:d=0.4,adelay={ms(marks['raid'])}:all=1[rd];"
        # the crowd swells under the end of the raid, into the roar
        f"[7:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{PRELAP + 0.15},volume=0.6,"
        f"afade=t=in:d={PRELAP},afade=t=out:st={PRELAP}:d=0.15,adelay={ms(marks['roar'] - PRELAP)}:all=1[sw];"
        # his yell on the tile, through the headset, cut dead under Sabine's first word
        f"[8:a]atrim=0:{YELL_CUT},{call},volume=eval=frame:volume='1-0.82*clip((t-{DRONE_IN})/0.08\\,0\\,1)',"
        f"afade=t=out:st={YELL_CUT - 0.08}:d=0.08,aformat=channel_layouts=stereo,"
        f"adelay={ms(marks['drone'])}:all=1[y];"
        f"[9:a]aresample=48000,aformat=channel_layouts=stereo,volume={BELCH_GAIN},adelay={ms(marks['belch-shot'] + BELCH_AT)}:all=1[be];"
        f"[0:a][c][l][an][mu][r][h][rd][sw][y][be]amix=inputs=11:normalize=0:duration=first,alimiter=limit=0.95[a]"
    )
    ff("-i", joined, "-i", wav["drone"], "-i", wav["coffee"], "-i", MUSIC, "-i", ROAR,
       "-f", "lavfi", "-i", f"anoisesrc=color=pink:amplitude={HISS}:r=48000", "-i", RAID, "-i", SCENE / "sfx/crowd.wav", "-i", TILE_DUB, "-i", BELCH,
       "-filter_complex", graph,
       "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT)
    print(f"Wrote {OUT}: {total:.1f} s, {len(CUT)} shots")

    for k, (beat, start) in enumerate(beats):             # one file per beat, to judge on its own
        end = beats[k + 1][1] if k + 1 < len(beats) else total
        beat_out = OUT.with_name(f"scene-{beat}.mp4")
        ff("-ss", start, "-t", end - start, "-i", OUT, "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "256k",
           "-movflags", "+faststart", beat_out)
        print(f"  {beat}  {start:5.2f}-{end:5.2f} s  -> {beat_out.relative_to(ROOT)}")
    for name, at in marks.items():
        print(f"  {name:12s} {at:6.2f} s")


if __name__ == "__main__":
    main()
