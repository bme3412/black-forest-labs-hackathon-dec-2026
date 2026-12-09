"""Replace the generated voices in Phase D drafts with dubbed lines.

The video model got most lines wrong, so every on-camera line is voiced separately and laid
where that take's generated speech sat (the mouths follow it). The clip's own audio is kept
between lines for ambience and muted under them.

  python3 draft-2/cut/dub.py voices                 # list the ElevenLabs voices on the account
  python3 draft-2/cut/dub.py clip 2D 1              # dub one take -> draft-2/out/dub/2D.t1.mp4
  python3 draft-2/cut/dub.py all                    # dub every Keep and Maybe take
  add --say to use macOS voices as placeholders (no key needed)

Timing comes from draft-2/review/dub.json (built from each take's speech spans).
ElevenLabs needs ELEVENLABS_API_KEY in .env and a voice_id per speaker in CAST below.
"""
import hashlib, json, os, subprocess, sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
DUB = json.loads((ROOT / "draft-2/review/dub.json").read_text())
VIDEO = ROOT / "draft-2/out/video"
VOICE = ROOT / "draft-2/out/voice"   # one cached file per speaker and line
OUT = ROOT / "draft-2/out/dub"

# Fill voice_id from `dub.py voices`. Briefs follow the V_ blocks in prompts.md.
CAST = {
    "Klaus":   {"voice_id": "N2lVS1w4EtoT3dr4eOWO", "say": "Daniel", "brief": "low gravelly baritone, faint North German accent, slow and flat; shouts only where scripted"},
    "Anna":    {"voice_id": "Xb7hH8MSUJpSbSDYk0k2", "say": "Moira", "brief": "quiet dry alto, flat and tired, an accountant at the end of a double shift"},
    "Voss":    {"voice_id": "cjVigY5qzO86Huf0OWal", "say": "Reed (English (UK))", "brief": "soft smooth tenor, a chairman reading prepared remarks, never raised"},
    "Felix":   {"voice_id": "TX3LPaxmHKxFdv7VOQHJ", "say": "Fred", "brief": "fast, loud and bright, a young founder pitching on stage"},
    "Sabine":  {"voice_id": "cgSgspJ2msm6clMCkdW9", "say": "Samantha", "brief": "bright and friendly, sing-song lift at the end of each line"},
    "Chairman (off-screen)": {"voice_id": "onwK4e9ZLuTAKqWW03F9", "say": "Eddy (English (UK))", "brief": "soft and smooth, a chairman at a press conference"},
}
TRIM = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
PY313 = "/Library/Frameworks/Python.framework/Versions/3.13/bin/python3"  # has torchaudio, for align.py
SHOUT = {"1C", "2B"}  # lines delivered at full voice


def key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    env = ROOT / ".env"
    if not k and env.exists():
        for line in env.read_text().splitlines():
            if line.strip().startswith("ELEVENLABS_API_KEY="):
                k = line.split("=", 1)[1].strip().strip("\"'")
    if not k:
        sys.exit("No ELEVENLABS_API_KEY in .env (or pass --say for placeholders).")
    return k


def duration(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(path)]))


def voice_line(speaker, text, clip, say):
    """Return a cached wav of SPEAKER saying TEXT."""
    VOICE.mkdir(parents=True, exist_ok=True)
    tag = "say" if say else "el"
    h = hashlib.sha1(f"{tag}|{speaker}|{text}|{clip in SHOUT}".encode()).hexdigest()[:10]
    wav = VOICE / f"{speaker.split()[0]}-{h}.{tag}.wav"
    if wav.exists():
        return wav
    clean = text.strip("…—").strip()
    if say:
        aiff = wav.with_suffix(".aiff")
        subprocess.run(["say", "-v", CAST[speaker]["say"], "-o", str(aiff), clean], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(aiff), "-ar", "44100", "-ac", "1", str(wav)], check=True)
        aiff.unlink()
        return wav
    vid = CAST[speaker]["voice_id"] or sys.exit(f"No voice_id for {speaker} in CAST.")
    settings = {"stability": 0.3 if clip in SHOUT else 0.5, "similarity_boost": 0.8, "style": 0.6 if clip in SHOUT else 0.3}
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                      headers={"xi-api-key": key()}, json={"text": clean, "model_id": "eleven_multilingual_v2",
                                                           "voice_settings": settings}, timeout=120)
    if r.status_code != 200:
        sys.exit(f"ElevenLabs {r.status_code}: {r.text[:300]}")
    mp3 = wav.with_suffix(".mp3")
    mp3.write_bytes(r.content)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-af", TRIM, "-ar", "44100", "-ac", "1", str(wav)], check=True)
    mp3.unlink()
    return wav


