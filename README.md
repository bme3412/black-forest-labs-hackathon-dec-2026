# Störtebeker & Co.

**The pirate survived his execution. Now he has an all-hands.**

Six centuries after his execution in Hamburg, Klaus Störtebeker turns up at Hansa Global, a shipping conglomerate, as a living oil painting. His coworkers, who are all photographic, carry on as usual. Then Hansa announces record profits and puts eleven people on the layoff list. Offered a generous exit package for himself alone, Klaus sides with his crew.

*An entry for the Black Forest Labs × RTL **TV Series with RTL** track, December 2026.*

[![Klaus, painted in the style of an Old Master, raises his fist in a photographic open-plan office](draft-3/out/scene-1/keyframes/KF-2W.jpg)](https://www.youtube.com/watch?v=40aRvxlrM90)

## All Hands · 5:29

**[Watch the trailer on YouTube](https://www.youtube.com/watch?v=40aRvxlrM90)**

The latest trailer opens on a medieval crew roaring Klaus’s name. A cut to a laptop reveals that Klaus is on a corporate video call. From there, a dispute over executive bonuses and eleven jobs spills out of the office and into the Port of Hamburg.

**[Explore the nine scenes](draft-3/README.md#the-scenes)** · **[Browse selected stills and clips](https://stortebeker-storyboard.vercel.app/media/)** · **[Read the series pitch](plan.md)**

The full cut is a local production output at `draft-3/cut/stitched-1-9.mp4`. The repository tracks scripts, prompts, keyframes, and editing tools. MP4s are kept outside Git.

## Making a painted pirate move

The modern office is photographic. Medieval Hamburg is painted across the frame. Klaus carries his brushstrokes into the office, and when a memory takes over a shot, the paint spreads outward from him. Shared character references carry the same faces across both eras.

- **Stills with FLUX 3.1 Image.** Character sheets and location plates anchor each scene. Close-ups and reverse angles were built as edits of a master keyframe to keep the room and cast consistent.
- **Motion with FLUX 3 Video.** Locked cameras and painted start and end keyframes helped Klaus keep his brushstrokes. With only an opening frame, reframing could make him drift toward photorealism.
- **Sound and edit.** ElevenLabs supplied voices, sound effects, and music. The Python editing scripts assemble the scenes, create the titles, and normalize loudness across the stitched cut.

## Production files

| Start here | What you’ll find |
| --- | --- |
| [All Hands production notes](draft-3/README.md) | Scene scripts, shot lists, cut timings, audio notes, and rebuild steps |
| [FLUX prompts](draft-3/prompts.md) · [Expanded prompts](draft-3/prompts-expanded.md) | Shot-by-shot prompts, render commands, and take notes |
| [Character sheets](cast/characters/) · [Location plates](cast/plates/) | Shared visual references for modern Hamburg and 1400 |
| [Editing tools](draft-3/tools/) · [FLUX generation log](log.jsonl) | Scene assembly and generation records, including settings and costs |
| [Draft 1](draft-1/) · [Draft 2](draft-2/) · [Archive](archive/) | The v6 and v7 production files and earlier development |

To regenerate the expanded prompt file from the repository root:

```sh
python3 build_prompts.py draft-3
```

Rebuilding the full cut requires generated media, including clips reused from drafts 1 and 2. See the [rebuild instructions](draft-3/README.md#rebuild) for the scene-by-scene commands.

