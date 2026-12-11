# Störtebeker & Co.

An entry for the Black Forest Labs × RTL "TV Series with RTL" track (December 2026). The brief is in `guidelines.md`.

Hamburg, 1400: Klaus Störtebeker is beheaded and keeps walking, straight into a cubicle at Hansa Global. He is still a pirate, and still a **living Old Master oil painting** in an office where everyone else is photographic. Nobody mentions it. When the executives keep their bonuses and cut eleven of his colleagues, he leads a mutiny.

All images and video were generated with **FLUX 3.1 Image** and **FLUX 3 Video**.

## Drafts

| Folder | Status | What it is |
|---|---|---|
| `draft-1/` | Frozen | **v6, as cut.** The 2:27 trailer, the 9:16 cutdown, the storyboard and animatic, the v6 scripts and prompts, and its keyframes and clips |
| `draft-2/` | **In progress** | **v7.** The 1:55 trailer: `script-v7.md`, `render-plan-v7.md` (the $150 credit plan), its own prompts, keyframes and clips |
| `archive/` | Old | Scripts and prompts v2–v5 |

New work goes in `draft-2/`. Draft 2 reuses about 45 s of draft 1's clips by reading them from `draft-1/out/video/`; it never moves or renames them.

## Watch (draft 1)

- `draft-1/cut/trailer-v6.mp4`: trailer cut, 2:27, 1920×1080, clip audio only (no music yet)
- `draft-1/cut/vertical-v6.mp4`: 9:16 cutdown for vertical and short-form, 1:00
- `draft-1/storyboard/animatic.mp4`: the storyboard as an animatic
- Selected stills and clips: https://stortebeker-storyboard.vercel.app/media/

## Read

| File | What it is |
|---|---|
| `submission-note.md` | The idea, the characters, where it lives, and how it was made with FLUX |
| `plan.md` | Series pitch |
| `guidelines.md` | The competition brief |
| `draft-2/script-v7.md` | Trailer script, draft 2 (current) |
| `draft-2/render-plan-v7.md` | How the $150 of credits is spent on draft 2: phases, takes, schedule |
| `draft-N/prompts.md` | Every FLUX prompt and `flux.py` command for that draft, in order. Edit this file. |
| `draft-N/prompts-expanded.md` | The same with every `{{BLOCK}}` filled in (generated) |
| `draft-1/script-v6.md`, `draft-1/script-v6-as-cut.md` | Draft 1's script, and the trailer as actually cut |

## Files

| Path | Contents |
|---|---|
| `cast/characters/` | Identity and costume sheets, **shared by every draft** (photographic sheets; painted sheets for Klaus and for 1400). New looks are edits of these |
| `cast/plates/` | Location plates, shared |
| `draft-N/out/keyframes/` | That draft's keyframes |
| `draft-N/out/video/NAME.mp4` | That draft's enhanced clips (drafts and draft caches are not committed) |
| `draft-N/cut/` | That draft's edit scripts and cuts |
| `log.jsonl` | Every FLUX request for every draft: prompt, settings, cost, result. Entries before the reorganisation give paths from the old flat `out/` layout |

## Rebuild

```sh
echo 'BFL_API_KEY=...' > .env               # your Black Forest Labs key (never commit it)
python3 build_prompts.py                     # draft-2/prompts.md -> draft-2/prompts-expanded.md
python3 flux.py image K-STEWARD --images cast/characters/K-02.jpg       # stills, by name (draft 2 by default)
python3 flux.py video 2B --mode i2v --aspect 16:9 --duration 6 \
  --keyframes draft-2/out/keyframes/KF-2B.jpg draft-2/out/keyframes/KF-2B-END.jpg
python3 flux.py enhance 2B --cache draft-2/out/video/2B.draft.bin --resolution fhd
python3 flux.py --draft draft-1 ...          # anything from draft 1's prompts
python3 draft-1/cut/assemble.py              # draft 1's trailer
python3 draft-1/cut/vertical.py              # draft 1's 9:16 cutdown
python3 draft-1/storyboard/build.py          # draft 1's storyboard and animatic
```

`flux.py` stops submitting jobs once the spend in `log.jsonl` reaches `BUDGET_USD`.

## What we learned

- **Keeping Klaus painted in video:** a locked-off camera, plus painted start *and* end keyframes. With a start frame only, he drifted toward photographic wherever the model reframed.
- **Moderation:** FLUX refused ("Protected Content") new compositions that put Klaus with a photographic woman whose face is visible, although each passes alone. Building those frames in two steps works: Klaus first, then an edit that adds her. The recipe for each keyframe is in `draft-1/prompts.md`.
- **Coverage keyframes:** build reverse angles and close-ups (4C, 4D, 5C, 8I) as edits of the scene's master keyframe, not fresh from the plate. Composed from the plate alone, the room came out empty or different and the people did not carry over. Likewise, a transition clip should start from a frame of the shot it cuts out of, at the cut point, not from that shot's first keyframe.
- **Reviewing a cut:** `python3 draft-1/cut/transitions.py` writes one image per cut, a frame every 0.5 s and contact sheets to `draft-1/cut/transitions/`. The v7 retake list in `draft-1/prompts.md` came from that review.
- **Cost:** about $0.14 per still with references, $0.02 per text-to-image still, $0.06/s for video drafts, $0.15/s for enhancing to `hd` and $0.24/s for `fhd`.
