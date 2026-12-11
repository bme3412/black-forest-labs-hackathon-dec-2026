#!/usr/bin/env python3
"""Give each on-camera speaker one voice in draft 3. Klaus is "Ralf Eisend" from the ElevenLabs library
(picked by ear from draft-3/out/voice-audition/klaus-v4/, 10 Dec); Voss and Anna keep draft 2's voices.

  python3 draft-3/tools/voice.py              # -> draft-3/out/scene-N/dub/NAME.mp4 (picture untouched)
  python3 draft-3/tools/voice.py --pick list  # four takes of one shared read; keeps the most consistent

Klaus's lines are read with ElevenLabs v3, directed with [tags], and every scene's lines are ONE
generation (READS), split at the long pauses: separate generations drift apart in timbre. "v3" fits a
read to his mouth with draft 2's align.py; "v3even" stretches it evenly to the span instead (when the
warp breaks a word); "v3vo" (voice-over) places it at the span's start.
--pick READ makes takes 1-4 of a read, checks each part's words (faster-whisper) and scores how alike
the parts sound (speaker embeddings, pyannote), then caches the best; the takes stay in
out/voice-audition/reads/ to listen to.
Other speakers: "sts" converts the clip's own performance (speech-to-speech) where FLUX said the right
words; "tts" reads the line fresh and fits it to the mouth.
Each clip's sound is split with Demucs into voice and everything else; only the voice inside the
speaker's spans is replaced, so the belch, the storm and the room all stay.
Run this before the cut_sceneN.py scripts. A clip may have several entries (one per speaker); they are
applied in turn. Each clip's entries are recorded beside its dub, and a clip is redone when they change. Results are cached; delete a dub to redo it.
"""
import hashlib
import importlib.util
import json
import math
import struct
import subprocess
import sys
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
D1, D2, D3 = ROOT / "draft-1", ROOT / "draft-2", ROOT / "draft-3"
S1, S2, S3, S4 = D3 / "out/scene-1", D3 / "out/scene-2", D3 / "out/scene-3", D3 / "out/scene-4"
S9 = D3 / "out/scene-9"   # the founders (scene-9.md)
S7, S8 = D3 / "out/scene-7", D3 / "out/scene-8"   # the boarding (scene-7.md), the plank (scene-8.md)
S6 = D3 / "out/scene-6"   # scene-6.md, the plan (scene 5, the bargain, has no Klaus lines)
PY313 = "/Library/Frameworks/Python.framework/Versions/3.13/bin/python3"
KLAUS_VOICE = "A9evEp8yGjv4c3WsIKuY"   # Klaus: "Ralf Eisend" (ElevenLabs library), picked 10 Dec over George
ACCOUNTANT = "pqHfZKP75CvOlQylNhV4"   # the older accountant ("...Arr?", scene-7.md): "Bill" from the ElevenLabs library
VOSS = "cjVigY5qzO86Huf0OWal"   # Voss: draft 2's voice for him (draft-2/cut/dub.py CAST)
FADE = 0.05

