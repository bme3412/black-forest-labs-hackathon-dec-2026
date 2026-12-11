# Draft 3: v8, "All Hands"

The trailer rebuilt scene by scene. All nine scenes are scripted, filmed, voiced and cut. The whole trailer is `cut/stitched-1-9.mp4`, 5:29.

Each script file's heading is numbered one higher than the file (`scene-6.md` is "Scene 7: The Plan"), because v7's scene 1 and 2 became one opening. Shot names follow the headings (7E, 8N, 9P-1, 10Q).

## The scenes

| File | Scene | What happens | Cut | Length |
|---|---|---|---|---|
| `scene-1.md` | The opening, in beats 1a–1f | The legend (the wave, the raid, the crew's roar, "Hear me…"); the roar stops and it was a video call; out of the laptop into the office; the chug; the belch and "…Klaus, you're not on mute."; the title card ALL HANDS | `scene-1.mp4`, `scene-1a.mp4` … `scene-1f.mp4` | 0:47 |
| `scene-2.md` | The interview | SEVEN MONTHS EARLIER. "International maritime M&A and divestitures." The paint spreads into the 1400 raid. "Almost exclusively." Then the card HAMBURG, GERMANY / ALL-HANDS CORPORATE MEETING / HANSA GLOBAL HEADQUARTERS / PRESENT DAY | `scene-2.mp4` | 0:24 |
| `scene-3.md` | The all-hands | Record profits; "rightsize"; "The hold is full. And you are cutting the crew."; "Nobody is being cut…"; the plank line; "I love your passion."; Felix; KLAUS on the index card | `scene-3.mp4` | 0:52 |
| `scene-4.md` | The list | Night. The bonus pool, the eleven salaries, "You are on it." The thought zoom into 1400: "I have never lost a crew." | `scene-4.mp4` | 0:31 |
| `scene-5.md` | The bargain | "A very generous exit package… Just you." He slides the letter back and walks out; the eleven put their boxes down and follow; Voss, on the phone, never turns | `scene-5.mp4` | 0:28 |
| `scene-6.md` | The plan | Outside the tower. "A mutiny?" "No. Mutinies get you hanged." The reminder on Anna's phone. "Friday." The match dissolve to the cog: "We sail." | `scene-6.mp4` | 0:29 |
| `scene-7.md` | The boarding | The card FRIDAY / PORT OF HAMBURG. The cog chases the yacht. "Klaus… how old are you, exactly?" The hooks, the eleven over the rail. Voss: "…They're pirates." "Finally. Something we agree on." "Arrrrrrrr, matey?" "Don't." | `scene-7.mp4` | 0:56 |
| `scene-8.md` | The plank | Voss on the plank between the ships. "Nobody is being cut. You're being invited to explore other opportunities." "Can we take this offline?" "Thank you, Voss. I love your passion." Anna tips the plank; she sips champagne | `scene-8.mp4` | 0:32 |
| `scene-9.md` | The founders | Voss, soaked, on the quay: "Get me the founders." Match cut, phone to phone, to Hinrich, painted, by one candle: "We took care of him in 1401… Last time, we let him walk." He blows the candle out. FIN | `scene-9.mp4` | 0:31 |

## Folders and files

| Folder or file | What it holds |
|---|---|
| `scene-1.md` … `scene-9.md` | The script, one file per scene, each with what changed from v7 and its shot list |
| `prompts.md` | Every FLUX prompt, with its `Run:` line and notes on the takes. Rebuild `prompts-expanded.md` with `python3 build_prompts.py draft-3`. A clip needs its own `### NAME ·` heading to be found |
| `out/scene-N/` | Renders by scene: `keyframes/`, `video/` (every take), `takes/` (rejected stills), `voice/` (ElevenLabs reads), `music/`, `sfx/`, `stems/` and `dub/` (the clips with their voices replaced, from `tools/voice.py`) |
| `out/voice-audition/` | The auditions behind Klaus's voice, and the takes `--pick` chose between |
| `tools/` | See below |
| `cut/` | The output: `scene-1.mp4` … `scene-9.mp4`, the opening's beats `scene-1a.mp4` … `scene-1f.mp4`, and `stitched-1-9.mp4`, the whole trailer. Also left from the work: older `stitched-*` files, keyframe sheets (`scene-7-keyframes.jpg`, `scene-8-keyframes.jpg`), the HAMBURG card mock-ups and two `test-music-*` files; all safe to delete |
| `build/` | Intermediates from the cut scripts. Safe to delete; not in git |

## Tools

| Script | What it does |
|---|---|
| `voice.py` | Gives each speaker one voice in every clip, fitted to the mouth. Klaus is "Ralf Eisend" (ElevenLabs library), one v3 read per scene so his timbre holds (`READS`; `--pick READ` makes four takes and keeps the most consistent). Anna, Voss, Felix and Sabine keep draft 2's voices; the accountant is "Bill". Voss is put through the hall PA in scene 3 only. `tts` reads a line fresh, `tts3` reads it with v3 (acts `[directions]`), `sts` converts FLUX's own delivery |
| `cut_scene1.py` … `cut_scene9.py` | Cut each scene. `cut_scene1.py` also holds the shared helpers: the part builder, the call UI (name pills, microphones, the speaker outline), `brick_card()` and `title_card()` (tall condensed lettering with footage inside the letters, used for ALL HANDS and FIN) |
| `roar.py` | Builds the crew's "STÖRTEBEKER!" chant for the opening, and fetches ElevenLabs sound effects (`fetch()`), which the cut scripts use for room tones, wind and the belch |
| `stitch.py` | Joins the scenes, each normalised to the same loudness: `stitch.py 1 9` |
| `audition.py` | Auditions voices for Klaus |
| `music_test.py` | The 10 Dec music test (the scene 6 theme, an end-title mock-up); not part of the build |

## Titles, cards and music

- **Cards**, all drawn in the edit so the text is exact: ALL HANDS (1f, the raid inside the letters; "Built with Black Forest Labs FLUX models", "December 2026"); SEVEN MONTHS EARLIER (a caption, scene 2); HAMBURG, GERMANY… (end of scene 2, over an aerial view of the city); FRIDAY / PORT OF HAMBURG (start of scene 7, over a view of the port); FIN (end, the cog inside the letters).
- **Music** is only in four places; everything else is dry.

| Where | Track |
|---|---|
| The ALL HANDS card (1f) | "Flash Sale 161 - Phonk Flash Sale Ad", ElevenLabs music library |
| "Friday. We sail." (end of scene 6) | `out/scene-6/music/theme-1.mp3`, generated with ElevenLabs music |
| The chase (scene 7, from the cog's appearance to the first hook) | "Flash Sale 645 - Streetwear Drop", ElevenLabs music library |
| The FIN card | "Flash Sale 376 - Product Reveal", ElevenLabs music library |

## Rebuild

From the repo root:

```
python3 draft-3/tools/voice.py        # only when a line or take changes (--pick READ re-picks a read)
python3 draft-3/tools/roar.py         # the crew's roar, once
python3 draft-3/tools/cut_scene1.py   # -> draft-3/cut/scene-1.mp4 and scene-1a … 1f.mp4
python3 draft-3/tools/cut_scene2.py   # -> draft-3/cut/scene-2.mp4
python3 draft-3/tools/cut_scene3.py   # -> draft-3/cut/scene-3.mp4
python3 draft-3/tools/cut_scene4.py   # -> draft-3/cut/scene-4.mp4
python3 draft-3/tools/cut_scene5.py   # -> draft-3/cut/scene-5.mp4
python3 draft-3/tools/cut_scene6.py   # -> draft-3/cut/scene-6.mp4
python3 draft-3/tools/cut_scene7.py   # -> draft-3/cut/scene-7.mp4
python3 draft-3/tools/cut_scene8.py   # -> draft-3/cut/scene-8.mp4
python3 draft-3/tools/cut_scene9.py   # -> draft-3/cut/scene-9.mp4
python3 draft-3/tools/stitch.py 1 9   # -> draft-3/cut/stitched-1-9.mp4
```

After a stitch, check that the file's length equals the scenes' lengths added together. A card built from a still must be encoded with the same range and shape as the clips around it (see `cut_scene2.py` and `cut_scene7.py`, which encode their picture again at the end): on 10 Dec a mismatched card made the stitch silently drop 48 seconds.

New renders: `python3 flux.py --draft draft-3 --scene scene-N ...` files them under `out/scene-N/`.

Reused clips are read from `draft-1/out/video/` and `draft-2/out/`: the wave and the bow in the opening, the office takes in scenes 1, 4 and 5, and three shots in scene 7 (8B, 8F take 4; 8G was replaced). Draft 3 also borrows draft 2's `cut/dub.py`, `cut/separate.py` and `cut/align.py`.

## Spend

FLUX: $136.38 logged, of a $145 guard (`BUDGET_USD` in `flux.py`; raised from $128 on 10 Dec, ask before raising it again). ElevenLabs voices, sound effects and music are outside that figure.

## Not in the cut

Filmed or built, then dropped; the files are still under `out/`:
- Scene 5's 1400 bargain flashback (draft 1's 6A and 6B).
- Scene 9's first ending: the candlelit room with a laptop and a nine-tile video call of painted founders, "…Gerhard, you're on mute." (KF-10-*, KF-10L, 10H-1, 10H-2, 10G).
- v7's offsite as an infiltration in catering whites, the salon and the invoice ("My gold."): replaced by the boarding and the plank.
- The brick HAMBURG card.
