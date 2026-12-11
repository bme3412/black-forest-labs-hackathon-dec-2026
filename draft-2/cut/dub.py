"""Dub the lines FLUX got wrong, and keep FLUX's own audio everywhere else.

Each take keeps its generated audio by default. A line is dubbed only when it is flagged in
draft-2/review/dub.json (takes -> N -> "dub": one true/false per line), which the review page sets.
A dubbed line is voiced by ElevenLabs, warped onto the speaking face's lip movement (align.py),
and laid over the clip's background stem (separate.py), so only FLUX's voice is removed and the
room, storm and effects stay.

  python3 draft-2/cut/dub.py serve                  # review page with per-line dub toggles, http://localhost:8765
  python3 draft-2/cut/dub.py all                    # build every take's mix from its flags -> out/dub/CLIP.tN.mp4
  python3 draft-2/cut/dub.py preview                # every line dubbed, for comparison -> out/dub/CLIP.tN.all.mp4
  python3 draft-2/cut/dub.py clip 2D 1              # one take's mix
  python3 draft-2/cut/dub.py readings               # generate the directed and paced readings of lines with a "direction"
  python3 draft-2/cut/dub.py page                   # rewrite draft-2/review/dub.html only
  python3 draft-2/cut/dub.py voices                 # list the ElevenLabs voices on the account
  add --say to use macOS voices as placeholders (no key needed)

Run separate.py first; without a take's stems the line is muted under the dub as before.
ElevenLabs needs ELEVENLABS_API_KEY in .env and a voice_id per speaker in CAST below.
"""
import hashlib, html, json, os, shutil, subprocess, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
REVIEW = ROOT / "draft-2/review"
DUB = json.loads((REVIEW / "dub.json").read_text())
VIDEO = ROOT / "draft-2/out/video"
VOICE = ROOT / "draft-2/out/voice"   # one cached file per speaker and line
STEMS = ROOT / "draft-2/out/stems"   # from separate.py
OUT = ROOT / "draft-2/out/dub"
FADE = 0.06    # crossfade between FLUX's full audio and its background stem, seconds
PORT = 8765
LOCK = threading.Lock()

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


READINGS = ["original", "directed 1", "directed 2", "directed 3", "paced"]


