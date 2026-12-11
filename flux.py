#!/usr/bin/env python3
"""Small client for the Black Forest Labs API (FLUX 3.1 Image, FLUX 3 Video).

The key is read from the BFL_API_KEY environment variable or from a .env file
next to this script. Every call is logged to out/log.jsonl with its prompt,
settings, cost and output file, and every result is downloaded straight away.

  python3 flux.py credits
  python3 flux.py image K-STEWARD --images cast/characters/K-02.jpg
  python3 flux.py image KF-2B --aspect 16:9 --images cast/characters/K-02.jpg cast/plates/P-OFFICE-DAY.jpg
  python3 flux.py video 2B --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-2B.jpg draft-2/out/keyframes/KF-2B-END.jpg
  python3 flux.py enhance 2B --cache draft-2/out/video/2B.draft.bin
  python3 flux.py --draft draft-1 video 3A ...   # a draft-1 (v6) prompt
  python3 flux.py --draft draft-3 --scene scene-1 video 2A ...   # filed under draft-3/out/scene-1/
  python3 flux.py spent

--draft picks the draft folder (default draft-2, or the DRAFT environment variable).
NAME is looked up in DRAFT/prompts-expanded.md unless --prompt or --prompt-file is given.
Videos are drafts unless --final is passed.

Results are filed by type: character sheets in cast/characters, plates (P-*) in
cast/plates, keyframes (KF-*) in DRAFT/out/keyframes and clips in DRAFT/out/video.
A second take of the same name is saved as NAME.2.ext.
"""
import argparse
import base64
import json
import os
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).parent
CAST = HERE / "cast"          # identity sheets and location plates, shared by every draft
LOG = HERE / "log.jsonl"      # one spend log for every draft
DRAFT = HERE / os.environ.get("DRAFT", "draft-2")  # set by --draft; holds prompts and out/
SCENE = ""  # set by --scene: a subfolder of DRAFT/out/ for drafts that file renders by scene
BASE = "https://api.bfl.ai"
BUDGET_USD = 145.0  # raised from 128 on 10 Dec for draft 3 scenes 7-9 (the boarding, the plank, the founders); ask before raising again
WAITING = {"Pending", "Reasoning", "Generating"}


def api_key():
    key = os.environ.get("BFL_API_KEY")
    env = HERE / ".env"
    if not key and env.exists():
        for line in env.read_text().splitlines():
            if line.strip().startswith("BFL_API_KEY="):
                key = line.split("=", 1)[1].strip().strip("\"'")
    if not key:
        sys.exit("No API key. Put BFL_API_KEY=... in a .env file next to flux.py.")
    return key


def headers():
    return {"x-key": api_key(), "Content-Type": "application/json"}


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


def find_prompt(name):
    """Return the prompt for NAME from the draft's prompts-expanded.md."""
    text = (DRAFT / "prompts-expanded.md").read_text(encoding="utf-8")
    key = re.escape(name)
    still = re.search(rf"^(?:\*\*|### ){key} ·[^\n]*\n(.*?)(?=^### |^## |^# |\Z)", text, re.S | re.M)
    if not still:
        sys.exit(f"No section for {name} in {DRAFT.name}/prompts-expanded.md")
    section, header = still.group(1), still.group(0).splitlines()[0]
    blocks = re.findall(r"```\n(.*?)\n```", section, re.S)
    if header.startswith("###"):
        blocks = [b for b in blocks if b.startswith("Core:")] or blocks[-1:]
    if not blocks:
        sys.exit(f"No prompt block found for {name}")
    prompt = blocks[0]
    if "[DESCRIPTION]" in prompt or "[COSTUME]" in prompt:
        sys.exit(f"{name} is a template. Pass the filled-in text with --prompt.")
    return prompt


def spent():
    total = 0.0
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            total += json.loads(line).get("cost_usd") or 0
    return total


