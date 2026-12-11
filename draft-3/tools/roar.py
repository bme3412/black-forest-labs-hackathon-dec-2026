#!/usr/bin/env python3
"""The crew's roar for beat 1a: "STÖRTEBEKER!" chanted by a crowd, on the beat of 1K's picture.

  python3 draft-3/tools/roar.py      # -> draft-3/out/scene-1/sfx/roar.wav

FLUX's own chant in 1K came out as "Srauda bango!", so the name is built here: nine distinct ElevenLabs
voices (men and women, like the crew) each shout it once with v3; every chant beat places all nine,
each a little early or late, louder or softer, left or right. Under them: a wordless crowd roar from
ElevenLabs sound effects, and 1K's own chant, low, for the room. The beats follow 1K's chant (every 1.7 s
from 0.05 s) and continue past it, for LENGTH seconds, so the roar can run on under 1B and 1C; the cut
stops it dead at the call tile. Also fetches raid.wav, the battle under 1R (the raid), mixed in by the cut.
Every download is cached in sfx/; delete roar.wav to remix.
"""
import json
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
import requests

import voice

SFX = voice.S1 / "sfx"
OUT = SFX / "roar.wav"
CLIP = voice.S1 / "video/1K.draft.mp4"
LENGTH = 11.0
BEAT0, PERIOD = 0.05, 1.7
SR = 44100
CHANT = "[shouting] Störtebeker!"
CROWD = "A crew of thirty sailors roaring and cheering wildly on a wooden ship in a thunderstorm, fists and swords raised, no words"
RAID = ("A sea battle at night in a storm: a wooden ship burning with a roaring fire, timbers splintering and cracking, "
        "steel swords clashing, grappling hooks thudding into wood, men shouting, heavy rain, cinematic")
RAID_OUT = SFX / "raid.wav"
MEN = ["Adam", "Arnold", "Callum", "Clyde", "Daniel", "Patrick", "Bill", "Brian", "Roger", "Chris", "Eric", "Liam"]
WOMEN = ["Charlotte", "Matilda", "Alice", "Laura", "Sarah", "Lily"]
LEAD = "Adam"              # the clearest "Störtebeker" of the nine, on the beat and loudest
EXTRA = ["Klaus audition - Viking Bjorn", "Klaus audition - Jasper Vayne"]   # rough voices from the audition


def load(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32).copy()


def trim(x):
    on = np.flatnonzero(np.abs(x) > 0.02)
    return x[max(on[0] - 200, 0):on[-1] + 2000] if len(on) else x


def fetch(url, body, out, optional=False):
    if out.exists():
        return out
    r = requests.post(url, headers={"xi-api-key": voice.key()}, json=body, timeout=180)
    if r.status_code != 200:
        if optional:
            print(f"  skipped {out.name}: {r.status_code}: {r.text[:160]}")
            return None
        sys.exit(f"{out.name}: {r.status_code}: {r.text[:300]}")
    mp3 = out.with_suffix(".mp3")
    mp3.write_bytes(r.content)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", str(SR), str(out)], check=True)
    mp3.unlink()
    return out


def crew_voices():
    mine = requests.get("https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": voice.key()}, timeout=30).json()["voices"]
    by = {v["name"].split(" - ")[0] if not v["name"].startswith("Klaus audition") else v["name"]: v["voice_id"] for v in mine}
    picked = [n for n in EXTRA if n in by] + [n for n in MEN if n in by][:4] + [n for n in WOMEN if n in by][:3]
    return [(n, by[n]) for n in picked]


def main():
    SFX.mkdir(parents=True, exist_ok=True)
    rng = random.Random(1400)
    shouts, names = [], []
    for k, (name, vid) in enumerate(crew_voices()):
        wav = SFX / f"chant-{name.split(' - ')[-1].replace(' ', '-').lower()}.wav"
        fetch(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
              {"text": CHANT, "model_id": "eleven_v3", "seed": k + 1, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, wav)
        shouts.append(trim(load(wav)))
        names.append(name)
        print(f"  {name}")
    crowd = fetch("https://api.elevenlabs.io/v1/sound-generation",       # needs the key's sound_generation permission
                  {"text": CROWD, "duration_seconds": LENGTH, "prompt_influence": 0.5}, SFX / "crowd.wav", optional=True)
    crowd = load(crowd) if crowd else np.zeros(0, np.float32)
    fetch("https://api.elevenlabs.io/v1/sound-generation",                # under 1R; cut_scene1.py mixes it in
          {"text": RAID, "duration_seconds": 4.5, "prompt_influence": 0.6}, RAID_OUT)
    room = load(CLIP)

    n = int(LENGTH * SR)
    mix = np.zeros((n, 2), np.float32)
    beats = [BEAT0 + PERIOD * k for k in range(int((LENGTH - 0.6 - BEAT0) / PERIOD) + 1)]
    for t in beats:
        for k, s in enumerate(shouts):
            at = int((t + rng.uniform(-0.02, 0.04)) * SR)
            g, pan = rng.uniform(0.45, 0.9), rng.uniform(0.15, 0.85)
            if names[k] == LEAD:                           # the lead: on the beat, centre, loudest
                at, g, pan = int(t * SR), 1.6, 0.5
            seg = s[:max(0, min(len(s), n - at))] * g
            mix[at:at + len(seg), 0] += seg * (1 - pan) * 2 * 0.5
            mix[at:at + len(seg), 1] += seg * pan * 2 * 0.5
    mix *= 0.45                                            # nine voices at once
    c = crowd[:n] * 0.6
    mix[:len(c)] += c[:, None]
    r = room[:n] * 0.12
    mix[:len(r)] += r[:, None]
    mix /= max(1.0, float(np.abs(mix).max()) / 0.9)
    raw = SFX / "roar.raw.f32"
    raw.write_bytes(mix.astype(np.float32).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(raw),
                    "-af", "aecho=0.8:0.6:60|130:0.25|0.15", str(OUT)], check=True)   # a little deck and sea around it
    raw.unlink()
    (SFX / "roar.json").write_text(json.dumps({"beats": beats, "voices": len(shouts), "length": LENGTH}))
    print(f"Wrote {OUT.relative_to(voice.ROOT)}: {LENGTH:.1f} s, {len(shouts)} voices on {len(beats)} beats")


if __name__ == "__main__":
    main()
