# Draft 2 render plan (v7): $150 of FLUX credits

This plan covers draft 2 only. Draft 1 (v6) is frozen in `draft-1/`. Prompts go in `draft-2/prompts.md`, and renders land in `draft-2/out/`. The cast and plates are shared from `cast/`.

Balance on 8 Dec: $150.38. The submission deadline is Friday 11 Dec, 23:59 UK time.
Rates from `log.jsonl`: about $0.14 per still with references, $0.06/s per video draft, $0.15/s to enhance to `hd`, $0.24/s to enhance to `fhd`.

## The idea behind the split

At these rates, video length is cheap. Rejected work is what costs money. So the plan:

1. **Fix faces and frames in stills, where a retry costs $0.14, before paying for video.** A keyframe only goes to video after it passes a face check against the ID sheets.
2. **Spend on drafts, not on enhancing.** A draft costs a quarter as much as an `fhd` enhance, so make many takes of the shots that depend on a performance and enhance only the takes the edit keeps.
3. **Cut the trailer from drafts first.** Enhance only after the draft cut is locked.

## Budget

| Phase | $ | What it buys | `BUDGET_USD` guard after it |
|---|---|---|---|
| A. Risk tests | 8 | One or two drafts of each risky shot before building anything around it: 8F (the wake turns to paint and the cog surfaces), 2C (the coffee chug), 8C (the touchscreen helm), 1C→2A (the matched close-up into the call tile) | 73 |
| B. New looks | 5 | Costume and location edits of the existing sheets (list below) | 78 |
| C. Keyframes | 17 | About 50 start and end keyframes, about 1.7 tries each, plus the two-step moderation workaround | 95 |
| D. Drafts | 45 | About 147 s of new clips, with takes by tier (below) | 140 |
| E. Enhance | 40 | The kept takes only: `fhd` for faces and dialogue, `hd` for the fast cuts in Scene 8 | 180 |
| F. Reserve | 35 | Released only after the draft cut has been reviewed with `draft-1/cut/transitions.py` (copied into `draft-2/cut/` for the new cut): fixes and extra takes of the jokes that fall flat | 214 |

Raise `BUDGET_USD` in `flux.py` one phase at a time, so that an overspend in one phase stops the work instead of eating the next phase's budget. Stop at 214, not 215.4, because the logged costs can trail what is actually billed.

## Keeping the characters you already have

- **The cast pack is frozen.** Klaus is `K-02` (painted). Everyone else uses `A-ID`, `V-ID`, `S-ID`, `F-2026`, `E-2026` and the `*-1400` sheets. No identity is ever regenerated from text.
- **New looks are edits of those sheets,** with "same face, hair and build as image 1; change only the clothes":
  - `K-STEWARD`: K-02 with a steward's jacket over his coat. `K-HEADSET`: K-02 with a headset.
  - `V-QZIP`: V-2026 in a quarter-zip.
  - `E-CATER`: E-2026, the eleven in catering whites. The IT administrator must be identifiable within the group.