# name, scene folder, source clip, how, the speaker's spans in seconds (None = the whole clip), text for "tts",
# and optionally the speaker (Klaus when left out)
LINES = [
    # The opening. 1A, 1C and 2D are one read ("@opening"), so the V.O., the speech and "Yes."/"Aye." are one voice.
    ("1A", S1, D1 / "out/video/1A.mp4", "v3vo", [(1.6, 6.0)], "@opening/0"),   # "I have robbed the richest merchants in Europe."
    ("1C", S1, D2 / "out/video/1C.draft.2.mp4", "v3", [(1.2, 5.04)], "@opening/1"),   # "Hear me, all of you! Today, we-"
    ("2TY", S1, S1 / "video/2TY.draft.mp4", "v3", [(0.0, 2.45)], "@yell/0"),   # on his call tile: "We TAKE what is OURS!"
    ("2TY", S1, S1 / "video/2TY.draft.mp4", "v3", [(3.25, 4.2)], "@yell/1"),   # "We will-" (Sabine cuts him off; cut_scene1.py)
    ("2D", S1, S1 / "video/2D.draft.mp4", "v3", [(0.0, 0.85)], "@opening/2"),   # "Yes."
    ("2D", S1, S1 / "video/2D.draft.mp4", "v3", [(2.35, 3.4)], "@opening/3"),   # "Aye."
    # read fresh (11 Dec): converted from FLUX's own delivery it came out 14 dB under Klaus's lines, too quiet to hear
    ("2D", S1, S1 / "video/2D.draft.mp4", "tts", [(0.95, 2.35)], "That was a litre.", "Anna"),
    # Scene 2 (the interview)
    # 3A-2 is stretched evenly: align.py's warp opened a gap inside "maritime" ("married time").
    ("3A-2", S2, S2 / "video/3A-2.draft.2.mp4", "v3even", [(0.0, 3.9)], "@interview/0"),   # "International maritime M&A and divestitures."
    ("3C", S2, S2 / "video/3C.draft.mp4", "v3", [(0.0, 2.5)], "@interview/1"),         # "Almost exclusively."
    # Scene 3 (the all-hands). Voss is on the hall's PA.
    ("4A", S3, S3 / "video/4A.draft.mp4", "sts", [(1.4, 5.0)], None, "Voss"),
    ("4B", S3, S3 / "video/4B.draft.mp4", "tts", [(1.0, 4.6)], "Built on six centuries of responsible stewardship.", "Voss"),
    # 4C is read fresh: converted, "rightsize" came out as "you're rights as".
    ("4C", S3, S3 / "video/4C.draft.mp4", "tts", [(0.0, 5.6)], "Which is why, to protect that legacy, we are taking the opportunity to rightsize.", "Voss"),
    # 4G and 4J are read fresh (10 Dec): converted, they came out as "We are being invited..." and "I'd love to be
    # passionate", and the plank (scene-8.md) quotes both lines back at him word for word.
    ("4G", S3, S3 / "video/4G.draft.mp4", "tts", [(0.0, 5.8)], "Nobody is being cut. They're being invited to explore other opportunities.", "Voss"),
    ("4J", S3, S3 / "video/4J.draft.mp4", "tts", [(0.3, 3.0)], "Thank you, Klaus. I love your passion.", "Voss"),
    ("4D", S3, S3 / "video/4D.draft.mp4", "v3", [(2.6, 6.0)], "@allhands/0"),   # "The hold is full. And you are cutting the crew."
    ("4H", S3, S3 / "video/4H.draft.mp4", "v3", [(0.5, 5.5)], "@allhands/1"),   # "I have made men that offer. They were standing on a plank."
    # Scene 4 (the list). Draft 2's night-office takes; every line there came out garbled, so all are read fresh.
    ("5A-1", S4, D2 / "out/video/5A-1.draft.2.mp4", "tts", [(0.0, 3.6)], "The executive bonus pool. Forty million.", "Anna"),
    ("5A-2", S4, D2 / "out/video/5A-2.draft.2.mp4", "tts", [(0.0, 2.75)], "And the eleven salaries that pay for it.", "Anna"),
    ("5D", S4, D2 / "out/video/5D.draft.mp4", "v3", [(0.0, 1.3)], "@list/0"),   # "You are on it." inside the 1.3 s scene 4 shows; part 1 is the V.O.
    ("5D", S4, D2 / "out/video/5D.draft.mp4", "tts", [(3.5, 4.6)], "I formatted it.", "Anna"),
    # Scene 7 (the plan, scene-6.md). FLUX garbled most words, so Anna is read fresh; Klaus's "Friday. We sail." (@plan/1)
    # is placed by cut_scene6.py after 7K, off his mouth.
    ("7E", S6, S6 / "video/7E.draft.mp4", "tts", [(0.0, 5.25)], "So we all lost our jobs. Great! Klaus, as team leader, what's next? A mutiny?", "Anna"),
    ("7E", S6, S6 / "video/7E.draft.mp4", "v3", [(5.6, 7.9)], "@plan/0"),   # "No. Mutinies get you hanged."
    ("7F", S6, S6 / "video/7F.draft.mp4", "tts", [(0.0, 0.8)], "Then what?", "Anna"),
    ("7F", S6, S6 / "video/7F.draft.mp4", "tts", [(4.25, 7.1)], "Unbelievable. They haven't even taken me off the calendar.", "Anna"),
    # Scene 8 (the boarding, scene-7.md). FLUX's words are gibberish in all four; every line is read fresh.
    ("8N", S7, S7 / "video/8N.draft.mp4", "tts", [(0.6, 3.2)], "Klaus… how old are you, exactly?", "Anna"),
    ("8T", S7, S7 / "video/8T.draft.mp4", "tts", [(3.3, 4.9)], "Is this the team-building?", "Felix"),
    # 8V replaces draft 2's 8G ("Wait. This is piracy."): Voss answers Felix, and talks himself into the word.
    ("8V", S7, S7 / "video/8V.draft.mp4", "tts", [(0.0, 1.35)], "No, Felix.", "Voss"),
    ("8V", S7, S7 / "video/8V.draft.mp4", "tts", [(2.1, 4.4)], "These are aggrieved former employees.", "Voss"),
    ("8V", S7, S7 / "video/8V.draft.mp4", "tts", [(4.65, 6.4)], "We are paying them to go away.", "Voss"),
    ("8V", S7, S7 / "video/8V.draft.mp4", "tts", [(8.75, 9.75)], "They're pirates.", "Voss"),
    ("8L", S7, S7 / "video/8L.draft.mp4", "v3", [(2.5, 5.0)], "@raid/0"),   # "Finally. Something we agree on."
    # 8R is take 2: in take 1 the row talked and gestured through the silence.
    ("8R", S7, S7 / "video/8R.draft.2.mp4", "tts3", [(2.45, 4.25)], "[tentative, hopeful, doing a bad pirate voice] Arrrrrrrr, matey?", "Accountant"),
    ("8R", S7, S7 / "video/8R.draft.2.mp4", "tts", [(4.3, 4.95)], "Don't.", "Anna"),
    # Scene 9 (the plank, scene-8.md). Klaus's lines are parts 1-3 of the read "raid", the boarding's read.
    ("9P-3", S8, S8 / "video/9P-3.draft.mp4", "v3", [(0.0, 1.85)], "@raid/1"),    # "Nobody is being cut."
    ("9P-3", S8, S8 / "video/9P-3.draft.mp4", "v3", [(4.3, 7.15)], "@raid/2"),    # "You're being invited to explore other opportunities."
    ("9P-2", S8, S8 / "video/9P-2.draft.mp4", "tts", [(3.6, 5.85)], "Klaus. Can we take this offline?", "Voss"),
    ("9P-3B", S8, S8 / "video/9P-3B.draft.mp4", "v3", [(0.0, 2.7)], "@raid/3"),   # "Thank you, Voss. I love your passion."
    # Scene 10 (the founders, scene-9.md): Voss on the quay. Hinrich's lines are laid on by cut_scene9.py.
    ("10Q", S9, S9 / "video/10Q.draft.mp4", "tts", [(0.0, 1.25)], "It's me.", "Voss"),
    ("10Q", S9, S9 / "video/10Q.draft.mp4", "tts", [(2.8, 3.6)], "He's back.", "Voss"),
    ("10Q", S9, S9 / "video/10Q.draft.mp4", "tts", [(5.5, 6.95)], "Get me the founders.", "Voss"),
]
# Klaus's lines, one v3 generation per scene, split at the [long pause]s. Stability 1.0 is v3's steadiest.
# The cached take of each is the one --pick chose; "seed" records which.
READS = {
    "opening": dict(scene=S1, stability=1.0, seed=1, parts=[
        "[low, menacing] I have robbed the richest merchants in Europe.",
        "[shouting] Hear me, all of you! Today, we",
        "[flatly] Yes.",
        "[flatly, unbothered] Aye."]),
    "yell": dict(scene=S1, stability=1.0, seed=2, parts=[     # 1b, through his headset; its own read, after "opening"
        "[shouting] We TAKE what is OURS!",
        "[shouting] We will!"]),
    "interview": dict(scene=S2, stability=1.0, seed=3, parts=[
        "[dry, matter-of-fact] International maritime M&A and divestitures.",
        "[dry] Almost exclusively."]),
    "allhands": dict(scene=S3, stability=1.0, seed=1, parts=[
        "[quiet, steely] The hold is full. And you are cutting the crew.",
        "[cold, slow] I have made men that offer. They were standing on a plank."]),
    "list": dict(scene=S4, stability=1.0, seed=1, parts=[
        "[quietly] You are on it.",
        "[low, grave] I have lost a ship. I have never lost a crew."]),
    "plan": dict(scene=S6, stability=1.0, seed=3, parts=[
        "[flatly] No. Mutinies get you hanged.",
        "[quietly, certain] Friday. We sail."]),
    "raid": dict(scene=S7, stability=1.0, seed=4, parts=[     # the boarding and the plank: one read, so one voice
        "[calm, amused] Finally. Something we agree on.",
        "[calm, flat] Nobody is being cut.",
        "[calm, flat] You're being invited to explore other opportunities.",
        "[calm, almost kind] Thank you, Voss. I love your passion."]),
}
PA = "highpass=f=140,lowpass=f=7500,aecho=0.8:0.5:50|110:0.22|0.12,"   # Voss through the hall's speakers (scene 3 only)

