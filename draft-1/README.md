# Draft 1: v6, as cut (frozen)

The first complete trailer: 2:27, made from `script-v6.md`. Keep this folder as it is. Draft 2 reuses about 45 s of its clips and reads them from `out/video/` here, so don't move or rename them.

- `cut/trailer-v6.mp4` and `cut/vertical-v6.mp4`: the cuts
- `script-v6.md` and `script-v6-as-cut.md`: the script, and the trailer as actually cut
- `prompts.md`: every prompt and command. Its commands now use `--draft draft-1` and the shared `cast/` paths. Each clip's "v7 retake" note feeds draft 2
- `out/keyframes`, `out/video`: keyframes and enhanced clips. `out/takes` and `out/old` hold drafts that aren't committed
- `storyboard/`: storyboard frames, animatic and site

Run everything from the repository root, for example `python3 draft-1/cut/assemble.py`.
