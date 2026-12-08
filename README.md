# Störtebeker & Co.

An entry for the Black Forest Labs × RTL "TV Series with RTL" track (December 2026). The brief is in `guidelines.md`.

Hamburg, 1400: Klaus Störtebeker is beheaded and keeps walking, straight into a cubicle at Hansa Global. He is still a pirate, and still a **living Old Master oil painting** in an office where everyone else is photographic. Nobody mentions it. When the executives keep their bonuses and cut eleven of his colleagues, he leads a mutiny.

All images and video were generated with **FLUX 3.1 Image** and **FLUX 3 Video**.

## Watch

- `cut/trailer-v6.mp4`: trailer cut, 2:27, 1920×1080, clip audio only (no music yet)
- `cut/vertical-v6.mp4`: 9:16 cutdown for vertical and short-form, 1:00
- `storyboard/animatic.mp4`: the storyboard as an animatic
- Selected stills and clips: https://stortebeker-storyboard.vercel.app/media/

## Read

| File | What it is |
|---|---|
| `submission-note.md` | The idea, the characters, where it lives, and how it was made with FLUX |
| `plan.md` | Series pitch |
| `script-v6.md` | Trailer script (v6: the "paint is Klaus's world" rule) |
| `script-v6-as-cut.md` | The trailer as actually cut: timecodes, picture and the dialogue that is heard, with the lines the edit loses |
| `prompts.md` | Every FLUX prompt and `flux.py` command, in order. Edit this file. |
| `prompts-expanded.md` | The same with every `{{BLOCK}}` filled in, ready to paste (generated) |
| `archive/` | Earlier scripts and prompt versions |

## Files

| Path | Contents |
|---|---|
| `out/characters/` | Identity and costume sheets (photographic sheets; painted sheets for Klaus and for 1400) |
| `out/plates/` | Location plates |
| `out/keyframes/` | Keyframes for every clip |
| `out/video/NAME.mp4` | Enhanced final clips (drafts and draft caches are not committed) |
| `out/log.jsonl` | Every FLUX request: prompt, settings, cost, result |
| `storyboard/` | Storyboard frames, `shots.json`, page source, animatic builder |

## Rebuild

```sh
echo 'BFL_API_KEY=...' > .env          # your Black Forest Labs key (never commit it)
python3 build_prompts.py                # prompts.md -> prompts-expanded.md
python3 flux.py image K-02 --images out/characters/K-01.jpg   # any still, by name
python3 flux.py video 2B --mode i2v --aspect 16:9 --duration 6 \
  --keyframes out/keyframes/KF-2B.jpg out/keyframes/KF-2B-END.jpg
python3 flux.py enhance 2B --cache out/video/2B.draft.bin --resolution fhd
python3 cut/assemble.py                 # trailer from the clips in out/video
python3 cut/vertical.py                 # 9:16 cutdown
python3 storyboard/build.py             # storyboard frames and animatic
```

`flux.py` stops submitting jobs once the spend in `out/log.jsonl` reaches `BUDGET_USD`.

## What we learned

- **Keeping Klaus painted in video:** a locked-off camera, plus painted start *and* end keyframes. With a start frame only, he drifted toward photographic wherever the model reframed.
- **Moderation:** FLUX refused ("Protected Content") new compositions that put Klaus with a photographic woman whose face is visible, although each passes alone. Building those frames in two steps works: Klaus first, then an edit that adds her. The recipe for each keyframe is in `prompts.md`.
- **Coverage keyframes:** build reverse angles and close-ups (4C, 4D, 5C, 8I) as edits of the scene's master keyframe, not fresh from the plate. Composed from the plate alone, the room came out empty or different and the people did not carry over. Likewise, a transition clip should start from a frame of the shot it cuts out of, at the cut point, not from that shot's first keyframe.
- **Reviewing a cut:** `python3 cut/transitions.py` writes one image per cut, a frame every 0.5 s and contact sheets to `cut/transitions/`. The v7 retake list in `prompts.md` came from that review.
- **Cost:** about $0.14 per still with references, $0.02 per text-to-image still, $0.06/s for video drafts, $0.15/s for enhancing to `hd` and $0.24/s for `fhd`.