SPLIT = """
import sys; sys.path.insert(0, sys.argv[1])
from pathlib import Path
import separate
separate.video = lambda clip, take: Path(sys.argv[2])
separate.STEMS = Path(sys.argv[3])
separate.separate(sys.argv[4], 1)
"""


def key():
    for line in (ROOT / ".env").read_text().splitlines():
        if line.startswith("ELEVENLABS_API_KEY="):
            return line.split("=", 1)[1].strip().strip("\"'")
    sys.exit("No ELEVENLABS_API_KEY in .env")


def duration(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(path)]))


def rms(path, spans):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"])
    x = struct.unpack(f"{len(raw) // 2}h", raw)
    picked = [v for a, b in spans for v in x[int(a * 16000):int(b * 16000)]]
    return math.sqrt(sum(v * v for v in picked) / max(len(picked), 1)) or 1.0


def gate(spans):
    terms = [f"clip(min((t-{a - FADE:.3f})/{FADE}\\,({b + FADE:.3f}-t)/{FADE})\\,0\\,1)" for a, b in spans]
    expr = terms[0]
    for t in terms[1:]:
        expr = f"max({expr}\\,{t})"
    return expr


def main():
    headers = {"xi-api-key": key()}
    spec = importlib.util.spec_from_file_location("dub_d2", D2 / "cut/dub.py")
    dub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dub)
    dub.CAST["Klaus"]["voice_id"] = KLAUS_VOICE
    dub.CAST["Voss"]["voice_id"] = VOSS
    dub.CAST["Accountant"] = {"voice_id": ACCOUNTANT, "say": "Fred"}
    ids = {"Klaus": KLAUS_VOICE, "Voss": VOSS, "Anna": dub.CAST["Anna"]["voice_id"],
           "Felix": dub.CAST["Felix"]["voice_id"], "Accountant": ACCOUNTANT}
    if "--pick" in sys.argv:
        return pick(sys.argv[sys.argv.index("--pick") + 1])

    groups = {}
    for entry in LINES:
        groups.setdefault(entry[0], []).append(entry)
    for name, entries in groups.items():
        scene, raw = entries[0][1], entries[0][2]
        out = scene / "dub" / f"{name}.mp4"
        sig = json.dumps([[e[3], e[4], e[5], (e[6:] or ["Klaus"])[0]] for e in entries]
                         + [read_path(e[5][1:].split("/")[0]).name for e in entries if (e[5] or "").startswith("@")])
        side = out.with_suffix(".json")
        if out.exists() and "--force" not in sys.argv and (
                (side.exists() and side.read_text() == sig) or (not side.exists() and len(entries) == 1)):
            print(f"{name}: kept {out.name}")
            continue
        cur = raw
        for i, (_, _, _, how, spans, text, *who) in enumerate(entries):
            speaker = who[0] if who else "Klaus"
            step = out if i == len(entries) - 1 else scene / "dub" / f"{name}.step{i}.mp4"
            cur = voice_one(name, scene, cur, how, spans, text, speaker, ids[speaker], i, step, headers, dub)
        side.write_text(sig)


