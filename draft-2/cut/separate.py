"""Split each take's audio into FLUX's voice and everything else (room, storm, effects) with Demucs.

  python3.13 draft-2/cut/separate.py all          # every non-Fail take with dialogue in dub.json
  python3.13 draft-2/cut/separate.py 2D 1         # one take

Writes draft-2/out/stems/CLIP.tN.vocals.wav and CLIP.tN.bed.wav. dub.py uses the bed under a dubbed
line, so only the generated voice is removed and the effects stay. Takes already split are skipped.
"""
import functools, json, subprocess, sys
from pathlib import Path

import numpy as np
import torch
from demucs.apply import apply_model
from demucs.pretrained import get_model

ROOT = Path(__file__).resolve().parents[2]
DUB = json.loads((ROOT / "draft-2/review/dub.json").read_text())
VIDEO = ROOT / "draft-2/out/video"
STEMS = ROOT / "draft-2/out/stems"
SR = 44100


@functools.cache
def model():
    m = get_model("htdemucs")
    m.eval()
    return m


def video(clip, take):
    return VIDEO / f"{clip}.draft{'' if int(take) == 1 else '.' + str(take)}.mp4"


def separate(clip, take):
    vocals, bed = STEMS / f"{clip}.t{take}.vocals.wav", STEMS / f"{clip}.t{take}.bed.wav"
    if vocals.exists() and bed.exists():
        return
    STEMS.mkdir(parents=True, exist_ok=True)
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(video(clip, take)), "-vn", "-ac", "2",
                                   "-ar", str(SR), "-f", "f32le", "-"])
    x = torch.from_numpy(np.frombuffer(raw, dtype=np.float32).copy()).view(-1, 2).T   # (2, samples)
    ref = x.mean(0)
    mean, std = ref.mean(), ref.std() + 1e-8
    with torch.no_grad():
        sources = apply_model(model(), ((x - mean) / std)[None], device="cpu")[0] * std + mean
    v = sources[model().sources.index("vocals")]
    for path, y in ((vocals, v), (bed, x - v)):   # bed = everything but the voice
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(path)],
                       input=y.T.contiguous().numpy().astype(np.float32).tobytes(), check=True)
    print(f"  {clip} t{take}: split")


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "all":
        for clip, d in DUB.items():
            for take, tk in d["takes"].items():
                if tk["grade"] != "Fail":
                    separate(clip, take)
    else:
        separate(args[0], args[1])


if __name__ == "__main__":
    main()