def log(entry):
    entry["draft"] = DRAFT.name
    with LOG.open("a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def download(url, path):
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    Path(path).write_bytes(r.content)
    return str(path)


def folder_for(stem, ext):
    """Where a result belongs, from its name and file type: clips and keyframes in the
    draft's out/, plates and character sheets in the shared cast/."""
    if ext in ("mp4", "bin"):
        return DRAFT / "out" / SCENE / "video"
    if stem.startswith("KF-"):
        return DRAFT / "out" / SCENE / "keyframes"
    if stem.startswith("P-"):
        return CAST / "plates"
    return CAST / "characters"


def free_path(stem, ext):
    """<folder>/NAME.ext, or NAME.2.ext and so on, so takes are never overwritten."""
    folder = folder_for(stem, ext)
    folder.mkdir(parents=True, exist_ok=True)
    path, n = folder / f"{stem}.{ext}", 1
    while path.exists():
        n += 1
        path = folder / f"{stem}.{n}.{ext}"
    return path


def run(endpoint, body, name, ext, shown):
    """Submit a job, poll it, download the result and log everything."""
    if spent() >= BUDGET_USD:
        sys.exit(f"Budget guard: ${spent():.2f} already spent (limit ${BUDGET_USD:.2f}). Raise BUDGET_USD in flux.py to continue.")
    r = requests.post(f"{BASE}/v1/{endpoint}", headers=headers(), json=body, timeout=120)
    if r.status_code != 200:
        sys.exit(f"Submit failed ({r.status_code}): {r.text[:800]}")
    job = r.json()
    cost = job.get("cost")
    print(f"Submitted {name}: id {job['id']}, quoted cost {cost} credits")

    started, data = time.time(), {}
    while time.time() - started < 1200:
        time.sleep(3)
        try:
            p = requests.get(job["polling_url"], headers=headers(), timeout=60)
        except requests.RequestException:
            continue  # a dropped connection while polling; the job is still running and charged
        if p.status_code != 200:
            continue
        data = p.json()
        if data.get("status") not in WAITING:
            break
    status = data.get("status", "Timed out")
    result = data.get("result") or {}
    if data.get("cost") is not None:
        cost = data["cost"]

    entry = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"), "name": name, "endpoint": endpoint,
        "id": job["id"], "status": status, "cost_credits": cost,
        "cost_usd": round(cost / 100, 4) if cost is not None else None,
        "request": shown, "result_keys": sorted(result.keys()),
    }
    if status == "Ready" and result.get("sample"):
        entry["file"] = download(result["sample"], free_path(name, ext))
        if result.get("draft_cache"):
            entry["draft_cache"] = download(result["draft_cache"], free_path(name, "bin"))
    else:
        entry["details"] = data.get("details")
    log(entry)

    print(f"Status: {status}")
    if entry.get("file"):
        print(f"Saved:  {entry['file']}")
    if entry.get("draft_cache"):
        print(f"Cache:  {entry['draft_cache']}")
    if entry.get("details"):
        print(f"Details: {json.dumps(entry['details'])[:800]}")
    print(f"Cost:   {cost} credits. Total spent so far: ${spent():.2f}")
    if status != "Ready":
        sys.exit(1)


def cmd_credits(_):
    r = requests.get(f"{BASE}/v1/credits", headers=headers(), timeout=60)
    if r.status_code != 200:
        sys.exit(f"Failed ({r.status_code}): {r.text[:400]}")
    credits = r.json().get("credits")
    print(f"Balance: {credits} credits (${credits / 100:.2f})")


def cmd_spent(_):
    print(f"Logged spend: ${spent():.2f} of a ${BUDGET_USD:.2f} guard")


def prompt_for(args):
    if args.prompt:
        return args.prompt
    if args.prompt_file:
        return Path(args.prompt_file).read_text(encoding="utf-8").strip()
    return find_prompt(args.name)