- **The face sheet always goes first in `--images`,** then the plate, then any props.
- **Each scene gets one master keyframe.** Every reverse angle and close-up is an edit of that master, never composed fresh from the plate. This was the cause of the empty rooms in v6's 4C, 4D and 8I.
- **Klaus with a woman whose face is visible is built in two steps:** Klaus first, then an edit that adds her.
- **Video uses a start keyframe and an end keyframe,** with a locked-off camera and clips of 5–6 s. Each clip carries one line of dialogue. (A 10 s clip cut itself up internally in v6's 5A.)
- **A transition clip starts from a frame grabbed at the cut point** of the shot before it (`ffmpeg -ss`), not from that shot's first keyframe.
- **Text is added in the edit, not by the model:** the slides, the list, the plaque, the invoice number and the call UI. Generate blank screens and blank paper. v6's mug text came out garbled.
- **Face check:** before each video job, put the keyframe next to its ID sheets on a contact sheet. If the face is off, reroll the still, never the video.

## Shots: what to reuse and what to make

Already enhanced and kept as they are: **1A, 3A, 3B (Felix is already behind the barrel), 4A, 5A, 5B, T2, 6A, 6B, 6C.** That is about 45 s of the 115 s.

Takes per draft by tier. **T1 is 5 takes:** shots that depend on a performance or a punchline. **T2 is 4 takes:** transitions and effects shots. **T3 is 1–2 takes:** establishing shots and inserts.

| Shot | s | Tier | What it is | Keyframes |
|---|---|---|---|---|
| 1C | 4 | T2 | Push in to the close-up for "Hear me…". Its last frame is the match point | KF-1C-END, built from KF-1B-END |
| 2A | 5 | T2 | Klaus's call tile: same close-up, headset, mouth moving, no sound | Edit of KF-1C-END with K-HEADSET. The call UI is added in the edit |
| 2B | 6 | T1 | Wide office shot. Anna, at the adjoining desk and within reach, presses his mute key: "—AND TAKE WHAT IS OURS!" | KF-2B rebuilt in two steps |
| 2C | 6 | T1 | The litre of coffee drained in one pull, Sabine droning on | Edit of KF-2B, medium shot |
| 2D | 5 | T1 | Anna looks up: "Did you seriously…" "Yes." Klaus holds still for the belch, which is added in the edit | Edit of KF-2B |
| 2E | 4 | T3 | Sabine's tile: "…you're not on mute." | S-ID plus a home-office still |
| T1 | 5 | T2 | Retake from the v6 list | KF-T1-START grabbed from 3A at 6.5 s |
| 4B | 5 | T3 | Voss pats the glass case with the chest and plaque. The plaque text is added in the edit | Master: an edit of P-BOARD with the case |
| 4C | 5 | T1 | Voss: "…explore other opportunities" | Edit of the 4B master |
| 4D | 5 | T1 | Klaus: "…standing on a plank." | Edit of the 4B master |
| 4E | 5 | T1 | Felix stands: "Super excited to disrupt the ocean." | Edit of the master with F-2026 |
| 4F | 6 | T1 | Klaus and Anna at the far end: "His father's on the board." "Ah. A monarchy." | Two steps |
| 5D | 6 | T1 | Night, lantern. "You are on it." "I formatted it." | Edit of KF-5A |
| 5C | 6 | T2 | Retake: the quarters, with the founding chest. Use K-02's hands | Edit of KF-T2-END |
| 6D | 8 | T2 | Retake from the v6 list: the room must be photographic | Rebuild KF-6D-1-BASE |
| 7A | 8 | T1 | New lines: "No. Mutinies get you hanged." / the offsite line | Reuse KF-7A |
| 8A | 6 | T3 | The yacht SYNERGY. The eleven in whites go up the gangway, Klaus last | New plate P-YACHT, E-CATER, K-STEWARD |
| 8B | 5 | T3 | The yacht clears the harbour mouth. Voss on the sun deck raises a glass | P-SUNDECK, V-QZIP |
| 8C | 6 | T1 | The touchscreen helm: wipers come on, the IT administrator taps Autopilot | P-BRIDGE |
| 8D | 6 | T2 | The flag comes down and the black flag goes up. Voss: "Love the new branding." | P-SUNDECK |
| 8E | 4 | T1 | Felix: "Is this the team-building?" | Edit of the 8B master |
| 8F | 6 | T2 | The wake turns to paint and the cog rises alongside. **The hero shot: test in phase A** | Start photographic, end painted |
| 8G | 4 | T1 | Voss lowers his glass: "Wait. This is piracy." | Edit of the 8B master |
| 8H | 4 | T1 | Klaus: "Finally. Something we agree on." | Edit of the 8C master |
| 9A | 5 | T3 | The board in a row on the white sofa | P-SALON |
| 9B | 5 | T1 | He slaps down the tally sheet; Anna slides the spreadsheet over it | Edit of 9A |
| 9C | 4 | T1 | Voss reads the number. His mouth opens | Edit of 9A |
| 9D | 3 | T1 | Felix: "Is that a lot?" | Edit of 9A |
| inserts | — | still | The list, the invoice and the plaque as FLUX stills, with a move and the text added in the edit | about $0.14 each |

New video comes to about 147 s requested, for about 70 s on screen.

## Findings from phase A

The results are in `prompts.md` under "Phase A results". 8F, 2C and 2A pass. 8C needs splitting into two shots. 1C's push-in fails, so it becomes a clip of the close-up only. The API's minimum clip length is **5 s**, so every 3–4 s shot in the table above is requested at 5 s and trimmed in the edit. That adds about 12 s of drafts, roughly $1.

## Schedule

- **Tue 8 Dec:** phase A tests. Run the 8F test first, because if it fails, Scene 8's climax needs a different idea. Then phase B.
- **Wed 9 Dec:** phase C keyframes, with the face check. Phase D drafts. A rough cut from the drafts in the evening, and the transition review.
- **Thu 10 Dec:** decide on the reserve. Retakes. Phase E enhance.
- **Fri 11 Dec:** voices, music and the burp. Final assembly, the vertical cut, and updates to the note and README. Leave a buffer: no new renders after midday.

## Phase D plan (9 Dec)

Phase C finished at $82.23 logged, after the audit and rerolls (results in `prompts.md`). Phase D drafts every new clip in Part 2 of `prompts.md`: 34 clips and 189 s requested. Not included: the INS-9 still, the phase A tests, and the ten draft-1 clips kept as they are. Scene 4's names follow `prompts.md`, not the shot table above: 4B is the pat on the case, 4C "rightsize", 4D "overboard", 4G "other opportunities", 4H "the plank".

**Takes are earned, not fixed.** The table above gives T1 five takes. Applied to all 34 clips, that comes to about $50, over the $45 budget, and most of it would go on takes of clips that were already fine. So takes are added in passes:

| Pass | What | Seconds | Cost |
|---|---|---|---|
| 1 | Two takes of every T1 and T2 clip, one of every T3 | 352 | $21.12 |
| 2 | Up to three more takes of each T1 clip with no keeper, two more of each such T2 clip, one more of each such T3 clip (estimate: half the clips) | about 240 | about $14.40 |
| Spare | Moderation refusals, prompt fixes, takes of clips still failing after pass 2 | | about $9.50 |
| | | | **$45** |

**Tiers.** T1 (23 clips, 129 s): 2B, 2C, 2D, 4C, 4D, 4E, 4F, 4G, 4H, 5A-1, 5A-2, 5D, 7A, 7B, 8C-1, 8D, 8E, 8G, 8H, 9A, 9B, 9C, 9D. T2 (6 clips, 34 s): 1C, 2A, T1, 5C, 6D, 8F. T3 (5 clips, 26 s): 2E, 4B, 8A, 8B, 8C-2. 9A moves up from T3 because it now carries two lines ("What do you want?" / "My gold.") and the slap.

No clip goes past five takes for T1, four for T2 or two for T3. Past that, the fix is a new keyframe or a cheat in the edit, not more takes.

**Pass 1 order, riskiest first.** Up to 8 clips at a time (the API limit), never two takes of the same clip at once (`flux.py` numbers files when it saves them, so parallel takes of one clip could collide). Each batch runs once for take 1, then again for take 2.

| Batch | Clips | Why first |
|---|---|---|
| 1 | 2B, 2C, 2D, 4F, 5A-2, 6D, 8C-1, 9B | New mechanics or long dialogue: the mute-key reach, the chug, the silent belch beat, three lines in 7 s, 8 s in one take, the wipers, the paper slide |
| 2 | 4C, 4D, 4E, 4G, 4H, 5A-1, 5D, 7A | Dialogue close-ups |
| 3 | 7B, 8D, 8E, 8G, 8H, 9A, 9C, 9D | Scene 8 and 9 dialogue |
| 4 | 1C, 2A, T1, 5C, 8F, then 2E, 4B, 8A, 8B, 8C-2 | Transitions and effects, then the T3 shots (one take each) |

Batch 1's first take also measures how long a video job takes, which sets the timetable for the rest.

**Reviewing a take.** Each take gets a frame sheet (0, 25, 50, 75 and 100 %, with the start and end keyframes beside it) and a transcript from `whisper`. I check:

- Faces match the ID sheets and the keyframes. Klaus is painted and everyone else is photographic, with no paint leaking.
- Nobody is added, duplicated or lost; the count matches the keyframes.
- Physics: hands, contact, things held, nobody passing through furniture.
- The camera stays locked and the clip doesn't cut itself up.
- The line is spoken word for word, by the right character. No burned-in subtitles, no music. 2D's beat 3 has no sound from Klaus.
- There's enough usable footage at the cut point.

Each take is graded Keep, Maybe or Fail, with a one-line reason, in a "Phase D results" table in `prompts.md`. Lip sync, delivery and comic timing need ears, so Brendan judges the Keep and Maybe takes of the T1 clips from a local review page (`draft-2/review/index.html`, not published) that sets each clip's takes side by side with the notes.

**Pass 2 rules.** A clip gets more takes only if it has no Keep. If a failure comes from the prompt (the wrong speaker, an extra line, music), fix the prompt before the next take and note the change.

**Known risks and fallbacks.**

- 2B: neither keyframe shows Anna reaching for the key, so the video has to invent it. Fallback: cut on the shout and lose the key press.
- 2D: beat 3 must stay silent for the burp. If every take makes a sound, cut before beat 3 and hold a still for the burp.
- 6D: at 8 s it's the longest clip, and a 10 s clip cut itself up in v6. Fallback: split it at the look over his shoulder into two 5 s clips (two new keyframes, $0.28).
- 8D: Voss's glass has to leave his hand believably, now that 8D-END has no glass.
- 9A: the board must stay at five. 9C and 9D mirror the seating (accepted).
- Moderation: clips with Klaus and Anna's face (2B, 2D, 4F, 5A-1, 5A-2, 5D, 7A, 7B, 9A, 9B) may be refused, and a refused image was still charged. If a clip is refused twice, drop the `{{ANNA_2026}}` description from its prompt and let the keyframe carry her.

**Files.** Drafts land in `draft-2/out/video/` as `NAME.draft.mp4`, `NAME.draft.2.mp4` and so on, each with a `.bin` of the same number. The `.bin` is what phase E enhances, so every one stays until phase E is done; `log.jsonl` records which `.bin` belongs to which take. Failed takes stay where they are until the rough cut is locked, because a Fail can still give a usable second.

**Budget guard.** Raise `BUDGET_USD` to **128** ($82.23 + $45, rounded up), not 140. Phase C's $8.56 saving then stays in reserve for phase F instead of being absorbed into phase D.

**Timetable.** Wed afternoon: pass 1. Wed evening: review, Brendan's listening pass, pass 2, and a rough cut from the keepers with `transitions.py` copied into `draft-2/cut/`. Thu morning: the transition review and the reserve decision, as scheduled.

**Decided (9 Dec):** guard at 128, takes in passes, and Brendan judges performance on the Keep and Maybe takes of the T1 clips.

## Decisions

1. **Dialogue (changed 9 Dec):** the video model got most lines wrong, so every on-camera line is now dubbed with ElevenLabs voices by `draft-2/cut/dub.py`, placed where each take's generated speech sat. The clip keeps its ambience between lines. Takes are judged on picture and mouth timing, not on the words. **Revised (9 Dec, evening):** FLUX's own audio is now the default, and a line is dubbed only when Brendan ticks it on the review page (`dub.py serve`). A dubbed line goes over the clip's background stem from Demucs (`separate.py`), so only FLUX's voice is removed and the room and effects stay. Originally: on-camera lines are generated in the clip, with ambience and effects. Voice-over (Scene 1, Scene 5), the burp and music are added in the edit. Write each clip's line into its prompt verbatim, and judge takes on lip sync and delivery as well as faces.
2. **The frame widens** on Klaus's line "We crash the executive offsite meeting" in 7A. The Rules in `script-v7.md` now say so.