def v3_read(text):
    read, part = text[1:].split("/")
    return shared_read(read, int(part))


def read_text(spec):
    return " [long pause] ".join(spec["parts"])


def read_path(read):
    """The cached take of READ: named by its voice, text and stability (not the seed --pick chose)."""
    spec = READS[read]
    h = hashlib.sha1(f"{KLAUS_VOICE}|{read_text(spec)}|{spec['stability']}".encode()).hexdigest()[:10]
    return spec["scene"] / "voice" / f"read-{read}-{h}.wav"


def generate(read, seed, out):
    spec = READS[read]
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{KLAUS_VOICE}?output_format=mp3_44100_128",
                      headers={"xi-api-key": key()}, timeout=180,
                      json={"text": read_text(spec), "model_id": "eleven_v3", "seed": seed,
                            "voice_settings": {"stability": spec["stability"], "similarity_boost": 0.8}})
    if r.status_code != 200:
        sys.exit(f"{read}: v3 {r.status_code}: {r.text[:300]}")
    out.parent.mkdir(parents=True, exist_ok=True)
    mp3 = out.with_suffix(".mp3")
    mp3.write_bytes(r.content)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", str(out)], check=True)
    mp3.unlink()


def split(whole, lines):
    """Cut WHOLE into LINES parts at its LINES-1 longest pauses (runs of 10 ms frames below -40 dBFS)."""
    x = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(whole), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"])
    n = len(x) // 320
    loud = [math.sqrt(sum(v * v for v in struct.unpack_from("<160h", x, k * 320)) / 160) / 32768 > 0.01 for k in range(n)]
    gaps, start = [], None
    for k, on in enumerate(loud + [True]):
        if not on and start is None:
            start = k
        elif on and start is not None:
            if start > 0 and k < n:
                gaps.append((k - start, start / 100, k / 100))
            start = None
    gaps = sorted(sorted(gaps, reverse=True)[:lines - 1], key=lambda g: g[1])
    edges = [0.0] + [t for _, a, b in gaps for t in (a + 0.05, b - 0.05)] + [n / 100]
    outs = []
    for part in range(lines):
        out = whole.parent / f"{whole.stem}.{part}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(whole), "-ss", f"{edges[2 * part]:.3f}",
                        "-to", f"{edges[2 * part + 1]:.3f}", str(out)], check=True)
        outs.append(out)
    return outs