def placements(clip, take):
    """For each scripted line: (line, start, target length). Each speech span of the take goes to the
    line whose beat it overlaps most, so two speakers never share a slot."""
    d = DUB[clip]
    spans = d["takes"][str(take)]["speech"]
    wins = []
    for x in d["lines"]:
        a, b = (float(v.rstrip("s")) for v in x["window"].split("-")) if x["window"] else (0.0, 99.0)
        wins.append((a, b))
    owned = [[] for _ in wins]
    for s0, s1, _ in spans:
        overlap = [max(0.0, min(s1, b + 0.5) - max(s0, a)) for a, b in wins]  # generated speech often runs late
        if max(overlap) > 0:
            owned[overlap.index(max(overlap))].append((s0, s1))
    out = []
    for x, (a, b), own in zip(d["lines"], wins, owned):
        start, end = (own[0][0], own[-1][1]) if own else (a, min(b, a + 3))
        out.append((x, start, max(end - start, 0.4)))
    return out


def dub(clip, take, say=False):
    src = VIDEO / f"{clip}.draft{'' if int(take) == 1 else '.' + str(take)}.mp4"
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / f"{clip}.t{take}{'.say' if say else ''}.mp4"
    clip_len = duration(src)
    inputs, filters, mutes, mix = ["-i", str(src)], [], [], []
    for i, (x, start, length) in enumerate(placements(clip, take), start=1):
        wav = voice_line(x["speaker"], x["line"], clip, say)
        speed = duration(wav) / length
        tempo = min(speed, 1.3) if speed > 1.05 else 1.0  # speed up to fit, never slow down
        how = f"tempo {tempo:.2f}"
        if not say and "off-screen" not in x["speaker"] and speed <= 1.7:
            warped = VOICE / "aligned" / f"{clip}.t{take}.{i}.wav"
            warped.parent.mkdir(exist_ok=True)
            r = subprocess.run([PY313, str(Path(__file__).with_name("align.py")), str(src), f"{start:.3f}",
                                f"{length:.3f}", str(wav), str(warped)], check=True, capture_output=True, text=True)
            off, length = (float(v) for v in r.stdout.split()[-2:])
            start += off
            wav, tempo, how = warped, 1.0, r.stderr.strip().splitlines()[-1]
        inputs += ["-i", str(wav)]
        filters.append(f"[{i}:a]atempo={tempo:.3f},adelay={int(start * 1000)}:all=1[v{i}]")
        spoken = duration(wav) / tempo
        mutes.append(f"between(t,{max(start - 0.1, 0):.2f},{min(start + max(spoken, length) + 0.15, clip_len):.2f})")
        mix.append(f"[v{i}]")
        print(f"  {clip} t{take} {x['speaker']}: {start:.1f}s, slot {length:.1f}s, {how}")
    bed = f"[0:a]volume=0.0:enable='{'+'.join(mutes)}'[bed]" if mutes else "[0:a]anull[bed]"
    graph = ";".join([bed] + filters + [f"[bed]{''.join(mix)}amix=inputs={len(mix) + 1}:normalize=0:duration=first[a]"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(dst)], check=True)
    return dst


def main():
    args = [a for a in sys.argv[1:] if a != "--say"]
    say = "--say" in sys.argv
    if not args:
        sys.exit(__doc__)
    if args[0] == "voices":
        r = requests.get("https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": key()}, timeout=60)
        r.raise_for_status()
        for v in r.json()["voices"]:
            labels = ", ".join(f"{k}={val}" for k, val in (v.get("labels") or {}).items())
            print(f"{v['voice_id']}  {v['name']:<24} {labels}")
    elif args[0] == "clip":
        print(dub(args[1], args[2], say))
    elif args[0] == "all":
        for clip, d in DUB.items():
            for take, tk in d["takes"].items():
                if tk["grade"] != "Fail":
                    dub(clip, take, say)
        print(OUT)


if __name__ == "__main__":
    main()
