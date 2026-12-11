#!/usr/bin/env python3
"""Audition voices for Klaus: every candidate reads the same lines, the ones he speaks in the opening.

  python3 draft-3/tools/audition.py      # -> draft-3/out/voice-audition/klaus-v4/

Candidates: George (his voice so far), three voices from the ElevenLabs library, and one voice designed
from a description. Library and designed voices are added to the account (named "Klaus audition - ...");
nothing is ever deleted here. Each candidate reads one ElevenLabs v3 generation at stability 1.0, so the
four lines come out as one performance. Results are cached: delete a wav to redo it.
Writes NN-name.wav per candidate, reel.wav (all of them, a short tone between each) and voices.txt.
"""
import base64
import importlib.util
import subprocess
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "draft-3/out/voice-audition/klaus-v4"
API = "https://api.elevenlabs.io/v1"
TEXT = ("[low, menacing] I have robbed the richest merchants in Europe. [pause] "
        "[shouting] Hear me, all of you! Today, we [pause] [flatly] Yes. [pause] [flatly, unbothered] Aye.")
PREFIX = "Klaus audition - "
LIBRARY = [   # (search term, name as it starts in the library): picked for a mythic captain, not a cartoon pirate
    ("deep gravelly", "Ralf Eisend"),        # old, German: deep and gravelly audiobook voice
    ("viking", "Viking Bjorn"),              # "epic medieval raider", gravelly and deep
    ("epic narrator", "Jasper Vayne"),       # "epic grim dark narrator", British
]
DESIGN = ("A weathered North Sea sea captain in his fifties: a deep, rasping, slow bass baritone with a faint "
          "North German accent; commanding and dangerous, never theatrical. Close, intimate recording.")
DESIGN_PREVIEW = ("I have robbed the richest merchants in Europe, and I have buried better men than any of you. "
                  "Hear me, all of you. Today we sail for Hamburg, and tonight the city will know my name. "
                  "Yes. Aye. That is all.")


def headers():
    spec = importlib.util.spec_from_file_location("dub_d2", ROOT / "draft-2/cut/dub.py")
    dub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dub)
    return {"xi-api-key": dub.key()}


def mine(h):
    return {v["name"]: v["voice_id"] for v in requests.get(f"{API}/voices", headers=h, timeout=30).json()["voices"]}


def from_library(h, have, search, name):
    label = PREFIX + name
    if label in have:
        return label, have[label]
    found = requests.get(f"{API}/shared-voices", headers=h, timeout=30,
                         params={"search": search, "gender": "male", "language": "en", "page_size": 30}).json()["voices"]
    v = next(v for v in found if v["name"].startswith(name))
    r = requests.post(f"{API}/voices/add/{v['public_owner_id']}/{v['voice_id']}", headers=h, json={"new_name": label}, timeout=60)
    if r.status_code != 200:
        print(f"  {name}: could not add ({r.status_code}): {r.text[:200]}")
        return None
    return label, r.json()["voice_id"]


def designed(h, have):
    label = PREFIX + "designed captain"
    if label in have:
        return label, have[label]
    r = requests.post(f"{API}/text-to-voice/design", headers=h, timeout=180,
                      json={"voice_description": DESIGN, "model_id": "eleven_ttv_v3", "text": DESIGN_PREVIEW})
    if r.status_code != 200:
        print(f"  designed voice: {r.status_code}: {r.text[:200]}")
        return None
    previews = r.json()["previews"]
    for k, p in enumerate(previews):     # keep the previews to compare; the first is saved
        (OUT / f"design-preview-{k + 1}.mp3").write_bytes(base64.b64decode(p["audio_base_64"]))
    r = requests.post(f"{API}/text-to-voice", headers=h, timeout=60,
                      json={"voice_name": label, "voice_description": DESIGN, "generated_voice_id": previews[0]["generated_voice_id"]})
    if r.status_code != 200:
        print(f"  designed voice: could not save ({r.status_code}): {r.text[:200]}")
        return None
    return label, r.json()["voice_id"]


def read(h, voice_id, wav):
    if wav.exists():
        return
    r = requests.post(f"{API}/text-to-speech/{voice_id}?output_format=mp3_44100_128", headers=h, timeout=180,
                      json={"text": TEXT, "model_id": "eleven_v3", "seed": 1,
                            "voice_settings": {"stability": 1.0, "similarity_boost": 0.8}})
    if r.status_code != 200:
        sys.exit(f"{wav.name}: {r.status_code}: {r.text[:300]}")
    mp3 = wav.with_suffix(".mp3")
    mp3.write_bytes(r.content)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", str(wav)], check=True)
    mp3.unlink()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    h = headers()
    have = mine(h)
    george = next(i for n, i in have.items() if n.split(" - ")[0] == "George")
    cands = [("George (current)", george)]
    for search, name in LIBRARY:
        c = from_library(h, have, search, name)
        if c:
            cands.append(c)
    c = designed(h, have)
    if c:
        cands.append(c)

    wavs, lines = [], []
    for k, (label, vid) in enumerate(cands, 1):
        name = label.replace(PREFIX, "")
        wav = OUT / f"{k:02d}-{name.split(' (')[0].replace(' ', '-').lower()}.wav"
        read(h, vid, wav)
        wavs.append(wav)
        lines.append(f"{k:02d}  {name:24s} {vid}  {wav.name}")
        print(f"  {k:02d} {name}")
    (OUT / "voices.txt").write_text("\n".join(lines) + "\n")

    tone = OUT / "tone.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=f=880:d=0.25", "-af", "volume=0.15,apad=pad_dur=0.6",
                    "-ac", "1", "-ar", "44100", str(tone)], check=True)
    seq = [tone] + [x for w in wavs for x in (w, tone)]
    inputs = sum((["-i", str(p)] for p in seq), [])
    graph = "".join(f"[{i}:a]" for i in range(len(seq))) + f"concat=n={len(seq)}:v=0:a=1[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[a]", str(OUT / "reel.wav")], check=True)
    tone.unlink()
    print(f"Wrote {OUT.relative_to(ROOT)}/reel.wav ({len(wavs)} voices, in order) and voices.txt")


if __name__ == "__main__":
    main()