def shared_read(read, part):
    """Line PART of READ, from its cached take (made with the seed in READS if --pick has not run)."""
    whole = read_path(read)
    if not whole.exists():
        generate(read, READS[read]["seed"], whole)
    return split(whole, len(READS[read]["parts"]))[part]


SCORE = """
import json, subprocess, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, torch
from faster_whisper import WhisperModel
from pyannote.audio import Model, Inference
inf = Inference(Model.from_pretrained("pyannote/wespeaker-voxceleb-resnet34-LM"), window="whole")
wm = WhisperModel("small.en", compute_type="int8")
def load(f): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"]),np.float32).copy()
def emb(x): return np.asarray(inf({"waveform": torch.from_numpy(x)[None], "sample_rate": 16000})).ravel()
words = lambda t: [w.strip(".,!?-").lower() for w in t.split() if w.strip(".,!?-")]
out = []
for take in json.load(open(sys.argv[1])):
    heard = [" ".join(s.text for s in wm.transcribe(p)[0]) for p in take["parts"]]
    norm = lambda t: [{"aye": "i"}.get(w, w) for w in words(t.replace("&", " and "))]   # whisper writes "Aye" as "I"
    ok = all(norm(t) == norm(h) for t, h in zip(take["texts"], heard))
    x = [load(p) for p in take["parts"]]
    e = [emb(v) for v in x if len(v) > 0.6 * 16000]
    sims = [float(a @ b / np.linalg.norm(a) / np.linalg.norm(b)) for i, a in enumerate(e) for b in e[i + 1:]]
    out.append({"seed": take["seed"], "ok": ok, "sim": sum(sims) / len(sims) if sims else 0.0, "heard": heard})
print(json.dumps(out))
"""


def pick(read):
    """Takes 1-4 of READ; cache the take whose parts are all heard right and sound most alike."""
    spec = READS[read]
    folder = D3 / "out/voice-audition/reads"
    takes = []
    for seed in (1, 2, 3, 4):
        whole = folder / f"{read}-s{seed}.wav"
        if not whole.exists():
            generate(read, seed, whole)
        texts = [p.split("]")[-1].strip() for p in spec["parts"]]
        takes.append({"seed": seed, "whole": str(whole), "parts": [str(p) for p in split(whole, len(spec["parts"]))], "texts": texts})
    job = folder / f"{read}-takes.json"
    job.write_text(json.dumps(takes))
    r = subprocess.run([PY313, "-c", SCORE, str(job)], capture_output=True, text=True, check=True)
    scores = json.loads(r.stdout.strip().splitlines()[-1])
    for sc in scores:
        print(f"  take {sc['seed']}: {'words ok ' if sc['ok'] else 'WORDS OFF'} similarity {sc['sim']:.3f}  {sc['heard']}")
    good = [sc for sc in scores if sc["ok"]] or scores
    best = max(good, key=lambda sc: sc["sim"])
    subprocess.run(["cp", takes[best["seed"] - 1]["whole"], str(read_path(read))], check=True)
    print(f"{read}: take {best['seed']} cached as {read_path(read).relative_to(ROOT)}; set seed={best['seed']} in READS to record it")