def reading_line(clip, i, reading, say=False):
    """Wav for line I of CLIP in READING: 0 the original read (v2), 1-3 v3 with the line's direction
    tags on seeds 1-3, 4 v2 at a speed that brings it close to the mouths' length."""
    x = DUB[clip]["lines"][i]
    base = voice_line(x["speaker"], x["line"], clip, say)
    if reading == 0 or say or not x.get("direction"):
        return base
    if reading in (1, 2, 3):
        return voice_line(x["speaker"], x["direction"], clip, say, model="eleven_v3", seed=reading)
    slots = sorted(p[i][2] for t in DUB[clip]["takes"] for p in [placements(clip, t)])
    speed = min(max(duration(base) / slots[len(slots) // 2], 0.7), 1.2)
    return voice_line(x["speaker"], x["line"], clip, say, speed=round(speed, 2))


def voice_line(speaker, text, clip, say, model="eleven_multilingual_v2", seed=None, speed=None):
    """Return a cached wav of SPEAKER saying TEXT."""
    VOICE.mkdir(parents=True, exist_ok=True)
    tag = "say" if say else "el"
    extra = "" if model == "eleven_multilingual_v2" and seed is None and speed is None else f"|{model}|{seed}|{speed}"
    h = hashlib.sha1(f"{tag}|{speaker}|{text}|{clip in SHOUT}{extra}".encode()).hexdigest()[:10]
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
    if model == "eleven_v3":   # v3 reads the [direction] tags; it takes stability 0, 0.5 or 1 and ignores speed
        settings = {"stability": 0.5, "similarity_boost": 0.8}
    else:
        settings = {"stability": 0.3 if clip in SHOUT else 0.5, "similarity_boost": 0.8, "style": 0.6 if clip in SHOUT else 0.3}
        if speed:
            settings["speed"] = speed
    body = {"text": clean, "model_id": model, "voice_settings": settings}
    if seed is not None:
        body["seed"] = seed
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                      headers={"xi-api-key": key()}, json=body, timeout=120)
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


def video(clip, take):
    return VIDEO / f"{clip}.draft{'' if int(take) == 1 else '.' + str(take)}.mp4"


def flags(clip, take):
    """One bool per scripted line: True = dub it, False = keep FLUX's audio (the default)."""
    n = len(DUB[clip]["lines"])
    got = DUB[clip]["takes"][str(take)].get("dub") or []
    return [bool(v) for v in got[:n]] + [False] * (n - len(got))


def readings(clip, take):
    """Chosen reading per line (index into READINGS), 0 by default."""
    n = len(DUB[clip]["lines"])
    got = DUB[clip]["takes"][str(take)].get("reading") or []
    return [int(v) for v in got[:n]] + [0] * (n - len(got))


def aligned(src, clip, take, i, wav, start, length):
    """align.py's warp of WAV onto the slot, cached with the offset and length it reports."""
    out = VOICE / "aligned" / f"{clip}.t{take}.{i}.wav"
    meta = out.with_suffix(".json")
    key = [wav.name, round(start, 3), round(length, 3)]
    if out.exists() and meta.exists():
        m = json.loads(meta.read_text())
        if m["key"] == key:
            return out, m["off"], m["len"], m["how"]
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([PY313, str(Path(__file__).with_name("align.py")), str(src), f"{start:.3f}",
                        f"{length:.3f}", str(wav), str(out)], check=True, capture_output=True, text=True)
    off, n = (float(v) for v in r.stdout.split()[-2:])
    how = r.stderr.strip().splitlines()[-1]
    meta.write_text(json.dumps({"key": key, "off": off, "len": n, "how": how}))
    return out, off, n, how


def gate(spans):
    """ffmpeg expression that is 1 inside any span and 0 outside, ramping over FADE at each edge."""
    terms = [f"clip(min((t-{a - FADE:.3f})/{FADE}\\,({b + FADE:.3f}-t)/{FADE})\\,0\\,1)" for a, b in spans]
    expr = terms[0]
    for t in terms[1:]:
        expr = f"max({expr}\\,{t})"
    return expr


def dub(clip, take, say=False, which=None, dst=None):
    """Mix one take: FLUX's audio, with each line in WHICH (default: its flags) replaced by a dub."""
    src = video(clip, take)
    which = flags(clip, take) if which is None else which
    OUT.mkdir(parents=True, exist_ok=True)
    dst = dst or OUT / f"{clip}.t{take}{'.say' if say else ''}.mp4"
    if not any(which):
        shutil.copyfile(src, dst)   # nothing flagged: FLUX's audio untouched
        return dst
    clip_len = duration(src)
    bed = STEMS / f"{clip}.t{take}.bed.wav"
    inputs = ["-i", str(src)] + (["-i", str(bed)] if bed.exists() else [])
    filters, spans, mix = [], [], []
    for i, (x, start, length) in enumerate(placements(clip, take), start=1):
        if not which[i - 1]:
            continue
        gen0, gen1 = start, start + length            # where FLUX's own speech for this line sits
        wav = reading_line(clip, i - 1, readings(clip, take)[i - 1], say)
        speed = duration(wav) / length
        tempo = min(speed, 1.3) if speed > 1.05 else 1.0  # speed up to fit, never slow down
        how = f"tempo {tempo:.2f}"
        if not say and "off-screen" not in x["speaker"] and speed <= 1.7:
            wav, off, length, how = aligned(src, clip, take, i, wav, start, length)
            start, tempo = start + off, 1.0
        n = len(inputs) // 2
        inputs += ["-i", str(wav)]
        filters.append(f"[{n}:a]atempo={tempo:.3f},adelay={int(start * 1000)}:all=1[v{n}]")
        spoken = duration(wav) / tempo
        spans.append((max(min(gen0, start) - 0.1, 0), min(max(gen1, start + max(spoken, length)) + 0.15, clip_len)))
        mix.append(f"[v{n}]")
        print(f"  {clip} t{take} {x['speaker']}: {start:.1f}s, slot {length:.1f}s, {how}")
    g = gate(spans)
    graph = [f"[0:a]volume=eval=frame:volume=1-{g}[orig]"]
    beds = "[orig]"
    if bed.exists():
        graph.append(f"[1:a]volume=eval=frame:volume={g}[bed]")
        beds += "[bed]"
    else:
        print(f"  {clip} t{take}: no stems, so the line is muted under the dub (run separate.py)")
    graph += filters
    graph.append(f"{beds}{''.join(mix)}amix=inputs={len(mix) + beds.count('[')}:normalize=0:duration=first[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(graph), "-map", "0:v",
                    "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(dst)], check=True)
    return dst


def takes():
    for clip, d in DUB.items():
        for take, tk in d["takes"].items():
            if tk["grade"] != "Fail":
                yield clip, take


def page():
    """Write review/dub.html: each take with FLUX / all-dubbed / mix players and a dub toggle per line."""
    grades = {}
    for row in (REVIEW / "grades.tsv").read_text().splitlines():
        c, t, g, note = row.split("\t")
        grades[(c, t)] = (g, note)
    e = html.escape
    out = ["""<!doctype html><meta charset=utf-8><title>Dub review</title><style>
body{font:15px/1.4 system-ui;background:#111;color:#ddd;margin:24px}h2{margin:32px 0 4px}
.takes{display:flex;gap:12px;flex-wrap:wrap}.take{background:#1c1c1c;padding:8px;border-radius:6px;width:560px}
video{width:100%}.g{font-weight:700}.Keep{color:#6d6}.Maybe{color:#fc5}.Fail{color:#f66}.tx{color:#999;font-size:13px}
.src button{background:#2a2a2a;color:#ddd;border:1px solid #444;border-radius:4px;padding:3px 10px;margin:4px 4px 4px 0;cursor:pointer}
.src button.on{background:#9cf;color:#111;border-color:#9cf}.ln{display:block;margin:4px 0;cursor:pointer}.ln input{margin-right:6px}
.busy{opacity:.5}#note{background:#2a2010;border:1px solid #654;padding:8px 12px;border-radius:6px}</style>
<h1>Dub review</h1>
<p>Every take keeps FLUX's own audio unless a line is ticked. A ticked line is dubbed with its ElevenLabs voice, synced to
the mouth, over the clip's background (FLUX's voice removed, room and effects kept). <b>FLUX</b> plays the take as
generated, <b>All dubbed</b> plays every line dubbed, <b>Mix</b> plays what the cut will use. Ticking a box rebuilds
the mix (a few seconds) and switches to it. Lines with a direction have a reading menu: <b>original</b> is the first
plain read, <b>directed 1-3</b> are three performances of the direction (hover the menu to see it), <b>paced</b> is a plain
read slowed or sped to the mouths so it needs less stretching. Picking a reading ticks the line.</p>
<p id=note hidden>Opened as a file, so the toggles can't save. Run <code>python3 draft-2/cut/dub.py serve</code> and use
<a href="http://localhost:8765/review/dub.html">localhost:8765/review/dub.html</a>.</p>"""]
    for clip, d in DUB.items():
        ts = [t for c, t in takes() if c == clip]
        if not ts:
            continue
        out.append(f"<h2>{e(clip)}</h2><div class=takes>")
        for t in ts:
            g, note = grades.get((clip, t), (d["takes"][t]["grade"], ""))
            heard = REVIEW / "text" / f"{clip}.t{t}.txt"
            raw = f"../out/video/{video(clip, t).name}"
            mixed = f"../out/dub/{clip}.t{t}.mp4"
            out.append(f"<div class=take data-clip='{e(clip)}' data-take='{t}' data-flux='{raw}' "
                       f"data-all='../out/dub/{clip}.t{t}.all.mp4' data-mix='{mixed}'>"
                       f"<video src='{mixed if (OUT / f'{clip}.t{t}.mp4').exists() else raw}' controls preload=metadata></video>"
                       "<div class=src><button data-s=flux>FLUX</button><button data-s=all>All dubbed</button>"
                       "<button data-s=mix class=on>Mix</button></div>")
            for i, (x, on, rd) in enumerate(zip(d["lines"], flags(clip, t), readings(clip, t))):
                pick = ""
                if x.get("direction"):
                    opts = "".join(f"<option value={k}{' selected' if k == rd else ''}>{name}</option>"
                                   for k, name in enumerate(READINGS))
                    pick = f" <select data-line={i} title='{e(x['direction'])}'>{opts}</select>"
                out.append(f"<label class=ln><input type=checkbox data-line={i}{' checked' if on else ''}>"
                           f"dub {e(x['speaker'])}: &ldquo;{e(x['line'])}&rdquo;</label>{pick}")
            out.append(f"<div><span class='g {g}'>take {t}: {g}</span> {e(note)}</div>"
                       f"<div class=tx>FLUX said: {e(heard.read_text().strip()) if heard.exists() else ''}</div></div>")
        out.append("</div>")
    out.append("""<script>
const served = location.protocol.startsWith('http');
if (!served) document.getElementById('note').hidden = false;
function play(card, s) {
  const v = card.querySelector('video'), t = v.currentTime, was = !v.paused;
  v.src = card.dataset[s] + '?' + Date.now(); v.currentTime = t;
  v.addEventListener('loadedmetadata', () => { v.currentTime = t; if (was) v.play(); }, {once: true});
  card.querySelectorAll('.src button').forEach(b => b.classList.toggle('on', b.dataset.s === s));
}
document.querySelectorAll('.take').forEach(card => {
  card.querySelectorAll('.src button').forEach(b => b.onclick = () => play(card, b.dataset.s));
  const boxes = [...card.querySelectorAll('input[type=checkbox]')];
  async function save() {
    const dub = boxes.map(b => b.checked);
    const reading = boxes.map(b => { const s = card.querySelector(`select[data-line="${b.dataset.line}"]`); return s ? +s.value : 0; });
    card.classList.add('busy');
    const r = await fetch('/flag', {method: 'POST', body: JSON.stringify({clip: card.dataset.clip, take: card.dataset.take, dub, reading})});
    card.classList.remove('busy');
    if (!r.ok) { alert(await r.text()); return false; }
    play(card, 'mix');
    return true;
  }
  boxes.forEach(box => {
    box.disabled = !served;
    box.onchange = async () => { if (!await save()) box.checked = !box.checked; };
  });
  card.querySelectorAll('select').forEach(sel => {
    sel.disabled = !served;
    sel.onchange = () => { boxes[+sel.dataset.line].checked = true; save(); };  // picking a reading means dub it
  });
});
</script>""")
    (REVIEW / "dub.html").write_text("\n".join(out))
    return REVIEW / "dub.html"


class Review(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT / "draft-2"), **k)

    def do_POST(self):
        if self.path != "/flag":
            return self.send_error(404)
        try:
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            clip, take, which = body["clip"], str(body["take"]), [bool(v) for v in body["dub"]]
            with LOCK:
                DUB[clip]["takes"][take]["dub"] = which
                if "reading" in body:
                    DUB[clip]["takes"][take]["reading"] = [int(v) for v in body["reading"]]
                (REVIEW / "dub.json").write_text(json.dumps(DUB, ensure_ascii=False, indent=1))
                dub(clip, take)
            self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
        except Exception as err:
            self.send_response(500); self.end_headers(); self.wfile.write(str(err).encode())

    def send_head(self):
        """Serve byte ranges, which browsers need to play and seek video."""
        rng = self.headers.get("Range")
        path = Path(self.translate_path(self.path.split("?")[0]))
        if not rng or not path.is_file():
            return super().send_head()
        size = path.stat().st_size
        a, _, b = rng.removeprefix("bytes=").partition("-")
        start = int(a) if a else max(size - int(b), 0)
        end = min(int(b) if a and b else size - 1, size - 1)
        f = path.open("rb")
        f.seek(start)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(str(path)))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.remaining = end - start + 1
        return f

    def copyfile(self, src, dst):
        n = getattr(self, "remaining", None)
        if n is None:
            return super().copyfile(src, dst)
        while n > 0:
            chunk = src.read(min(65536, n))
            if not chunk:
                break
            dst.write(chunk)
            n -= len(chunk)
        self.remaining = None

    def log_message(self, *a):
        pass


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
        for clip, take in takes():
            dub(clip, take, say)
        print(OUT)
    elif args[0] == "preview":
        for clip, take in takes():
            dub(clip, take, say, which=[True] * len(DUB[clip]["lines"]), dst=OUT / f"{clip}.t{take}.all.mp4")
        print(OUT)
    elif args[0] == "readings":   # generate every reading of every directed line, so the page can switch fast
        for clip, d in DUB.items():
            for i, x in enumerate(d["lines"]):
                if x.get("direction"):
                    for k in range(1, len(READINGS)):
                        print(f"  {clip} {x['speaker']} {READINGS[k]}: {duration(reading_line(clip, i, k)):.2f}s")
    elif args[0] == "page":
        print(page())
    elif args[0] == "serve":
        page()
        print(f"http://localhost:{PORT}/review/dub.html")
        ThreadingHTTPServer(("127.0.0.1", PORT), Review).serve_forever()


if __name__ == "__main__":
    main()
