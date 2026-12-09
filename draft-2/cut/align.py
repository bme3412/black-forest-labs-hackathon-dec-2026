"""Warp a dubbed line onto the timing of the speech it replaces, so syllables land on the mouths.

  python3.13 draft-2/cut/align.py CLIP.mp4 START LENGTH VOICE.wav OUT.wav

The clip's generated speech (START..START+LENGTH) and the voice line are compared frame by frame
(MFCC features, dynamic time warping). The resulting time map, smoothed and limited to sensible
stretch, drives rubberband, which time-stretches the voice without changing its pitch.
Needs torchaudio (the 3.13 framework Python has it) and rubberband (Homebrew).
"""
import subprocess, sys, tempfile
from pathlib import Path

import numpy as np
import torch
import torchaudio

SR, HOP = 16000, 160          # 10 ms frames
KEY_EVERY = 8                 # a time-map key every 80 ms
MIN_RATE, MAX_RATE = 0.55, 1.8  # local stretch limits (output/input)


def load(path, start=None, length=None):
    cmd = ["ffmpeg", "-v", "error"]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}", "-t", f"{length:.3f}"]
    cmd += ["-i", str(path), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.check_output(cmd), dtype=np.float32).copy()


MFCC = torchaudio.transforms.MFCC(sample_rate=SR, n_mfcc=20,
                                  melkwargs={"n_fft": 512, "hop_length": HOP, "n_mels": 40})


def features(x):
    m = MFCC(torch.from_numpy(x)).numpy()[1:]           # drop c0 (loudness)
    d = np.diff(m, axis=1, prepend=m[:, :1])
    f = np.vstack([m, d]).T
    f = (f - f.mean(0)) / (f.std(0) + 1e-6)
    energy = np.log(np.convolve(x ** 2, np.ones(HOP) / HOP, "same")[::HOP][: len(f)] + 1e-8)
    return f, energy


def dtw(a, b):
    """Path from (0,0) to (n-1,m-1) minimising Euclidean frame distance."""
    cost = np.sqrt(((a[:, None, :] - b[None, :, :]) ** 2).sum(-1))
    n, m = cost.shape
    acc = np.full((n + 1, m + 1), np.inf)
    acc[0, 0] = 0
    for i in range(1, n + 1):
        row, prev = acc[i], acc[i - 1]
        c = cost[i - 1]
        for j in range(1, m + 1):
            row[j] = c[j - 1] + min(prev[j - 1], prev[j], row[j - 1])
    i, j, path = n, m, []
    while i > 0 and j > 0:
        path.append((i - 1, j - 1))
        k = np.argmin([acc[i - 1, j - 1], acc[i - 1, j], acc[i, j - 1]])
        i, j = (i - 1, j - 1) if k == 0 else (i - 1, j) if k == 1 else (i, j - 1)
    return path[::-1]


def time_map(voice_frames, gen_frames, path):
    """Voice frame -> clip frame, monotonic, with local stretch kept within limits."""
    target = np.zeros(voice_frames)
    for vi, gi in path:
        target[vi] = gi if target[vi] == 0 else (target[vi] + gi) / 2
    target = np.maximum.accumulate(target)
    keys = list(range(0, voice_frames, KEY_EVERY)) + [voice_frames - 1]
    src, dst = [0], [0.0]
    for k in keys[1:]:
        step = k - src[-1]
        want = target[k] - dst[-1]
        dst.append(dst[-1] + float(np.clip(want, MIN_RATE * step, MAX_RATE * step)))
        src.append(k)
    scale = (gen_frames - 1) / dst[-1]                  # end exactly on the slot's end
    return src, [d * scale for d in dst]


FPS = 24
MOUTH = Path(__file__).with_name("mouth")   # build: swiftc -O draft-2/cut/mouth.swift -o draft-2/cut/mouth