def voice_one(name, scene, src, how, spans, text, speaker, vid, i, out, headers, dub):
    """Replace SPEAKER's voice inside SPANS of SRC; step I of the clip's lines. Returns OUT."""
    stems, work = scene / "stems", scene / "dub"
    work.mkdir(parents=True, exist_ok=True)
    tag = f"{name}.george" if i == 0 else f"{name}.{speaker.lower()}{i}"   # step 0 keeps the names earlier runs cached
    if i:
        for old in stems.glob(f"{tag}.t1.*.wav"):
            old.unlink()                                             # a later step splits a fresh intermediate
    subprocess.run([PY313, "-c", SPLIT, str(D2 / "cut"), str(src), str(stems), tag], check=True, capture_output=True)
    vocals, bed = stems / f"{tag}.t1.vocals.wav", stems / f"{tag}.t1.bed.wav"
    length = duration(src)
    spans = spans or [(0.0, length)]
    new = work / (f"{name}.george.wav" if i == 0 else f"{name}.{speaker.lower()}{i}.wav")

    if how == "sts":
        at = 0.0
        if not new.exists():
            mono = work / f"{name}.in.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vocals), "-ac", "1", "-ar", "44100", str(mono)], check=True)
            with open(mono, "rb") as f:
                r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{vid}?output_format=mp3_44100_128",
                                  headers=headers, data={"model_id": "eleven_multilingual_sts_v2", "remove_background_noise": "false"},
                                  files={"audio": ("in.wav", f, "audio/wav")}, timeout=300)
            if r.status_code != 200:
                sys.exit(f"{name}: speech-to-speech {r.status_code}: {r.text[:300]}")
            mp3 = new.with_suffix(".mp3")
            mp3.write_bytes(r.content)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", str(new)], check=True)
            mp3.unlink(); mono.unlink()
        gain = min(rms(vocals, spans) / rms(new, spans), 4.0)     # as loud as the voice it replaces
        keep = spans
    elif how == "v3even":              # stretched evenly to the span: words stay whole, sync stays close
        (a, b), = spans
        read = v3_read(text)
        tempo = duration(read) / (b - a)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(read), "-af", f"atempo={tempo:.4f}", "-ac", "1", "-ar", "44100",
                        str(new)], check=True)
        at, gain, keep = a, 1.0, [(a, b)]
        print(f"  {name} {speaker}: stretched x{1 / tempo:.2f} to the {b - a:.2f} s span")
    elif how.startswith("v3vo"):       # voice-over: no mouth to fit, so the read starts at the span
        (a, b), = spans
        read = v3_read(text)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(read), "-ac", "1", "-ar", "44100", str(new)], check=True)
        at = a
        gain = 1.0                     # on top of the storm, not matched to FLUX's buried line
        keep = [(a, max(b, a + duration(new)))]
    else:
        dub.VOICE = scene / "voice"
        if how.startswith("v3"):
            read = v3_read(text)
        else:
            # "tts3" reads with v3, which acts the [directions] in the text; plain "tts" is the steadier v2
            read = dub.voice_line(speaker, text, name, False, seed=1,   # the seed keeps these reads apart from earlier caches
                                  **({"model": "eleven_v3"} if how == "tts3" else {}))
        (a, b), = spans
        r = subprocess.run([PY313, str(D2 / "cut/align.py"), str(src), f"{a:.3f}", f"{b - a:.3f}", str(read), str(new)],
                           check=True, capture_output=True, text=True)
        off, spoken = (float(v) for v in r.stdout.split()[-2:])
        at, gain = a + off, 1.0
        keep = [(a, max(b, at + spoken))]
        print(f"  {name} {speaker}: {r.stderr.strip().splitlines()[-1]}")

    g = gate(keep)
    graph = (f"[1:a]aresample=44100,aformat=channel_layouts=stereo[bed];"
             f"[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=eval=frame:volume=1-{g}[old];"
             f"[3:a]aresample=44100,aformat=channel_layouts=stereo,{PA if speaker == 'Voss' and scene == S3 else ''}volume={gain:.3f},adelay={int(at * 1000)}:all=1,apad,"
             f"atrim=0:{length:.3f},volume=eval=frame:volume={g if how == 'sts' else '1'}[new];"
             f"[bed][old][new]amix=inputs=3:normalize=0:duration=first[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-i", str(bed), "-i", str(vocals), "-i", str(new),
                    "-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    str(out)], check=True)
    print(f"{name} {speaker}: {how} -> {out.relative_to(ROOT)}  (gain {gain:.2f})")
    return out

if __name__ == "__main__":
    main()