def cmd_image(args):
    prompt = prompt_for(args)
    body = {"prompt": prompt, "mode": args.quality, "output_format": args.format}
    shown = dict(body)
    if args.images:
        body["images"] = [b64(p) for p in args.images]
        shown["images"] = args.images
        body["aspect_ratio"] = shown["aspect_ratio"] = args.aspect or "match_first_image"
        body["resolution"] = shown["resolution"] = args.resolution or "match_first_image"
    else:
        body["aspect_ratio"] = shown["aspect_ratio"] = args.aspect or "16:9"
        body["resolution"] = shown["resolution"] = args.resolution or "fhd"
    run("flux-3.1-image", body, args.name, "png" if args.format == "png" else "jpg", shown)


def cmd_video(args):
    prompt = prompt_for(args)
    body = {"mode": args.mode, "prompt": prompt, "aspect_ratio": args.aspect,
            "duration": args.duration, "generate_audio": not args.silent}
    if args.final:
        body["resolution"] = args.resolution
    else:
        body["draft"] = True
    shown = dict(body)
    if args.mode == "i2v":
        if not args.keyframes:
            sys.exit("i2v needs --keyframes")
        timed = [k.rsplit("@", 1) for k in args.keyframes if "@" in k]
        if timed and len(timed) != len(args.keyframes):
            sys.exit("Give every keyframe a time (path@seconds) or none of them.")
        if timed:
            body["keyframes"] = [[float(t), b64(p)] for p, t in timed]
        elif len(args.keyframes) == 1:
            body["keyframes"] = b64(args.keyframes[0])
        else:
            body["keyframes"] = [b64(p) for p in args.keyframes]
        shown["keyframes"] = args.keyframes
    run("flux-3-video", body, args.name if args.final else f"{args.name}.draft", "mp4", shown)


def cmd_enhance(args):
    body = {"mode": "draft_enhance", "draft_cache": b64(args.cache), "resolution": args.resolution}
    shown = {"mode": "draft_enhance", "draft_cache": args.cache, "resolution": args.resolution}
    run("flux-3-video", body, args.name, "mp4", shown)


def main():
    global DRAFT, SCENE
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draft", default=DRAFT.name, help="draft folder for prompts, keyframes and clips (default: %(default)s)")
    ap.add_argument("--scene", default="", help="file keyframes and clips under DRAFT/out/SCENE/ (e.g. scene-1); default: DRAFT/out/")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("credits").set_defaults(fn=cmd_credits)
    sub.add_parser("spent").set_defaults(fn=cmd_spent)

    def common(p):
        p.add_argument("name")
        p.add_argument("--prompt")
        p.add_argument("--prompt-file")

    im = sub.add_parser("image")
    common(im)
    im.add_argument("--images", nargs="+", help="reference images, in prompt order")
    im.add_argument("--aspect")
    im.add_argument("--resolution")
    im.add_argument("--quality", default="quality", choices=["quality", "fast"])
    im.add_argument("--format", default="jpeg", choices=["jpeg", "png"])
    im.set_defaults(fn=cmd_image)

    vi = sub.add_parser("video")
    common(vi)
    vi.add_argument("--mode", required=True, choices=["t2v", "i2v"])
    vi.add_argument("--aspect", required=True, choices=["21:9", "2:1", "16:9", "4:3", "1:1", "3:4", "9:16", "9:21"])
    vi.add_argument("--duration", required=True, type=int)
    vi.add_argument("--keyframes", nargs="+", help="image paths, optionally path@seconds")
    vi.add_argument("--final", action="store_true", help="full render instead of a draft")
    vi.add_argument("--resolution", default="fhd", choices=["hd", "fhd", "qhd", "uhd"])
    vi.add_argument("--silent", action="store_true")
    vi.set_defaults(fn=cmd_video)

    en = sub.add_parser("enhance")
    en.add_argument("name")
    en.add_argument("--cache", required=True, help="the .bin saved with a draft")
    en.add_argument("--resolution", default="fhd", choices=["hd", "fhd", "qhd", "uhd"])
    en.set_defaults(fn=cmd_enhance)

    args = ap.parse_args()
    DRAFT = HERE / args.draft
    SCENE = args.scene
    if not DRAFT.is_dir():
        sys.exit(f"No draft folder {args.draft}/")
    args.fn(args)


if __name__ == "__main__":
    main()