def mouth_signal(clip, start, length):
    """Lip opening of the face that moves its mouth most in the slot, one value per video frame, or None."""
    import json
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-t", f"{length:.3f}", "-i", clip,
                        "-vf", f"fps={FPS}", f"{d}/%04d.jpg"], check=True)
        frames = [json.loads(l) for l in subprocess.check_output([str(MOUTH), d], text=True).splitlines()]
    tracks = []  # each: {"pos": (x, y), "vals": {frame: opening}}
    for k, faces in enumerate(frames):
        for x, y, h, op in faces:
            near = [t for t in tracks if abs(t["pos"][0] - x) < 0.08 and abs(t["pos"][1] - y) < 0.12]
            t = near[0] if near else tracks.append({"pos": (x, y), "vals": {}}) or tracks[-1]
            t["pos"], t["vals"][k] = (x, y), op
    tracks = [t for t in tracks if len(t["vals"]) >= 0.6 * len(frames)]
    if not tracks:
        return None
    speech = voice_envelope(load(clip, start, length))[: len(frames)]

    def filled(t):
        sig = np.array([t["vals"].get(k, np.nan) for k in range(len(frames))])
        idx = np.arange(len(sig)); ok = ~np.isnan(sig)
        return np.convolve(np.interp(idx, idx[ok], sig[ok]), np.ones(3) / 3, "same")

    def fit(sig):  # the speaker's lips move with the speech generated alongside them
        n = min(len(sig), len(speech))
        return float(np.corrcoef(sig[:n], speech[:n])[0, 1]) if np.std(sig[:n]) > 0 else -1

    scored = sorted(((fit(filled(t)), filled(t)) for t in tracks), key=lambda x: -x[0])
    return scored[0][1] if scored[0][0] > 0.15 else None


def voice_envelope(x):
    per = SR // FPS
    e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), per)) / per)
    return np.convolve(e, np.ones(3) / 3, "same")


def znorm(v):
    return (v - v.mean()) / (v.std() + 1e-9)


def stack(v):
    z = znorm(v)
    return np.vstack([z, np.gradient(z) * 2]).T


MAX_STRETCH = 1.3   # overall: the line may be at most 30% slower or faster than spoken


def dtw_cost(a, b):
    cost = np.sqrt(((a[:, None, :] - b[None, :, :]) ** 2).sum(-1))
    n, m = cost.shape
    acc = np.full((n + 1, m + 1), np.inf)
    acc[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            acc[i, j] = cost[i - 1, j - 1] + min(acc[i - 1, j - 1], acc[i - 1, j], acc[i, j - 1])
    return acc[n, m] / (n + m)


def main():
    """Prints a last line 'OFFSET LENGTH': where in the slot the aligned line starts, and how long it is."""
    clip, start, length, voice, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
    vox = load(voice)
    spoken = len(vox) / SR
    target = float(np.clip(length, spoken / MAX_STRETCH, spoken * MAX_STRETCH))
    mouth = mouth_signal(clip, start, length)
    global HOP, KEY_EVERY
    offset = 0.0
    if mouth is not None and len(mouth) > 6:
        HOP, KEY_EVERY, how = SR // FPS, 2, "mouth"   # frames are now video frames
        env = stack(voice_envelope(vox))
        win = max(4, min(len(mouth), int(round(target * FPS))))
        if win < len(mouth):   # slot longer than the line: find where along the mouths it fits best
            best = min(range(0, min(len(mouth) - win, int(0.3 * FPS)) + 1),   # stay near the generated speech
                       key=lambda o: dtw_cost(env, stack(mouth[o:o + win])))
            offset = best / FPS
            mouth = mouth[best:best + win]
        target = len(mouth) / FPS
        src, dst = time_map(len(env), len(mouth), dtw(env, stack(mouth)))
    else:
        how = "speech"
        gen = load(clip, start, target)
        fg, _ = features(gen)
        fv, _ = features(vox)
        src, dst = time_map(len(fv), len(fg), dtw(fv, fg))
    vox_sr = int(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate",
                                          "-of", "csv=p=0", voice]).split()[0])
    per = vox_sr * HOP / SR
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        last = 0  # rubberband's R3 engine returns NaN ratios if the map starts with '0 0'; the start is implied
        for s, d in zip(src, dst):
            s, d = min(int(s * per), len(vox) * vox_sr // SR - 1), int(d * per)
            if s > last:
                f.write(f"{s} {d}\n")
                last = s
        mapfile = f.name
    subprocess.run(["rubberband", "-q", "-3", "-D", f"{target:.4f}", "-M", mapfile, voice, out],
                   check=True, capture_output=True)
    Path(mapfile).unlink()
    print(f"aligned to {how}: {spoken:.2f}s -> {target:.2f}s at +{offset:.2f}s in a {length:.2f}s slot", file=sys.stderr)
    print(f"{offset:.3f} {target:.3f}")


if __name__ == "__main__":
    main()
