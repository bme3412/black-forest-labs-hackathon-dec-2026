# STÖRTEBEKER & CO. — FLUX PROMPTS (draft 2 · v7)

Source file for `draft-2/script-v7.md`. The render plan and budget are in `draft-2/render-plan-v7.md`.

This is **draft 2**. Draft 1 (v6, as cut) is frozen in `draft-1/`. The settings and blocks below are carried over from `draft-1/prompts.md`. Tokens like `{{KLAUS}}` are filled in by `python3 build_prompts.py` (draft-2 is the default), which writes `draft-2/prompts-expanded.md`.

Paths: identity sheets and plates are shared in `cast/`. Draft 2's keyframes and clips are saved in `draft-2/out/`. Clips reused from draft 1 are read from `draft-1/out/video/`. Shot names such as 2A or 8A mean different shots in each draft, which is why each draft has its own `out/`.

## Settings

| Job | Endpoint | Settings |
|---|---|---|
| Stills | `flux-3.1-image` | `mode: quality`, `resolution: fhd`, aspect ratio as stated |
| Still edits | `flux-3.1-image` | Base image first, `aspect_ratio: match_first_image` unless stated |
| Video drafts | `flux-3-video` | `draft: true` (always renders at `hd`) |
| Video finals | `flux-3-video` | `mode: draft_enhance` with the kept draft's cache, `resolution: fhd` |

Every entry has a `Run:` line with the exact `flux.py` command. `flux.py` files results by type: `cast/characters/`, `cast/plates/` (P-), `draft-1/out/keyframes/` (KF-) and `draft-1/out/video/`. A second take is saved as `NAME.2.jpg`; rename the take you keep to `NAME.jpg` and move the other to `draft-1/out/takes/`.

## How these prompts follow BFL's guidance

- **Video structure.** BFL's multi-shot schema: core summary, scene, subjects, timed beats, audio per beat, style. `Beat` marks moments inside one continuous take; `Shot` plus `HARD CUT` marks a cut inside a clip.
- **Same words every time.** Each character's description is a block pasted word for word into every prompt, so the model sees an identical subject each time.
- **Speech.** Every spoken line is quoted and given to a named, visible speaker ("Klaus says, …"). Off-screen lines use the cue BFL recommends ("an off-screen … says exactly once, …"), so they are not rendered as on-screen text.
- **Voices.** Each voice is described with a concrete anchor (a person, a delivery, how close the microphone is), not a stack of adjectives.
- **Audio.** Ambience and effects name real sources. Music is excluded in every clip and added in the edit.
- **No subtitles.** Every video prompt ends by excluding subtitles and captions. Text that should appear in the world (slides, the list, the mug) is quoted with its placement.
- **Camera.** One framing term, one movement and one action per beat.
- **Edits.** Image edits name the base image, say exactly what changes, and list what stays.
- **Keyframes.** Every face that speaks is in the clip's keyframe. Start and end keyframes are always edits of each other, so the model only fills a small gap.
- **Short turns.** No clip has more than three spoken lines or two speakers.
- **Two renderings in one frame.** Whenever Klaus is in the office, the prompt says so twice: the `KLAUS` block describes him as a painting, and `PAINT_IN_OFFICE` says that everything else is photographic. His keyframes reference the painted sheet `K-02`, so the video starts from a painted Klaus. In the first 2B draft, Klaus stayed painted while the camera held, and lost the paint each time the model cut to a new angle. So Klaus's office clips ask for a single locked-off shot, and any new angle is a separate clip with its own painted keyframe. If a video draft still drifts him toward photoreal, see "If the paint drifts" at the end.

## Blocks

<!-- BLOCKS -->
KLAUS: Klaus, a tall broad-shouldered man in his mid-forties with a weather-beaten face, dark-blond hair tied back, a short thick beard streaked with grey and a scar through his left eyebrow, wearing a long oxblood wool coat over a leather jerkin, a wide belt and salt-stained boots. Klaus is a living Old Master oil painting: thick visible brushstrokes, warm amber varnish, fine craquelure and Rembrandt chiaroscuro on his face, lit by his own candle-warm light wherever he stands.
VOSS_2026: Voss, a lean man in his late fifties with silver hair swept back, pale eyes and a thin smile, wearing a navy suit and rimless glasses.
VOSS_1400: Voss, a lean man in his late fifties with silver hair swept back, pale eyes and a thin smile, wearing a dark green fur-trimmed merchant's robe and a heavy gold chain.
SABINE_2026: Sabine, a woman in her early forties with a neat blonde bob and a fixed warm smile, wearing a pastel pink blazer and a company lanyard.
SABINE_1400: Sabine, a woman in her early forties with a fixed warm smile, blonde hair tucked under a white linen coif, wearing a grey council robe.
ANNA_2026: Anna, a woman in her mid-thirties with a round freckled face, a wide slightly crooked nose, heavy dark eyebrows, a small gap between her front teeth, dark curly hair tied up and tired intelligent eyes, wearing a mustard cardigan with reading glasses pushed up on her head.
ANNA_1400: Anna, a woman in her mid-thirties with a round freckled face, a wide slightly crooked nose, heavy dark eyebrows, a small gap between her front teeth, dark curly hair under a headscarf and tired intelligent eyes, wearing a leather vest over a linen shirt.
FELIX_2026: Felix, a man of twenty-six with slick dark hair and a very pleased grin, wearing a slim grey suit and white sneakers.
FELIX_1400: Felix, a man of twenty-six with slick dark hair and a very pleased grin, wearing a purple velvet doublet and a floppy black velvet hat with a long white feather, two sizes too big.
ELEVEN_2026: eleven tired office workers in plain business-casual clothes and company lanyards, men and women of different ages, Anna among them.
ELEVEN_1400: eleven weathered sailors in worn linen shirts, leather vests and wool hoods, men and women of different ages, Anna among them.
V_KLAUS: Klaus's voice: a low, gravelly baritone with a faint North German accent, recorded close to the microphone. He speaks slowly and flatly, like a sea captain stating facts, and only raises his voice where the prompt says he shouts.
V_VOSS: Voss's voice: a soft, smooth tenor, like a chairman reading prepared remarks at a press conference. Quiet, pleasant, never raised.
V_SABINE: Sabine's voice: bright and friendly with a sing-song lift at the end of each line, like a hotel receptionist welcoming a guest.
V_ANNA: Anna's voice: a quiet, dry alto, flat and tired, like an accountant at the end of a double shift.
V_FELIX: Felix's voice: fast, loud and bright, like a young founder pitching on stage.
V_INT: The interviewer is a calm woman standing behind the camera. She is never seen, and her voice sounds slightly further from the microphone than Klaus's.
LOOK_1400: A moving Old Master oil painting brought to life at epic scale: Flemish and Dutch chiaroscuro, thick visible brushstrokes, warm amber varnish and fine craquelure, deep North Sea greys and blues lit by candle, fire and storm light, sweeping camera movement. Grounded Hanseatic detail of the year 1400: single-mast cogs with one square sail, wool hoods and cloaks, timber and rope.
LOOK_OFFICE: Photorealistic handheld documentary footage, like a real workplace mockumentary. A lived-in Hamburg office: cluttered desks, coffee cups, sticky notes, tangled cables, real faces with natural skin texture, neutral fluorescent light mixed with grey northern daylight, and through the windows the cranes of Hamburg harbour and red-brick warehouses. Slightly awkward framing.
LOOK_EPIC: A photorealistic modern office shot like an epic: anamorphic widescreen, low amber sunlight through glass, long shadows, sweeping camera movement, fine film grain, the same grandeur as a sea battle.
PAINT_IN_OFFICE: Klaus is the only painted thing in the frame, and he stays an oil painting in every single frame of the shot: his face, hands and coat always show thick brushstrokes and amber varnish, never photographic skin. Everything and everyone else is fully photorealistic, like a real photograph, and nobody reacts to him. He casts a real shadow on the real floor.
PAINT_BLEED: Klaus's oil paint is leaking into the real world: brushstroke texture and warm varnish spread from him onto the people closest behind him, as if they are joining his painting, while the room, everyone further away and every executive stay fully photorealistic.
PAINT_SPREAD: The oil paint spreads outward from Klaus like wet paint soaking through canvas, turning the photographic room into a painting stroke by stroke, from the centre of the frame to the edges, until the whole frame is painted.
IT_ADMIN: the IT administrator, a tall man in his thirties with long hair and a black hoodie, one of the eleven.
NO_MUSIC: Music: none. No score and no background music.
NO_SUBS: No subtitles, no captions, and no on-screen text other than what is described above.
<!-- END BLOCKS -->

---

# Phase A — Risk tests

Phase A's headings carry an `-A` suffix (2C-A, 1C-A, 2A-A, KF-2A-A, KF-2C-A). The scene sections below hold the current prompts under the real names, and phase A's files are kept in `draft-2/out/takes/` as `.r1`.

From `render-plan-v7.md`, phase A (about $8, guard 73). One or two drafts of each risky shot before anything else is built around it. Review each with a frame grab every 0.5 s. If a test passes, its keyframes and take become the real shot.

### 8F-TEST · A1 · image-to-video · 21:9 · 6 s · the wake turns to paint and the cog rises

The climax of Scene 8. It tests whether FLUX can turn a photographic sea into paint partway through a single shot, and bring the painted cog up out of it. It doesn't use the real yacht plate yet (P-YACHT comes in phase B).

**KF-8F-TEST · 21:9 · text to image**

`Run: python3 flux.py image KF-8F-TEST --aspect 21:9`

```
A high aerial drone shot looking down and back along a sleek white corporate motor yacht speeding across the grey-green North Sea off the mouth of Hamburg harbour on a bright overcast day. A long, wide, white foaming wake fans out behind the yacht across the whole lower half of the frame. Distant harbour cranes on the horizon. Real photograph, anamorphic widescreen, fine film grain, no text, no people visible.
```

**KF-8F-TEST-END · edit of KF-8F-TEST**

`Run: python3 flux.py image KF-8F-TEST-END --images draft-2/out/keyframes/KF-8F-TEST.jpg`

```
Image 1 is the aerial yacht shot. Change two things. First, the wake and the sea behind the yacht have become a moving Old Master oil painting: thick visible brushstrokes, warm amber varnish and deep painted greys and blues spreading outward from the wake, while the yacht itself and the sea ahead of it stay a real photograph. Second, in the painted water beside the wake, a single-masted medieval cog with one square sail sails alongside the yacht, painted in the same Old Master style. Keep the camera angle, the yacht, its position and the horizon exactly as in image 1.
```

`Run: python3 flux.py video 8F-TEST --mode i2v --aspect 21:9 --duration 6 --keyframes draft-2/out/keyframes/KF-8F-TEST.jpg draft-2/out/keyframes/KF-8F-TEST-END.jpg`

```
Core summary: A modern yacht speeds out to sea, and its wake turns into a living oil painting from which a medieval ship rises to sail alongside it.
Scene: The North Sea off Hamburg harbour, overcast day. One continuous aerial shot, no cuts; the drone keeps pace with the yacht.
Beat 1 [0.0s-2.0s]: High aerial tracking shot. The white yacht speeds forward, its photographic wake fanning out behind it.
Beat 2 [2.0s-4.0s]: The wake turns into oil paint, stroke by stroke, spreading outward from the yacht's stern across the sea behind it, like wet paint soaking through canvas.
Beat 3 [4.0s-6.0s]: Out of the painted water, a painted medieval cog with one square sail rises and surges forward until it sails alongside the yacht.
Audio:
Beat 1: a powerful engine, hull slapping waves, wind.
Beat 2: the wind deepens; the hiss of foam slows and softens.
Beat 3: water pouring off timber, canvas snapping taut, creaking rope.
{{NO_MUSIC}}
Style: Real aerial footage for the yacht and the sea ahead of it; {{LOOK_1400}} for everything the paint touches.
{{NO_SUBS}}
```

### 2C-A · A2 · image-to-video · 16:9 · 6 s · the coffee chug

It tests a performance: one unbroken pull from a litre tankard, with his throat working, while Klaus stays painted in a photographic office. There's no woman in the frame, so it avoids the moderation problem. If the take passes, it is the real 2C.

**KF-2C-A · 16:9 · image 1 = K-02, image 2 = P-OFFICE-DAY**

`Run: python3 flux.py image KF-2C --aspect 16:9 --images cast/characters/K-02.jpg cast/plates/P-OFFICE-DAY.jpg`

```
Image 1 is Klaus. Image 2 is the office. A locked-off medium shot of Klaus from image 1 sitting at the nearest desk in the office of image 2, facing the camera across his monitor, wearing a black office headset over his ears. In his right hand, resting on the desk, is a large pewter tankard full to the brim with black coffee. The brass ship's lantern glows beside his keyboard; the sword leans on the filing cabinet behind him. Klaus stays an Old Master oil painting exactly as in image 1, with thick brushstrokes, amber varnish and craquelure on his face, hands and coat. {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
```

**KF-2C-A-END · edit of KF-2C-A**

`Run: python3 flux.py image KF-2C-END --images draft-2/out/keyframes/KF-2C.jpg`

```
Image 1 is the office shot. Change only the painted man: he has set the pewter tankard down on the desk, upside down and empty, and sits upright with his mouth closed, utterly calm, looking straight ahead. A drop of coffee on his beard. Keep his painted rendering, the headset, the office, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py video 2C --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-2C.jpg draft-2/out/keyframes/KF-2C-END.jpg`

```
Core summary: A pirate who is a living oil painting sits on a video call in a real office and drains a litre tankard of coffee in one long unbroken pull.
Scene: An open-plan corporate office in daytime. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset.
Beat 1 [0.0s-1.0s]: Klaus lifts the heavy pewter tankard to his mouth.
Beat 2 [1.0s-5.0s]: He tips his head back and drinks in one long unbroken pull, his throat working with each gulp, the tankard rising higher and higher, never pausing for breath.
Beat 3 [5.0s-6.0s]: He sets the empty tankard down upside down on the desk and sits perfectly still, mouth closed.
Audio:
Beat 1: pewter scraping on the desk.
Beat 2: steady loud gulping. From his headset, faintly, a cheerful woman's voice keeps talking: "…so if we can just align on the key deliverables going forward…"
Beat 3: the tankard thuds on the desk.
Ambience: fluorescent hum, distant keyboards.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 8C-TEST · A3 · image-to-video · 21:9 · 6 s · the touchscreen helm

It tests a gag with a device: a painted hand on a real touchscreen, the wipers responding, and a second person's hand coming in to tap. This test uses the bridge plate, which will be kept for the real shot. Klaus wears his plain coat here; the steward jacket comes in phase B.

**P-BRIDGE · 21:9 · text to image**

`Run: python3 flux.py image P-BRIDGE --aspect 21:9`

```
The bridge of a sleek modern luxury motor yacht in daylight. There is no ship's wheel: the helm is a single large glossy touchscreen console showing a navigation chart, set into white leather and carbon fibre, with a captain's chair before it. A wide raked windscreen with two windscreen wipers at rest looks out over the white foredeck onto the grey North Sea and the cranes of Hamburg harbour falling behind. No people. Real photograph, anamorphic widescreen, no readable text, no logos.
```

**KF-8C-TEST · 21:9 · image 1 = K-02, image 2 = P-BRIDGE**

`Run: python3 flux.py image KF-8C-TEST --aspect 21:9 --images cast/characters/K-02.jpg cast/plates/P-BRIDGE.jpg`

```
Image 1 is Klaus. Image 2 is the yacht's bridge. A locked-off medium-wide shot from the side of the bridge in image 2: Klaus from image 1 stands at the touchscreen helm, frowning down at it, his right index finger raised above the screen. Beside him at the edge of the frame stands {{IT_ADMIN}} The windscreen and its wipers are clearly visible behind them. Klaus stays an Old Master oil painting exactly as in image 1, with thick brushstrokes, amber varnish and craquelure on his face, hands and coat; everything and everyone else is a real photograph. Anamorphic widescreen, real daylight.
```

`Run: python3 flux.py video 8C-TEST --mode i2v --aspect 21:9 --duration 6 --keyframes draft-2/out/keyframes/KF-8C-TEST.jpg`

```
Core summary: A pirate who is a living oil painting tries to steer a modern yacht by jabbing its touchscreen and turns on the windscreen wipers instead; a young IT administrator quietly taps the right button.
Scene: The bridge of a modern luxury yacht at sea, daylight. One single unbroken shot from a fixed camera: no cuts, the framing never changes.
Subjects: {{KLAUS}} Beside him: {{IT_ADMIN}}
Beat 1 [0.0s-2.0s]: Klaus jabs the touchscreen hard with one finger, like pressing a stubborn latch.
Beat 2 [2.0s-4.0s]: Outside on the windscreen, both wipers swing back and forth across the dry glass. Klaus stares at them, offended.
Beat 3 [4.0s-6.0s]: Without a word, the IT administrator leans in and taps the screen once. The wipers stop. Klaus nods as if he meant that.
Audio:
Beat 1: a hard tap on glass, a cheerful electronic chime.
Beat 2: wipers squeaking on dry glass.
Beat 3: one soft tap, a second chime; the engine note rises smoothly.
Ambience: a deep engine hum, wind over the deck.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 1C-A · A4 · image-to-video · 21:9 · 5 s · the matched close-up, part 1

The API's minimum clip length is 5 s. Take 1 was rendered with a prompt timed for 4 s.

It tests the opening cut: 1400's close-up and the call tile must hold the same face at the same size. 1C pushes in from KF-1B-END. 2A is the same framing with the storm swapped for a webcam view of the office and a headset added. The call window itself is added in the edit.

**KF-1C-END · edit of KF-1B-END · 21:9**

`Run: python3 flux.py image KF-1C-END --images draft-1/out/keyframes/KF-1B-END.jpg`

```
Image 1 is the bow painting. Reframe it as a tight close-up on the shouting man's face, centred, his eyes and open mouth filling the middle of the frame, the raised sword now out of frame above, rain on his face, the storm dark and soft behind him. Keep his face, beard, scar, expression and the Old Master oil-painting rendering exactly as in image 1.
```

`Run: python3 flux.py video 1C --mode i2v --aspect 21:9 --duration 5 --keyframes draft-1/out/keyframes/KF-1B-END.jpg draft-2/out/keyframes/KF-1C-END.jpg`

```
Core summary: A painted pirate captain shouts to his crew in a storm as the camera pushes in to a tight close-up of his face.
Scene: The bow of a medieval cog at night in a storm, 1400. One continuous take, no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-5.0s]: Steady push-in from the medium shot to a tight close-up of Klaus's face as he shouts, sword raised above him.
Audio:
Beat 1: Klaus shouts at full voice, "Hear me, all of you! Today, we—"
Ambience: storm wind, rain on timber, waves slamming the hull.
{{V_KLAUS}}
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 2A-A · A4 · image-to-video · 16:9 · 5 s · the matched close-up, part 2: the call tile

**KF-2A-A · edit of KF-1C-END · 16:9**

Take 1 came out framed by a monitor bezel, and Klaus lost his paint. Take 2 adds the paint lines and "no bezel" to the prompt.

`Run: python3 flux.py image KF-2A --aspect 16:9 --images draft-2/out/keyframes/KF-1C-END.jpg`

```
Image 1 is the painted close-up. Keep the man's face exactly the same size, in the same position, with the same open-mouthed shouting expression. He stays an Old Master oil painting exactly as in image 1: thick visible brushstrokes, amber varnish, craquelure and Rembrandt chiaroscuro on his face, beard and coat, never photographic skin. The image fills the whole frame edge to edge: no monitor, no screen bezel, no border. Change three things: he now wears a black office headset with a small microphone boom by his mouth; the rain is gone from his face; and the storm behind him is replaced by a real, photographic, slightly blurred office wall with a whiteboard, seen through a laptop webcam with slight wide-angle distortion and flat fluorescent light. He stays the only painted thing in the frame.
```

`Run: python3 flux.py video 2A --mode i2v --aspect 16:9 --duration 5 --keyframes draft-2/out/keyframes/KF-2A.jpg`

```
Core summary: Seen through a laptop webcam, a pirate who is a living oil painting keeps shouting a rousing speech, with total conviction, into a muted video call.
Scene: A webcam view of a man in an office, head and shoulders. Locked-off webcam, one continuous take, no cuts.
Subjects: {{KLAUS}} He wears a black office headset.
Beat 1 [0.0s-5.0s]: Klaus keeps shouting into the webcam with total conviction, fist rising into frame once, eyes blazing. His mouth moves constantly, but we hear nothing from him.
Audio:
Beat 1: no voice at all. Only a faint fluorescent hum and the soft hiss of a laptop microphone.
{{NO_MUSIC}}
Style: Photorealistic webcam footage of a real office; flat fluorescent light, slight wide-angle distortion. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Phase A results (8 Dec)

Spent $2.71 of the $8 budget for phase A: 9 stills (1 reroll) and 5 drafts of 5–6 s. Each draft was reviewed on a contact sheet at 2 frames per second.

| Test | Verdict | What happened | Change for the real shot |
|---|---|---|---|
| 8F-TEST, wake to paint | **Pass** | The paint spreads out from the wake at about 1–2 s, and the cog appears beside the yacht at about 3 s and holds | The paint reads as a brown tint, like draft 1's 8F. Say the sea keeps its greys and blues and gains brushstrokes and varnish. Build from P-YACHT, so the yacht is heading out of the harbour, not into it |
| 2C, the coffee chug | **Pass, with notes** | A full tip-back pull, and Klaus stays painted. A stray hand-to-head at about 4.5 s, and he sets the tankard down upright | Frame it tighter (a medium close-up) so his throat reads. Add "his free hand stays on the desk". Take 2 |
| 8C-TEST, touchscreen helm | **Weak** | The wipers barely move, the jab is soft, the IT administrator taps at about 4.5 s, and the shot is too wide for the gag | Split it: 8C-1 is a closer shot from behind Klaus, with the screen and the windscreen both large, the jab and the wipers going full speed. 8C-2 is the IT administrator's hand tapping Autopilot as an insert |
| 1C, push-in | **Fail** | No push-in: the model held the wide shot, the sword changed shape, then it cut hard to the close-up at about 4 s | Drop the push-in. 1C becomes a clip of the close-up only, starting from KF-1C-END. The edit cuts from 1B to 1C, or punches in |
| 2A, call tile | **Pass** | Painted throughout, mouth going, fist up, and the face size matches KF-1C-END | The whiteboard text is garbled. Reroll KF-2A with "a blank whiteboard" and a photographic wall (the left wall came out painted) |

**What the tests show:** keyframes with an edited end frame hold the paint and carry a single transformation well (8F, 2C). A camera move asked for inside a clip becomes a hard cut, so any reframing should be a separate keyframe or done in the edit. Gags need framing tight enough that the thing being reacted to fills the frame.

# Part 1 — New looks (stills)

Phase B. Every new look is an edit of an existing sheet in `cast/`, so faces come from the draft 1 sheets and never from text. Results are saved to `cast/characters/` and `cast/plates/`, next to the originals.

## Characters

**K-STEWARD · Klaus as a steward · edit of K-02**

`Run: python3 flux.py image K-STEWARD --images cast/characters/K-02.jpg`

```
Image 1 is Klaus, painted. Keep the three views, the poses, the dark painted ground, his face, scar, beard, hair, boots and the Old Master oil-painting rendering exactly as in image 1. Change only his clothes: over his long oxblood coat he now wears a short white catering steward's jacket with brass buttons, much too small for him, the coat's tails hanging out below it, and a small black bow tie at his throat. It must read clearly as a painting, not a photograph.
```

**K-HEADSET · Klaus in a headset · edit of K-02**

Headset reference for 2B, 2C and 2D, matched to the headset in KF-2A and KF-2C.

`Run: python3 flux.py image K-HEADSET --images cast/characters/K-02.jpg`

```
Image 1 is Klaus, painted. Keep the three views, the poses, the dark painted ground, his face, scar, beard, hair, clothes and the Old Master oil-painting rendering exactly as in image 1. Add only a black over-ear office headset with a thin microphone boom curving to the left corner of his mouth, painted in the same style. It must read clearly as a painting, not a photograph.
```

**V-QZIP · Voss at the offsite · edit of V-2026**

`Run: python3 flux.py image V-QZIP --images cast/characters/V-2026.jpg`

```
Image 1 is Voss. Keep the three views, the poses, the plain mid-grey background, his face, silver hair, rimless glasses, age and build exactly as in image 1. Change only his clothes: a navy quarter-zip pullover over a pale blue open-collar shirt, beige chinos and brown leather boat shoes, the look of an executive at a company offsite on a yacht. Photorealistic, sharp detail.
```

**E-CATER · the eleven in catering whites · edit of E-2026**

`Run: python3 flux.py image E-CATER --images cast/characters/E-2026.jpg`

```
Image 1 is the eleven office workers. Keep all eleven people, their faces, hair, glasses, ages, builds and their order in the line-up exactly as in image 1, on the same plain mid-grey background. Change only their clothes: every one of them now wears identical catering whites, a white double-breasted waiter's jacket, black trousers and black shoes, and no lanyards. The tall IT administrator keeps his long hair; the receptionist keeps her red glasses. Photorealistic, sharp detail.
```

## Plates

**P-YACHT · 21:9 · text to image**

The yacht SYNERGY at the quay, for 8A, and the model for every exterior shot of the yacht.

`Run: python3 flux.py image P-YACHT --aspect 21:9`

```
A sleek white modern luxury motor yacht, about thirty metres long, with a raked windscreen and an open upper sun deck, moored stern-on at a stone quay in Hamburg harbour on a bright overcast morning. Its name "SYNERGY" is written in clean silver capital letters on the white hull near the stern. A narrow aluminium gangway with rope rails runs from the stern deck down to the quay. Red-brick warehouses and harbour cranes behind. No people. Real photograph, anamorphic widescreen, fine film grain.
```

**P-SUNDECK · 21:9 · image 1 = P-YACHT**

For 8B, 8D, 8E and 8G. The flagpole is planted for the flag gag. P-YACHT came out as a sport yacht with no upper deck, so the "sun deck" is its open aft deck. Take 1 put garbled lettering ("SYNERST") on the flag, so take 2 asks for a wave emblem and no letters.

`Run: python3 flux.py image P-SUNDECK --aspect 21:9 --images cast/plates/P-YACHT.jpg`

```
Image 1 is the yacht. Show the open aft deck of this same yacht at sea, used as its sun deck: the same white sofas and teak deck as in image 1, a small cocktail bar with champagne glasses, and at the very stern a tall flagpole flying a navy corporate flag with a simple white wave emblem and no letters or words on it. The grey-green North Sea all around and the Hamburg harbour cranes falling away behind. No people. Real photograph, anamorphic widescreen, bright overcast daylight.
```

**P-SALON · 21:9 · image 1 = P-YACHT**

For Scene 9.

`Run: python3 flux.py image P-SALON --aspect 21:9 --images cast/plates/P-YACHT.jpg`

```
Image 1 is the yacht. Show the main salon inside this same yacht: a long low white leather sofa against the windows, a glass coffee table in front of it, pale oak floor, brushed steel trim, and wide windows onto the grey North Sea. Clean, expensive and cold. No people. Real photograph, anamorphic widescreen, soft daylight from the windows.
```

**P-BOARD-CASE · edit of P-BOARD**

The founding chest, planted for Scene 4. It's the same chest as in 5C (1400) and the drawing on the invoice in Scene 9. The plaque is left blank, and its text is added in the edit.

`Run: python3 flux.py image P-BOARD-CASE --images cast/plates/P-BOARD.jpg`

```
Image 1 is the boardroom. Add one thing: against the side wall, a waist-high museum display case of clear glass on a black plinth, lit from above, holding a weathered medieval oak chest bound with black iron bands and studded with iron rivets, its heavy hasp padlocked. A small blank brass plaque is fixed to the plinth. Keep the room, the table, the chairs, the screen, the windows and the light exactly as in image 1. Photorealistic.
```

## Phase B results (8 Dec)

Spent $1.14 of the $5 budget for phase B: 9 stills, including 1 reroll. Each new look was checked side by side with its source sheet.

| Still | Verdict | Notes |
|---|---|---|
| K-STEWARD | Pass | The steward's jacket is too small, and the coat tails hang out below it like a skirt, which works as a gag. Still painted |
| K-HEADSET | Pass | The headset matches KF-2A and KF-2C |
| V-QZIP | Pass | Same face as V-2026 |
| E-CATER | Pass | All eleven faces in the same order as E-2026. The IT administrator keeps his long hair, the receptionist her red glasses, and Anna her glasses on her head. The whites came out as chef's jackets, which still read as catering |
| P-YACHT | Pass | A sport yacht with an open aft deck, "SYNERGY" legible on the stern, and the gangway to the quay |
| P-SUNDECK | Pass on take 2 | Matches P-YACHT. Take 1's flag had garbled lettering; take 2 has a wave emblem (`draft-2/out/takes/P-SUNDECK.r1.jpg`) |
| P-SALON | Pass | A white L-shaped sofa against the windows, and a glass table |
| P-BOARD-CASE | Pass | The iron-bound chest in a glass case by the windows, with a blank plaque. The chest is small in the wide shot, so 4B frames it closer |

# Part 2 — Clips

_Written scene by scene in phase C, in the order of `render-plan-v7.md`. Every shot is a 5 s minimum. Each clip with Klaus in it has painted start and end keyframes._

## Phase C results (8 Dec)

Every keyframe for draft 2 is done: 58 in `draft-2/out/keyframes/`, including the phase A frames still in use and the T1 frame grab. Phase C cost $8.44 of its $17 budget, Scene 8 included. Every still was checked against its references before any video was rendered. 11 rerolls are in `draft-2/out/takes/`.

**The repeating failure, and its fix:** when someone is added to a crowded frame, the model duplicates them (Klaus in 8A twice, Anna in 9B-END), seats them in the wrong place (Anna in 4M), or leaks paint over the whole frame (8A). These prompts fix it: "add exactly one new person", "there are exactly two people", "only Klaus is painted; everything else keeps image 1's colours", and saying exactly where the person sits.

**Known small flaws:** KF-2B shows Anna at her own keyboard, not yet reaching, so the reach is left to the video. KF-2C-END has the tankard upright. KF-9D puts Anna on the sofa beside Felix. KF-INS-9's figures are in dollars, which the edit can cover. KF-8F-END paints the whole frame amber.

**API limit:** at most 8 jobs at a time per endpoint. More return 429 and aren't charged.

## Phase C audit and rerolls (9 Dec)

Before phase D, all 58 keyframes were checked at full size for continuity, story beats and physics, along with the first and last frames of the ten draft-1 clips the cut reuses (1A, 3A, 3B, 4A, 5A, 5B, T2, 6A, 6B, 6C). This section lists what the audit found, the rerolls that fix it, in the order they must run, and the budget.

**Physics:** clean apart from one frame. No extra fingers or limbs, nobody merging into furniture, nobody unsupported. The one violation is the floating champagne glass in KF-8D-END (R5).

**Found, to fix (R1–R10 below):**

- Scene 4: Anna vanishes from KF-4D, 4D-END and 4E, though she sits at Klaus's shoulder in 4M and 4F, and her chair is in frame. KF-4D asked for a medium close-up with her out of frame; the model went wide instead, so the fix adds her back rather than tightening the shot. KF-4E also loses two of the four executives.
- Scene 4: the man in the grey suit in KF-4F and 4F-END isn't Felix, though "His father's on the board" is about him.
- Scene 9: the three other board members are silver-haired Voss lookalikes, unlike anyone in Scene 4's board, and KF-9C reads as Voss triplets. One board member vanishes in 9A-END. The whole board vanishes in 9B and 9B-END, though the camera faces the sofa's wall. 9D seats Anna on the sofa. 9C's sheet is headed "OPERATIONS SUMMARY", not the invoice.
- Scene 8: KF-8E still flies the navy flag, though it plays after the flag swap in 8D. Voss has no glasses in 8D and 8D-END, though he wears them in 4B, 4C and 8G. In 8D-END his glass floats beside his chest.
- Beats the keyframes miss: KF-7A-END (Klaus never turns to Anna) and KF-5A-FINGER (no finger on the page).
- KF-INS-9 is in dollars; 4A's screen says €2.4 billion.
- Smaller: Klaus reads as photographic in KF-8A and 8A-END. The tankard is upright in KF-2C-END and 2D. In 2D the colleagues are still staring. In 2B-END only three or four heads have turned.

**Found, accepted:**

- 4A (draft 1, enhanced) shows about nine executives in navy suits, no visible Klaus or Anna, and a screen on the side wall; 4M has four executives with Klaus and Anna and a TV on the back wall. To be judged in the rough cut (decision 1).
- The 7A/7B break room holds ten of the eleven: the long-haired IT administrator is missing. It comes from draft 1's KF-7A, which is 7A's start frame.
- 2A's loose hair against the bun from 2B on (2A matches 1C for the cut). 5B's desk is dark wood, 5A's is grey. The garbled "SOVUL SHAKES" sign in 5A (from draft 1's KF-5A). 8H's painted sky. The garbled logo on Anna's jacket in 9D. KF-2B's missing reach and KF-8F-END's amber frame (already decided above).

**Corrections to the first pass:** five men on the sofa in Scene 9 is intended (the script says "the board"). KF-5C-END is fine: the open palm comes from the left, Klaus's hand from the right.

**How to run a reroll.** `flux.py` never overwrites: a second render lands as `KF-X.2.jpg`. Compare it with the current `KF-X.jpg` against the "Check" line. If it passes, move the old file to `draft-2/out/takes/KF-X.rN.jpg` (the next free N) and rename the new one to `KF-X.jpg`. If it fails, move the new file to `takes/` and try again, up to three tries before rethinking the prompt. Run each chain top to bottom, because later frames are edits of earlier ones. Independent chains can run side by side, at most 8 jobs at a time.

**Budget:** 26 stills at about 1.7 tries each, about 44 renders at $0.14, so about $6.20. That leaves about $2.40 of phase C's $17. Logged spend before the rerolls is $77.59 against the $95 guard, so the guard doesn't need raising.

**Decisions to make:**

1. 4A's boardroom: accept for now and judge it in the rough cut (recommended), or re-render 4A in phase D (about $3 with the enhance).
2. INS-9 euros: reroll R8 for $0.14 (recommended), or cover the figures in the edit.
3. R10 (Klaus's paint in 8A): run it, or accept him as he is at that size.

**R1 · Scene 9 chain (8 stills).** The board is rebuilt from Scene 4's executives, using KF-4D as the reference for their faces. Voss sits next to Felix, so 9C and 9D frame them together.

`Run: python3 flux.py image KF-9A-BASE --aspect 21:9 --images cast/plates/P-SALON.jpg cast/characters/V-QZIP.jpg cast/characters/F-2026.jpg draft-2/out/keyframes/KF-4D.jpg`

```
Image 1 is the yacht's salon. Image 2 is Voss. Image 3 is Felix. Image 4 is a board meeting. A wide locked-off shot of the salon in image 1: exactly five men sit in a tidy row on the long white sofa, knees together, like schoolboys waiting outside the headmaster's office. From left to right: the dark-haired man in the navy suit from image 4; the grey-haired man with dark-rimmed glasses from image 4; the man with short greying hair in the navy suit from image 4; Voss from image 2, in his navy quarter-zip and rimless glasses; and at the right end, Felix from image 3, in his slim grey suit and white sneakers. The three men from image 4 wear their suits without ties. Every face is different, and each keeps its face from images 2, 3 and 4. Do not include the painted man from image 4. In front of them, the glass coffee table, with a clear empty space in front of the table. Real photograph, anamorphic widescreen, soft daylight from the windows.
```

Check: five different men, the three from Scene 4 recognisable, Voss with glasses next to Felix, no painted figure.

`Run: python3 flux.py image KF-9A-K --images draft-2/out/keyframes/KF-9A-BASE.jpg cast/characters/K-STEWARD.jpg` with the KF-9A-K prompt in its scene section, adding at the end: "All five men stay seated on the sofa exactly as in image 1; the painted man stands to the right of the table and hides none of their faces."

`Run: python3 flux.py image KF-9A --images draft-2/out/keyframes/KF-9A-K.jpg cast/characters/A-2026.jpg` with the KF-9A prompt in its scene section, adding: "She stands on the near side of the table, beside the painted man, not between the table and the sofa. All five seated men stay exactly as in image 1."

`Run: python3 flux.py image KF-9A-END --images draft-2/out/keyframes/KF-9A.jpg` with the KF-9A-END prompt in its scene section, adding: "All five men stay seated on the sofa, and none of them is removed."

`Run: python3 flux.py image KF-9B --images draft-2/out/keyframes/KF-9A-END.jpg`

```
Image 1 is the salon. Move the camera closer, keeping it on the same side of the room and facing the same way as in image 1: a medium shot of the painted man leaning over the glass table, his hand flat on the sheet of rough paper, and the woman in the white catering jacket standing beside him holding a printed spreadsheet. Behind the table, the five men still sit in a row on the white sofa, slightly soft, their knees and faces visible past the table. Keep every face and costume exactly as in image 1. The painted man stays an Old Master oil painting exactly as in image 1; everyone else and the salon stay a real photograph.
```

`Run: python3 flux.py image KF-9B-END --images draft-2/out/keyframes/KF-9B.jpg`

```
Image 1 is the salon. Change only the woman in the white catering jacket: standing where she stands in image 1, she leans forward and lays her printed spreadsheet flat on top of the rough paper on the glass table, her fingertips on it. No one is added. The painted man, the five seated men, the framing and the salon stay exactly as in image 1.
```

`Run: python3 flux.py image KF-9C --images draft-2/out/keyframes/KF-9A.jpg`

```
Image 1 is the salon. Reframe it as a medium close-up of the silver-haired man in the navy quarter-zip and rimless glasses on the sofa, holding a crisp printed sheet headed "INVOICE" in both hands and reading it. Beside him on the sofa, softer, the young man in the slim grey suit on one side and the man with short greying hair on the other, each with his own face exactly as in image 1. Keep the light exactly as in image 1.
```

`Run: python3 flux.py image KF-9D --images draft-2/out/keyframes/KF-9A.jpg`

```
Image 1 is the salon. Reframe it as a medium close-up of the young man with slick dark hair in the slim grey suit at the right end of the sofa, leaning over toward the silver-haired man in the navy quarter-zip beside him to peer at the printed sheet in that man's hands, eager and blank. The only two people in the frame are these two seated men; no woman is in the frame. Keep both faces, their clothes and the light exactly as in image 1.
```

Check, whole chain: the same five faces in every frame; nobody vanishes; Anna is always standing; 9C's sheet says INVOICE.

**R2 · Scene 4: Anna back in 4D and 4E (3 stills).** KF-4D keeps its Klaus and gains Anna; 4D-END is rebuilt from it.

`Run: python3 flux.py image KF-4D --images draft-2/out/keyframes/KF-4D.jpg cast/characters/A-2026.jpg`

```
Image 1 is the board meeting. Image 2 is Anna. Add exactly one new person, Anna from image 2, seated in the chair immediately to the right of the painted man at the near corner of the table, close enough that their shoulders almost touch, a notepad in front of her, looking down the table. She is a real photograph. Keep the painted man an Old Master oil painting exactly as in image 1, and keep the four executives, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py image KF-4D-END --images draft-2/out/keyframes/KF-4D.jpg` with the KF-4D-END prompt in its scene section, adding: "The woman beside him stays exactly as in image 1."

`Run: python3 flux.py image KF-4E --images draft-2/out/keyframes/KF-4M.jpg`

```
Image 1 is the board meeting. Reframe it as a medium shot down the table toward the young man with slick dark hair in the slim grey suit, who rises from his chair with a very pleased grin. Everyone else stays seated exactly where they sit in image 1: the painted man and the woman beside him at the near corner, the dark-haired man and the man with short greying hair in navy suits, and the grey-haired man with dark-rimmed glasses. Keep every face, the painted man's Old Master oil-painting rendering, the room and the light exactly as in image 1.
```

Check: Anna at Klaus's shoulder; four executives in 4E.

**R3 · Scene 4: Felix in 4F (2 stills).**

`Run: python3 flux.py image KF-4F --images draft-2/out/keyframes/KF-4F.jpg cast/characters/F-2026.jpg`

```
Image 1 is the board meeting. Image 2 is Felix. Change only the man in the light grey suit at the table: he is Felix from image 2, young, with slick dark hair and a pleased grin, in the same seat and pose. Keep the painted man, the woman, the other executives, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py image KF-4F-END --images draft-2/out/keyframes/KF-4F.jpg` with the KF-4F-END prompt in its scene section.

Check: Felix matches 4E and 4M.

**R4 · Scene 8: the skull flag in 8E (1 still).**

`Run: python3 flux.py image KF-8E --images draft-2/out/keyframes/KF-8E.jpg draft-2/out/keyframes/KF-8D-END.jpg`

```
Image 1 is the sun deck. Image 2 shows the new flag. Change only the flag on the flagpole: it is now the black flag with the white skull from image 2, snapping in the wind. Keep Felix, the caterer, the tray, the deck, the framing and the light exactly as in image 1.
```

**R5 · Scene 8: Voss's glasses and the floating glass (2 stills).**

`Run: python3 flux.py image KF-8D --images draft-2/out/keyframes/KF-8D.jpg`

```
Image 1 is the sun deck. Change only this: the silver-haired man wears thin rimless glasses. Keep his face, everything else, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py image KF-8D-END --images draft-2/out/keyframes/KF-8D.jpg`

```
Image 1 is the flag being lowered. Change three things: at the top of the flagpole now flies a black flag with a simple white skull, snapping in the wind; the navy flag lies folded over the caterer's arm; and the silver-haired man has set his champagne glass down on the flat top of the rail beside him and applauds politely with both hands, delighted. Keep his rimless glasses, the faces, the framing, the yacht and the light exactly as in image 1.
```

Check: glasses in both; the glass stands on the rail, held by nothing.

**R6 · Scene 7: Klaus turns to Anna (1–2 stills).**

`Run: python3 flux.py image KF-7A-END --images draft-1/out/keyframes/KF-7A.jpg`

```
Image 1 is the break room at night. Change only the painted man: he has turned his back on the whiteboard and faces the woman in the mustard cardigan beside him, his body turned toward her and his face in three-quarter view to the camera, looking down at her. Keep his Old Master oil-painting rendering, everyone else, the room, the framing and the light exactly as in image 1.
```

Then compare the room and the people with the current KF-7B-END. If they match, keep 7B-END. If not, rebuild it with the KF-7B-END prompt in its scene section, from the new 7A-END.

**R7 · Scene 5: the finger (1 still).**

`Run: python3 flux.py image KF-5A-FINGER --images draft-2/out/keyframes/KF-5A-P2.jpg`

```
Image 1 is the night office. Change two things: the painted man's right hand has left the mouse and rests on the second printed page on the desk, his forefinger extended and touching the top line of the page, his left hand off the keyboard; and the woman stands beside the desk with her arms folded, looking at him. Keep both their faces and clothes, the painted man's Old Master oil-painting rendering, the office and the light exactly as in image 1.
```

KF-5D and 5D-END are reframes that don't show his hands, so they stay.

**R8 · INS-9 in euros (1 still, decision 2).** The KF-INS-9 prompt in its scene section, adding: "Every figure is in euros, written with the € sign; there are no dollar signs."

**R9 · Scene 2 (4 stills).**

`Run: python3 flux.py image KF-2B-END --images draft-2/out/keyframes/KF-2B-END.jpg`

```
Image 1 is the office. Change only the colleagues in the background: every one of them has turned in their seat to stare at the painted man. Keep the painted man, the woman at the next desk, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py image KF-2C-END --images draft-2/out/keyframes/KF-2C-END.jpg`

```
Image 1 is the medium close-up. Change only the pewter tankard: it stands upside down on the desk, its open mouth on the desk and its base in the air. Keep the painted man, the drop of coffee in his beard, the framing, the office and the light exactly as in image 1.
```

`Run: python3 flux.py image KF-2D --images draft-2/out/keyframes/KF-2D.jpg`

```
Image 1 is the office. Change two things: the pewter tankard on the painted man's desk stands upside down, its open mouth on the desk; and every colleague in the background is back at work, looking at their own screen. Keep the painted man, the woman, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py image KF-2D-END --images draft-2/out/keyframes/KF-2D.jpg` with the KF-2D-END prompt in its scene section.

**R10 · Scene 8: Klaus painted on the gangway (2 stills, decision 3).**

`Run: python3 flux.py image KF-8A --images draft-2/out/keyframes/KF-8A.jpg cast/characters/K-STEWARD.jpg`

```
Image 1 is the caterers boarding the yacht. Image 2 is Klaus, painted. Change only the man in the steward's jacket on the quay: render him as an Old Master oil painting exactly like image 2, with thick brushstrokes, amber varnish and craquelure, in the same place and pose. Only he is painted: the sky, the water, the warehouses, the yacht, the quay and the caterers stay exactly the photograph of image 1, with no paint texture and no amber tint.
```

`Run: python3 flux.py image KF-8A-END --images draft-2/out/keyframes/KF-8A-END.jpg cast/characters/K-STEWARD.jpg` with the same prompt, changing "on the quay" to "on the yacht".

Check: one Klaus, painted; the rest of the frame unchanged.

**Reroll results (9 Dec).** All ten done: 24 keyframes replaced, 34 renders including one moderated refusal, $4.64 (logged spend $82.23). Every replaced frame's old version is in `draft-2/out/takes/` as its next `.rN`. Decisions taken: 4A is accepted for now, INS-9 was rerolled in euros, and R10 was run.

- **R1, Scene 9:** done, with changes to the plan. KF-9A-K's first take hid Voss behind Klaus, so the second puts Klaus to the right of the sofa. KF-9A with Anna's A-2026 sheet was refused by moderation ("Protected Content", charged). The retry used Anna cropped from the old KF-9A in her catering jacket as image 2, and put her across the room from Klaus. A third take moved the two of them together in front of the table: Klaus towers over the board and hides the executive with the glasses, but Voss and Felix stay clear. 9A-END, 9B, 9B-END, 9C and 9D are all built from that 9A and passed first time. 9B keeps the board on the sofa behind Klaus. In 9B-END Anna has already straightened up, her spreadsheet lying on the tally sheet, which is where the clip's beat ends. Known flaw: 9C and 9D put Voss's neighbours on the opposite sides from the wide shot.
- **R2, R3, Scene 4:** done. Anna is back in 4D, 4D-END and 4E, and 4E has all four executives. KF-4F's first take gave Felix a tie; the second adds "open-collared white shirt, no tie".
- **R4, R5, Scene 8:** done. 8E flies the skull flag; Voss wears his glasses in 8D and 8D-END. In 8D-END's first take the caterer held a second skull flag; in the kept take the floating glass is gone, and neither the glass nor the navy flag is in frame. The 8D clip prompt now has Voss set his glass down on the rail.
- **R6, R7:** done. Klaus faces Anna in 7A-END, and the current 7B-END still matches its room, so it stays. His finger is on the page in 5A-FINGER.
- **R8:** done. INS-9 is in euros. Its figures came out smaller (€12.48 million principal); the TOTAL DUE box is still empty for the edit.
- **R9, Scene 2:** partly. 2B-END's second take turns every head while Anna keeps working; the first had her stare too. 2D's colleagues are back at work. FLUX would not turn the tankard upside down: two takes of 2C-END left it upright, and on 2D it melted into a metal dish. So the tankard stays upright in 2C-END, 2D and 2D-END, and the 2C clip prompt now sets it down "with a thud" rather than upside down.
- **R10:** done. Klaus is a little more painted in 8A and 8A-END. The gain is small at that size.

## Phase D results (9 Dec)

Pass 1 is done: 63 takes of 34 clips (two of every T1 and T2 clip, one of every T3), $21.12, logged spend $103.35. Two jobs (8D take 2, 2A take 2) lost their connection while polling; both were fetched by job id and logged, and `flux.py` now retries a dropped poll instead of crashing. Video jobs took 31 to 110 s each.

Grades: 40 Keep, 22 Maybe, 1 Fail. Every take's grade and reason is in `draft-2/review/grades.tsv`; frame sheets are in `draft-2/review/sheets/`, transcripts in `draft-2/review/text/`, and `draft-2/review/index.html` sets each clip's Keep and Maybe takes side by side for the listening pass. The transcripts come from faster-whisper (small.en), which garbles Klaus's accent, so a muddy transcript is a reason to listen, not a Fail.

Risks from the plan: 2B's reach reads (Anna's hand goes to the keyboard at 1 s); 2D take 1's beat 3 is silent; 6D take 1 holds for 8 s with no cut, so the split isn't needed; 9A's board stays at five; 8D take 1's glass floats for half a second, take 2 hands it towards the caterer instead.

Clips with no Keep yet: 4E, 4F, 5A-1, 5A-2, 8D, 9B (T1); 5C, 8F (T2); 4B, 8A, 8B (T3). Most are Maybes on muddy dialogue, which the listening pass may settle. The ones failing on picture: 8F (the cog sails in from the left instead of rising from the wake, twice), 9B (Anna's slide behind Klaus), 4B (camera creep and a heap of paper), 5C (the boy's palm arrives late).

**Re-grade after dubbing (9 Dec).** With every line dubbed, takes are judged on picture and mouth timing only. Up to Keep: 4F take 1 (Anna glances at Klaus at 3.5-4.5 s; cut around it or accept), 5A-1 take 2, 5A-2 take 2 (trim before the arms fold at 4.5 s), 8D take 2 (the glass goes to the caterer, no float), 4E take 1 (trim before the clap at 4.8 s). Now 45 Keep, 17 Maybe, 1 Fail.

**Pass 2 (run 9 Dec).** Only clips that fail on picture, each with a prompt fix first (marked "pass 2" in their sections):

| Clip | Fix | Takes | Cost |
|---|---|---|---|
| 8F | New end keyframe KF-8F-END.2: cog in the wake behind the stern, sky and quays photographic; beat 3 says it rises from the wake | 1 image + 2 | $0.74 |
| 9B | Anna steps up to his shoulder and holds the sheet up; no reach across him | 2 | $0.72 |
| 5C | Boy's palm enters at 1.5 s and waits; press from 2.5 s | 2 | $0.60 |
| 4B | Tripod lock and "the room never changes"; flat-palm pats | 1 (T3 cap) | $0.30 |
| 8A | Yacht stays moored; single file evenly spaced | 1 (T3 cap) | $0.36 |
| | | | **$2.72** |

No retake: 8B (punch in on Voss in the edit), 4E, 8D. Fallbacks if pass 2 fails: 9B take 1's last 3.5 s, 4B take 1's first 2.5 s, 8A take 1's first 3.5 s.

Pass 2 results: 8 takes and one keyframe, $2.84 (the keyframe was $0.14, not the $0.02 estimated), logged spend $106.19.

| Clip | Take | Grade | Note |
|---|---|---|---|
| 8F | 3 | Maybe | Cog pops in at full size in the wake at 1 s, then shrinks |
| 8F | 4 | Keep | Cog fades up out of the wake at 1.5-2 s; the paint change on the wake is faint |
| 9B | 3 | Keep | Steps up to his left shoulder, never passes behind him; sheet held at her waist |
| 9B | 4 | Keep | Holds the sheet up for the room at 2.5-3.5 s |
| 5C | 3 | Maybe | Palm at 3 s, press only at 4 s |
| 5C | 4 | Keep | Palm at 2.5 s, press at 3-3.5 s; cut by 3.8 s, before he lifts the coin again |
| 4B | 2 | Keep | Camera locked, room holds |
| 8A | 2 | Maybe | The yacht pivots again at 3-4 s, so the cause is the end keyframe's angle; T3 cap reached, the edit uses 0-3 s |

Every clip now has a Keep except 8A and 8B, which are cheats in the edit (8A: first 3 s; 8B: punch in on Voss). 8F is at its four-take cap. 9B and 4B takes were dubbed and added to the review pages. Totals: 50 Keep, 20 Maybe, 1 Fail.

## Scene 1 — The legend · 21:9

1A and 1B are reused from draft 1. The edit cuts 1B before Klaus shouts, so the shout plays in 1C's close-up. Draft 1's 1A voice-over is replaced in the edit.

### 1C · image-to-video · 21:9 · 5 s · keyframe KF-1C-END

Phase A showed that a push-in asked for inside a clip becomes a hard cut, so 1C is the close-up only, starting from KF-1C-END (phase A). Its last frame is the match into 2A.

`Run: python3 flux.py video 1C --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-1C-END.jpg`

```
Core summary: In a storm at sea, a painted pirate captain roars the start of a rousing speech to his crew, in a tight close-up.
Scene: The bow of a medieval cog at night in a storm, 1400. Tight close-up, locked off, one continuous take, no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-5.0s]: Close-up of Klaus's face, rain streaming down it. He shouts at full voice with total conviction, eyes blazing. His last word is cut off abruptly.
Audio:
Beat 1: Klaus shouts at full voice, "Hear me, all of you! Today, we—"
Ambience: storm wind, rain on timber, waves slamming the hull.
{{V_KLAUS}}
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

## Scene 2 — The office · 16:9

A video-call window (a red muted-microphone icon on Klaus's tile, Sabine's tile) is added to 2A and 2E in the edit. The HAMBURG title card is also added in the edit.

### 2A · image-to-video · 16:9 · 5 s · keyframe KF-2A

**KF-2A · edit of KF-1C-END · 16:9 · take 3**

Phase A's take 2 passed but had garbled whiteboard text and a painted left wall. This take asks for a blank whiteboard and a photographic room.

`Run: python3 flux.py image KF-2A --aspect 16:9 --images draft-2/out/keyframes/KF-1C-END.jpg`

```
Image 1 is the painted close-up. Keep the man's face exactly the same size, in the same position, with the same open-mouthed shouting expression. He stays an Old Master oil painting exactly as in image 1: thick visible brushstrokes, amber varnish, craquelure and Rembrandt chiaroscuro on his face, beard and coat, never photographic skin. The image fills the whole frame edge to edge: no monitor, no screen bezel, no border. Change three things: he now wears a black office headset with a small microphone boom by his mouth; the rain is gone from his face; and the storm behind him is replaced by a real, photographic, slightly blurred office: a plain grey wall and a completely blank white whiteboard with nothing written on it, seen through a laptop webcam with slight wide-angle distortion and flat fluorescent light. Only the man is painted; the wall and the whiteboard are a real photograph.
```

`Run: python3 flux.py video 2A --mode i2v --aspect 16:9 --duration 5 --keyframes draft-2/out/keyframes/KF-2A.jpg`

```
Core summary: Seen through a laptop webcam, a pirate who is a living oil painting keeps shouting a rousing speech, with total conviction, into a muted video call.
Scene: A webcam view of a man in an office, head and shoulders. Locked-off webcam, one continuous take, no cuts.
Subjects: {{KLAUS}} He wears a black office headset.
Beat 1 [0.0s-5.0s]: Klaus keeps shouting into the webcam with total conviction, fist rising into frame once, eyes blazing. His mouth moves constantly, but we hear nothing from him.
Audio:
Beat 1: no voice at all. Only a faint fluorescent hum and the soft hiss of a laptop microphone.
{{NO_MUSIC}}
Style: Photorealistic webcam footage of a real office; flat fluorescent light, slight wide-angle distortion. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 2B · image-to-video · 16:9 · 6 s · keyframes KF-2B at start, KF-2B-END at end

**KF-2B-BASE · 16:9 · image 1 = K-HEADSET, image 2 = P-OFFICE-DAY · two-step**

`Run: python3 flux.py image KF-2B-BASE --aspect 16:9 --images cast/characters/K-HEADSET.jpg cast/plates/P-OFFICE-DAY.jpg`

```
Image 1 is Klaus, painted, in a headset. Image 2 is the office. A locked-off medium-wide shot of the open-plan office in image 2. Klaus from image 1 sits at his desk on the right of the frame, wearing his headset, half-risen from his chair, one fist raised, mouth wide open in mid-shout at his monitor, which shows a video call. A pewter tankard full of black coffee stands by his keyboard, the brass ship's lantern glows on the desk and the sword leans on the filing cabinet. The adjoining desk on the left, touching his, is empty: an office chair, a keyboard and a monitor showing a spreadsheet. Colleagues work at desks in the background. Klaus stays an Old Master oil painting exactly as in image 1. {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
```

**KF-2B · edit of KF-2B-BASE · image 2 = A-2026**

`Run: python3 flux.py image KF-2B --images draft-2/out/keyframes/KF-2B-BASE.jpg cast/characters/A-2026.jpg`

```
Image 1 is the office with the painted man. Image 2 is Anna. Add Anna from image 2, seated at the empty adjoining desk on the left, her eyes on her own spreadsheet, not looking at him; her left arm stretches across to his keyboard, one finger on a key. She is a real photograph. Keep the painted man exactly as in image 1, an Old Master oil painting with thick brushstrokes and amber varnish, and keep the room, the framing and the light exactly as in image 1.
```

**KF-2B-END · edit of KF-2B**

`Run: python3 flux.py image KF-2B-END --images draft-2/out/keyframes/KF-2B.jpg`

```
Image 1 is the office. Change three things: the painted man's mouth is open at full shout, his fist high; every colleague in the background has turned in their seat to stare at him; and the woman at the next desk has taken her hand back to her own mouse, still looking at her own screen. Keep the painted man an Old Master oil painting exactly as in image 1, and keep the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py video 2B --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-2B.jpg draft-2/out/keyframes/KF-2B-END.jpg`

```
Core summary: In a real office, a colleague silently unmutes a pirate who is a living oil painting, and his battle cry booms across the open-plan floor.
Scene: An open-plan corporate office in daytime. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset. At the adjoining desk: {{ANNA_2026}}
Beat 1 [0.0s-1.5s]: Klaus is mid-gesture, fist raised, mouth moving. Without looking up from her spreadsheet, Anna presses one key on his keyboard.
Beat 2 [1.5s-3.5s]: Klaus's voice booms out at full volume. Anna takes her hand back.
Beat 3 [3.5s-6.0s]: Silence. Every head across the floor turns to stare at him. Anna keeps working.
Audio:
Beat 1: one key tap.
Beat 2: Klaus shouts at full voice, "—AND TAKE WHAT IS OURS!"
Beat 3: dead silence apart from the fluorescent hum.
{{V_KLAUS}}
Ambience: fluorescent hum, keyboards that stop.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 2C · image-to-video · 16:9 · 6 s · keyframes KF-2C at start, KF-2C-END at end

Take 2 of the phase A test. It's tighter, so his throat reads, and it's built from 2B's room. Phase A's KF-2C and KF-2C-END are in `draft-2/out/takes/` as `.r1`.

**KF-2C · edit of KF-2B-END**

`Run: python3 flux.py image KF-2C --images draft-2/out/keyframes/KF-2B-END.jpg`

```
Image 1 is the office. Reframe it as a locked-off medium close-up of the painted man alone, seated back down at his desk, chest and head filling the frame, his headset on, the pewter tankard full of black coffee in his right hand at chest height, his left hand flat on the desk. The woman at the next desk is out of frame. The office behind him is soft and photographic. He stays an Old Master oil painting exactly as in image 1.
```

**KF-2C-END · edit of KF-2C**

`Run: python3 flux.py image KF-2C-END --images draft-2/out/keyframes/KF-2C.jpg`

```
Image 1 is the medium close-up. Change only this: the pewter tankard now stands upside down and empty on the desk in front of him, he sits upright with his mouth closed, utterly calm, looking straight ahead, and a drop of coffee hangs in his beard. Keep his painted rendering, the headset, the framing, the office and the light exactly as in image 1.
```

`Run: python3 flux.py video 2C --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-2C.jpg draft-2/out/keyframes/KF-2C-END.jpg`

```
Core summary: A pirate who is a living oil painting, on a video call, drains a litre tankard of coffee in one long unbroken pull while his HR manager drones on.
Scene: An open-plan corporate office in daytime. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset.
Beat 1 [0.0s-1.0s]: Klaus lifts the heavy pewter tankard to his mouth. His left hand stays flat on the desk.
Beat 2 [1.0s-5.0s]: He tips his head back and drinks in one long unbroken pull, his throat working with each gulp, the tankard rising higher and higher, never pausing for breath. His left hand never moves.
Beat 3 [5.0s-6.0s]: He sets the empty tankard down on the desk with a thud and sits perfectly still, mouth closed.
Audio:
Beat 1-2: steady loud gulping. From his headset, thin and compressed, a cheerful woman's voice says, "…Great. Thanks, Klaus. So, circling back on the action items from our last alignment session…"
Beat 3: the tankard thuds on the desk.
Ambience: fluorescent hum, distant keyboards.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 2D · image-to-video · 16:9 · 6 s · keyframes KF-2D at start, KF-2D-END at end

The belch is added in the edit. Klaus only holds still for it, so the clip must not generate any sound from him in beat 3.

**KF-2D · edit of KF-2B-END**

Take 1 left Anna facing her screen. Take 2 swivels her chair round to face him.

`Run: python3 flux.py image KF-2D --images draft-2/out/keyframes/KF-2B-END.jpg`

```
Image 1 is the office. Change three things: the painted man sits upright in his chair, mouth closed, the empty pewter tankard standing upside down on his desk; the woman at the next desk has swivelled her chair fully round to face the painted man, her back to her own screen, looking straight at him, eyebrows raised, her face turned toward him and clearly visible; and the colleagues in the background are back at work. Keep the painted man an Old Master oil painting exactly as in image 1, and keep the room, the framing and the light exactly as in image 1.
```

**KF-2D-END · edit of KF-2D**

`Run: python3 flux.py image KF-2D-END --images draft-2/out/keyframes/KF-2D.jpg`

```
Image 1 is the office. Change only the painted man's face: his cheeks are puffed out slightly and his eyes are half closed in deep contentment, lips parted. Keep everything else, including the woman's expression, exactly as in image 1.
```

`Run: python3 flux.py video 2D --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-2D.jpg draft-2/out/keyframes/KF-2D-END.jpg`

```
Core summary: A dry accountant asks her painted pirate colleague if he really just drank that whole coffee in one go; he says yes, and prepares, with great dignity, to belch.
Scene: An open-plan corporate office in daytime. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset. At the adjoining desk: {{ANNA_2026}}
Beat 1 [0.0s-3.0s]: Anna looks at Klaus and speaks, flat and precise.
Beat 2 [3.0s-4.0s]: Klaus answers without looking at her.
Beat 3 [4.0s-6.0s]: Klaus's chest swells, his cheeks puff out slightly, his lips part, and his eyes half close in deep contentment. Anna keeps looking at him.
Audio:
Beat 1: Anna says, "Did you seriously just drink that entire coffee in one pull?"
Beat 2: Klaus says, "Yes."
Beat 3: no sound from Klaus at all; only the fluorescent hum.
{{V_ANNA}} {{V_KLAUS}}
Ambience: fluorescent hum, distant keyboards.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 2E · image-to-video · 16:9 · 5 s · keyframe draft-1 KF-2A

This reuses draft 1's webcam frame of Sabine (`draft-1/out/keyframes/KF-2A.jpg`), so it needs no new still.

`Run: python3 flux.py video 2E --mode i2v --aspect 16:9 --duration 5 --keyframes draft-1/out/keyframes/KF-2A.jpg`

```
Core summary: On a video call, a cheerful HR manager pauses, then tells a colleague he is not on mute.
Scene: A webcam view of a woman in a meeting room, head and shoulders. Locked-off webcam, one continuous take, no cuts.
Subjects: {{SABINE_2026}}
Beat 1 [0.0s-2.5s]: Sabine stops mid-sentence. Her smile holds, slightly frozen.
Beat 2 [2.5s-5.0s]: She leans a little toward the lens and speaks, still smiling.
Audio:
Beat 2: Sabine says, "…Klaus, you're not on mute."
{{V_SABINE}} Her voice has the thin, compressed sound of a laptop speaker.
Ambience: a faint hum in her meeting room.
{{NO_MUSIC}}
Style: Photorealistic webcam footage; slight wide-angle distortion, flat office light.
{{NO_SUBS}}
```

## Scene 3 — Meet Klaus · 16:9 with one 21:9 insert

3A and 3B are reused from draft 1. 3B already has Felix diving behind the barrel. T1 is retaken as draft 1's audit asked.

### T1 · image-to-video · 16:9 · 5 s · keyframes KF-T1-START at start, KF-T1-END at end

**KF-T1-START · frame grab from draft 1's 3A at 6.5 s, where the edit leaves 3A**

`Run: ffmpeg -ss 6.5 -i draft-1/out/video/3A.mp4 -frames:v 1 -q:v 2 draft-2/out/keyframes/KF-T1-START.jpg`

**KF-T1-END · edit of KF-T1-START · image 2 = P-DECK**

`Run: python3 flux.py image KF-T1-END --images draft-2/out/keyframes/KF-T1-START.jpg cast/plates/P-DECK.jpg`

```
Image 1 is the interview. Image 2 is the ship's deck. Repaint the whole of image 1 as an Old Master oil painting, in the same style as the man. The walls of the break room are dissolving into painted smoke, sails and rigging like those in image 2; the poster has become a torn sail, and the mug in his hands is now a pewter tankard. Keep the man's position, pose, head angle and face exactly as in image 1. {{LOOK_1400}}
```

`Run: python3 flux.py video T1 --mode i2v --aspect 16:9 --duration 5 --keyframes draft-2/out/keyframes/KF-T1-START.jpg draft-2/out/keyframes/KF-T1-END.jpg`

```
Core summary: In a real break room, the oil paint of a painted pirate spreads out from him until the whole room becomes a painting of a ship in battle.
Scene: A corporate break room that turns into a painted ship's deck. One continuous take, no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-1.0s]: Medium shot, locked off. Klaus sits still with the mug, in the real, photographic break room.
Beat 2 [1.0s-5.0s]: {{PAINT_SPREAD}} The walls dissolve into painted smoke and sails, and the mug becomes a pewter tankard. Klaus does not move.
Audio:
Beat 2: wet brushstrokes swelling into wind, creaking timber and distant shouting.
{{NO_MUSIC}}
Style: Starts as photographic office footage. {{LOOK_OFFICE}} Ends as a painting. {{LOOK_1400}}
{{NO_SUBS}}
```

## Scene 4 — Record profits · 16:9

4A is reused from draft 1, but only up to "The strongest year in our company's history" and the applause. Its second line ("some difficult decisions on headcount") is replaced by 4C. Slides are added to the wall screen in the edit, including OCEAN 2.0 with a headshot cropped from F-2026.

The master is draft 1's KF-4B (the board around the table, Klaus at the near end, Voss standing), edited in two steps. First, Klaus's hand comes down, the case is added and Felix joins. Then Anna is added. Every other angle is an edit of the master. 4D and 4H share keyframes, and so do 4C and 4G.

**KF-4M-1 · edit of draft-1 KF-4B · image 2 = P-BOARD-CASE, image 3 = F-2026**

`Run: python3 flux.py image KF-4M-1 --images draft-1/out/keyframes/KF-4B.jpg cast/plates/P-BOARD-CASE.jpg cast/characters/F-2026.jpg`

```
Image 1 is the board meeting. Image 2 shows a glass display case holding an iron-bound medieval chest. Image 3 is Felix. Change three things. First, the painted man at the near end of the table has lowered his raised hand and sits with his hands folded on the table. Second, against the window wall beside the standing silver-haired man, add the glass display case with the iron-bound chest from image 2, on its black plinth. Third, replace the seated executive furthest from the camera with Felix from image 3, in his slim grey suit, grinning. Keep the painted man an Old Master oil painting exactly as in image 1; everything and everyone else stays a real photograph. Keep the room, the framing, the other executives and the light exactly as in image 1.
```

**KF-4M · edit of KF-4M-1 · image 2 = A-2026**

Take 1 seated Anna mid-table next to Voss. Take 2 puts her at Klaus's shoulder.

`Run: python3 flux.py image KF-4M --images draft-2/out/keyframes/KF-4M-1.jpg cast/characters/A-2026.jpg`

```
Image 1 is the board meeting with the painted man. Image 2 is Anna. Add exactly one new person, Anna from image 2, seated in the chair immediately beside the painted man, at the corner of the table nearest the camera, close enough that their shoulders almost touch, with a notepad, looking down the table toward the standing man. She is not near the standing man and not in the middle of the table. She is a real photograph. Keep the painted man an Old Master oil painting exactly as in image 1, and keep everyone else, the room, the framing and the light exactly as in image 1.
```

### 4B · image-to-video · 16:9 · 5 s · keyframe KF-4B

**KF-4B · edit of KF-4M**

`Run: python3 flux.py image KF-4B --images draft-2/out/keyframes/KF-4M.jpg`

```
Image 1 is the board meeting. Reframe it as a medium shot of the standing silver-haired man beside the glass display case, his hand resting on the top of the glass, smiling with pride; the iron-bound chest is clearly visible inside the case, and the harbour lies beyond the window. Keep his face, glasses, suit, the case, the chest and the light exactly as in image 1.
```

`Run: python3 flux.py video 4B --mode i2v --aspect 16:9 --duration 5 --keyframes draft-2/out/keyframes/KF-4B.jpg`

```
Core summary: A chief executive pats the display case holding his company's founding treasure chest and praises six centuries of stewardship.
Scene: An executive boardroom high above Hamburg harbour. Locked-off camera on a tripod: it never moves, zooms or pushes in, and the room behind Voss never changes. One continuous take, no cuts.
Subjects: {{VOSS_2026}}
Beat 1 [0.0s-1.5s]: Voss lifts his hand and pats the top of the glass case twice with his flat palm, fondly.
Beat 2 [1.5s-5.0s]: He speaks to the room, one hand still on the glass.
Audio:
Beat 1: two soft pats on glass.
Beat 2: Voss says, "Six centuries of responsible stewardship."
{{V_VOSS}}
Ambience: quiet air conditioning, a pen clicking.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4C · image-to-video · 16:9 · 5 s · keyframe KF-4C

**KF-4C · edit of KF-4M**

`Run: python3 flux.py image KF-4C --images draft-2/out/keyframes/KF-4M.jpg`

```
Image 1 is the board meeting. Reframe it as a medium close-up of the standing silver-haired man, one hand on a chair back, a thin smile, the harbour behind him through the glass. Keep his face, rimless glasses, suit and the light exactly as in image 1.
```

`Run: python3 flux.py video 4C --mode i2v --aspect 16:9 --duration 5 --keyframes draft-2/out/keyframes/KF-4C.jpg`

```
Core summary: A chief executive smoothly announces job cuts as a sign of confidence.
Scene: An executive boardroom high above Hamburg harbour. Locked-off camera, one continuous take, no cuts.
Subjects: {{VOSS_2026}}
Beat 1 [0.0s-1.0s]: Voss glances at a slide off screen.
Beat 2 [1.0s-5.0s]: He turns back to the room and speaks pleasantly.
Audio:
Beat 1: the click of a slide clicker.
Beat 2: Voss says, "Which gives us the confidence to rightsize."
{{V_VOSS}}
Ambience: quiet air conditioning.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4D · image-to-video · 16:9 · 5 s · keyframes KF-4D at start, KF-4D-END at end

Beat 1 doubles as the shot of Klaus staring at the chest.

**KF-4D · edit of KF-4M**

`Run: python3 flux.py image KF-4D --images draft-2/out/keyframes/KF-4M.jpg`

```
Image 1 is the board meeting. Reframe it as a locked-off medium close-up of the painted man at the near end of the table, hands folded on the table, staring flatly down the table toward the far end. The woman beside him is out of frame. The executives behind him are soft and photographic. He stays an Old Master oil painting exactly as in image 1, with thick brushstrokes, amber varnish and craquelure.
```

**KF-4D-END · edit of KF-4D**

`Run: python3 flux.py image KF-4D-END --images draft-2/out/keyframes/KF-4D.jpg`

```
Image 1 is the medium close-up. Change only this: the painted man leans forward slightly, his mouth closed, his eyes hard. Keep his painted rendering, the framing, the room and the light exactly as in image 1.
```

`Run: python3 flux.py video 4D --mode i2v --aspect 16:9 --duration 5 --keyframes draft-2/out/keyframes/KF-4D.jpg draft-2/out/keyframes/KF-4D-END.jpg`

```
Core summary: In a boardroom, a pirate who is a living oil painting tells the chief executive he is throwing men overboard in calm seas.
Scene: An executive boardroom. One single unbroken shot from a fixed tripod: no cuts, the framing never changes.
Subjects: {{KLAUS}}
Beat 1 [0.0s-2.0s]: Klaus sits motionless, staring at something off to one side, saying nothing.
Beat 2 [2.0s-5.0s]: He turns his eyes to the far end of the table, leans forward slightly and speaks, flat and certain.
Audio:
Beat 2: Klaus says, "You're throwing men overboard in calm seas."
{{V_KLAUS}}
Ambience: quiet air conditioning; nobody moves.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 4G · image-to-video · 16:9 · 6 s · keyframe KF-4C

`Run: python3 flux.py video 4G --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-4C.jpg`

```
Core summary: A chief executive, with a thin smile, insists nobody is being thrown anywhere: they are being invited to explore other opportunities.
Scene: An executive boardroom high above Hamburg harbour. Locked-off camera, one continuous take, no cuts.
Subjects: {{VOSS_2026}}
Beat 1 [0.0s-6.0s]: Voss holds his thin smile and speaks softly and reasonably, one hand on a chair back.
Audio:
Beat 1: Voss says, "Nobody is being thrown anywhere. They're being invited to explore other opportunities."
{{V_VOSS}}
Ambience: quiet air conditioning.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4H · image-to-video · 16:9 · 6 s · keyframes KF-4D-END at start, KF-4D at end

`Run: python3 flux.py video 4H --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-4D-END.jpg draft-2/out/keyframes/KF-4D.jpg`

```
Core summary: A pirate who is a living oil painting tells the board he has made men that same offer before, when they were standing on a plank.
Scene: An executive boardroom. One single unbroken shot from a fixed tripod: no cuts, the framing never changes.
Subjects: {{KLAUS}}
Beat 1 [0.0s-4.5s]: Klaus speaks slowly and plainly, holding the chief executive's eye.
Beat 2 [4.5s-6.0s]: He sits back and folds his hands. Nobody breathes.
Audio:
Beat 1: Klaus says, "I have made men that offer. They were standing on a plank."
Beat 2: total silence.
{{V_KLAUS}}
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 4E · image-to-video · 16:9 · 6 s · keyframe KF-4E

**KF-4E · edit of KF-4M**

`Run: python3 flux.py image KF-4E --images draft-2/out/keyframes/KF-4M.jpg`

```
Image 1 is the board meeting. Reframe it as a medium shot of the young man with slick dark hair in the slim grey suit, rising from his chair at the far end of the table with a very pleased grin, white sneakers visible under the table. Keep his face, hair, suit and the light exactly as in image 1.
```

`Run: python3 flux.py video 4E --mode i2v --aspect 16:9 --duration 6 --keyframes draft-2/out/keyframes/KF-4E.jpg`

```
Core summary: The chief executive introduces his young new head of strategy, who stands up beaming and promises to disrupt the ocean.
Scene: An executive boardroom. Locked-off camera, one continuous take, no cuts.
Subjects: {{FELIX_2026}}
Beat 1 [0.0s-3.0s]: Felix rises from his chair, grinning, buttoning his jacket, while an off-screen voice introduces him.
Beat 2 [3.0s-6.0s]: He spreads his hands and speaks to the room.
Audio:
Beat 1: an off-screen man's voice, soft and smooth like a chairman at a press conference, says exactly once, "And steering us through this transformation: Felix, our new Head of Maritime Strategy."
Beat 2: Felix says, "Super excited to disrupt the ocean."
{{V_FELIX}}
Ambience: a few polite claps.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4F · image-to-video · 16:9 · 7 s · keyframes KF-4F at start, KF-4F-END at end

**KF-4F · edit of KF-4M**

`Run: python3 flux.py image KF-4F --images draft-2/out/keyframes/KF-4M.jpg`

```
Image 1 is the board meeting. Reframe it as a close two-shot of the painted man and the woman beside him at the near end of the table, both looking down the table toward the far end; she leans slightly toward him. Keep both their faces and clothes exactly as in image 1. The painted man stays an Old Master oil painting exactly as in image 1; the woman and the room stay a real photograph.
```

**KF-4F-END · edit of KF-4F**

`Run: python3 flux.py image KF-4F-END --images draft-2/out/keyframes/KF-4F.jpg`

```
Image 1 is the two-shot. Change only the painted man: his chin has dropped in a slow, knowing nod. Keep everything else exactly as in image 1.
```

`Run: python3 flux.py video 4F --mode i2v --aspect 16:9 --duration 7 --keyframes draft-2/out/keyframes/KF-4F.jpg draft-2/out/keyframes/KF-4F-END.jpg`

```
Core summary: At the end of the boardroom table, a pirate who is a living oil painting quietly asks his accountant colleague whether the new head of strategy has ever commanded a ship, and her answer explains everything.
Scene: An executive boardroom. One single unbroken shot from a fixed tripod: no cuts, the framing never changes.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Beat 1 [0.0s-2.5s]: Klaus leans toward Anna and speaks low, eyes still on the far end of the table.
Beat 2 [2.5s-4.5s]: Anna answers without turning her head.
Beat 3 [4.5s-7.0s]: Klaus nods slowly and speaks.
Audio:
Beat 1: Klaus says quietly, "Has he ever commanded a ship?"
Beat 2: Anna says, "His father's on the board."
Beat 3: Klaus says, "Ah. A monarchy."
{{V_KLAUS}} {{V_ANNA}}
Ambience: quiet air conditioning, distant polite applause.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Scene 5 — The list · 16:9 with one 21:9 insert

Draft 1's 5B (the finger on ANNA WEBER) and T2 (the names becoming gold) are reused. Draft 1's 5A picture is the base, but its line has changed, so 5A-1, 5A-2 and 5D are new clips, built as edits of draft 1's KF-5A.

### 5A-1 · image-to-video · 16:9 · 6 s · keyframes draft-1 KF-5A at start, KF-5A-P2 at end

**KF-5A-P2 · edit of draft-1 KF-5A**

`Run: python3 flux.py image KF-5A-P2 --images draft-1/out/keyframes/KF-5A.jpg`

```
Image 1 is the night office. Change two things: the woman now lays a second printed page on top of the first in the pool of lantern light, and the painted man has stopped typing and looks down at the pages. Keep both their faces and clothes, the painted man's Old Master oil-painting rendering, the dark office and the light exactly as in image 1.
```

`Run: python3 flux.py video 5A-1 --mode i2v --aspect 16:9 --duration 6 --keyframes draft-1/out/keyframes/KF-5A.jpg draft-2/out/keyframes/KF-5A-P2.jpg`

```
Core summary: In a dark office at night, an accountant lays the executive bonus figures in front of her painted pirate colleague.
Scene: An empty open-plan office at night, lit only by a brass ship's lantern on one desk. One single unbroken shot from a fixed tripod: no cuts.
Subjects: {{KLAUS}} Standing beside his desk: {{ANNA_2026}}
Beat 1 [0.0s-3.5s]: Anna places a printed page in the lantern light and speaks, flat and precise.
Beat 2 [3.5s-6.0s]: She lays a second page on top of it. Klaus stops typing and looks down.
Audio:
Beat 1: paper on the desk. Anna says, "The executive bonus pool. Forty million."
Beat 2: a second page sliding onto the first.
{{V_ANNA}}
Ambience: a dark office at night, a distant hum, the faint hiss of the lantern.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 5A-2 · image-to-video · 16:9 · 7 s · keyframes KF-5A-P2 at start, KF-5A-FINGER at end

**KF-5A-FINGER · edit of KF-5A-P2**

`Run: python3 flux.py image KF-5A-FINGER --images draft-2/out/keyframes/KF-5A-P2.jpg`

```
Image 1 is the night office. Change two things: the painted man's forefinger now rests at the top of the second page; the woman stands beside the desk with her arms folded, looking at him. Keep both their faces and clothes, the painted man's Old Master oil-painting rendering, the office and the light exactly as in image 1.
```

`Run: python3 flux.py video 5A-2 --mode i2v --aspect 16:9 --duration 7 --keyframes draft-2/out/keyframes/KF-5A-P2.jpg draft-2/out/keyframes/KF-5A-FINGER.jpg`

```
Core summary: The accountant explains that eleven salaries are being cut to pay for the bonuses, and that it doesn't even cover the cost.
Scene: An empty open-plan office at night, lit only by a brass ship's lantern. One single unbroken shot from a fixed tripod: no cuts.
Subjects: {{KLAUS}} Standing beside his desk: {{ANNA_2026}}
Beat 1 [0.0s-6.0s]: Anna speaks, flat and tired, tapping the second page once. Klaus reads it.
Beat 2 [6.0s-7.0s]: She folds her arms. Klaus puts his forefinger at the top of the page.
Audio:
Beat 1: Anna says, "And the eleven salaries that pay for it. It doesn't even cover the cost. It just looks decisive."
{{V_ANNA}}
Ambience: a dark office at night, the faint hiss of the lantern.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 5D · image-to-video · 16:9 · 5 s · keyframes KF-5D at start, KF-5D-END at end

After draft 1's 5B insert (the finger reaching ANNA WEBER).

**KF-5D · edit of KF-5A-FINGER**

`Run: python3 flux.py image KF-5D --images draft-2/out/keyframes/KF-5A-FINGER.jpg`

```
Image 1 is the night office. Reframe it as a close two-shot in the lantern light: the painted man, seated, looks up at the woman; she looks down at him, arms folded, deadpan. Keep both their faces and clothes, the painted man's Old Master oil-painting rendering and the warm lantern light exactly as in image 1.
```

**KF-5D-END · edit of KF-5D**

`Run: python3 flux.py image KF-5D-END --images draft-2/out/keyframes/KF-5D.jpg`

```
Image 1 is the two-shot. Change only the woman's face: the corner of her mouth lifts in the smallest almost-smile. The painted man stays exactly as he is, unsmiling. Keep everything else exactly as in image 1.
```

`Run: python3 flux.py video 5D --mode i2v --aspect 16:9 --duration 5 --keyframes draft-2/out/keyframes/KF-5D.jpg draft-2/out/keyframes/KF-5D-END.jpg`

```
Core summary: The pirate tells the accountant her own name is on the list; she replies that she formatted it.
Scene: A dark office at night, lantern light. One single unbroken shot from a fixed tripod: no cuts.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Beat 1 [0.0s-2.0s]: Klaus looks up at Anna and speaks.
Beat 2 [2.0s-3.5s]: Anna answers, deadpan.
Beat 3 [3.5s-5.0s]: She almost smiles. He doesn't.
Audio:
Beat 1: Klaus says, "You are on it."
Beat 2: Anna says, "I formatted it."
{{V_KLAUS}} {{V_ANNA}}
Ambience: the faint hiss of the lantern.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 5C · image-to-video · 21:9 · 5 s · keyframes KF-5C at start, KF-5C-END at end

Retake from draft 1's audit. It's built from draft 1's KF-T2-END, so the hand matches the end of T2, and it adds the founding chest from P-BOARD-CASE. The voice-over is added in the edit, so the clip has effects only.

**KF-5C · edit of draft-1 KF-T2-END · image 2 = P-BOARD-CASE**

`Run: python3 flux.py image KF-5C --aspect 21:9 --images draft-1/out/keyframes/KF-T2-END.jpg cast/plates/P-BOARD-CASE.jpg`

```
Image 1 is the captain's table, painted. Image 2 shows an iron-bound medieval oak chest in a display case. Add that same chest from image 2, now standing open on the table at the left of the frame, out of its case, lid thrown back, heaped with gold coins, painted in exactly the same Old Master style as image 1. Keep the weathered painted hand, the oxblood sleeve, the coins, the candles and the cabin exactly as in image 1. {{LOOK_1400}}
```

**KF-5C-END · edit of KF-5C**

`Run: python3 flux.py image KF-5C-END --images draft-2/out/keyframes/KF-5C.jpg`

```
Image 1 is the captain's table. Change only the hands: the man's weathered right hand now presses a single gold coin into the small open palm of a ship's boy, whose hand enters from the right, in the centre of the frame. Keep the chest, the piles of coins, the candles and the painted style exactly as in image 1. No faces.
```

`Run: python3 flux.py video 5C --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-5C.jpg draft-2/out/keyframes/KF-5C-END.jpg`

```
Core summary: A captain shares out gold from an iron-bound chest in exactly equal piles and presses a coin into a ship's boy's hand.
Scene: The candlelit captain's quarters of a medieval cog at night, 1400. Hands only, no faces. One continuous take.
Beat 1 [0.0s-1.5s]: Close shot. A man's weathered hands in oxblood wool sleeves slide coins from the open chest into equal piles.
Beat 2 [1.5s-2.5s]: A ship's boy's small open palm enters from the lower right and rests in the centre of the frame, waiting.
Beat 3 [2.5s-5.0s]: The man's right hand presses one coin into the boy's palm and holds it there.
Audio:
Effects throughout: coins clinking on wood, a candle flame fluttering, timber creaking. No voices.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

## Scene 6 — The bargain · 21:9 in 1400, 16:9 in the HR office

6A, 6B and 6C are reused from draft 1, and their lines match v7. 6D is retaken, because draft 1's HR room came out painted.

### 6D · image-to-video · 16:9 · 8 s · keyframes KF-6D-1 at start, KF-6D-2 at end

**KF-6D-1-BASE · 16:9 · image 1 = K-02, image 2 = P-HR · two-step**

`Run: python3 flux.py image KF-6D-1-BASE --aspect 16:9 --images cast/characters/K-02.jpg cast/plates/P-HR.jpg`

```
Image 1 is Klaus. Image 2 is the setting. A frontal medium shot of Klaus from image 1 seated in the visitor's chair in image 2, in the centre of the frame, looking down at a single printed letter on the desk in front of him. The corridor behind the glass wall is empty. Only Klaus is painted: the walls, the desk, the glass, the chair and the corridor are a real photograph with no paint texture. {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
```

**KF-6D-1 · edit of KF-6D-1-BASE · image 2 = E-2026**

`Run: python3 flux.py image KF-6D-1 --images draft-2/out/keyframes/KF-6D-1-BASE.jpg cast/characters/E-2026.jpg`

```
Image 1 is the HR office with the painted man. Image 2 is a group of eleven office workers. Add the eleven office workers from image 2 standing in a line in the corridor behind the glass wall, small in the frame, holding cardboard boxes and watching. The woman in the mustard cardigan stands first, nearest the glass. Keep the painted man exactly as in image 1, an Old Master oil painting with thick brushstrokes and amber varnish; the new people and the room are fully photographic, with no paint texture. Keep the framing and the room exactly as in image 1.
```

**KF-6D-2 · edit of KF-6D-1**

`Run: python3 flux.py image KF-6D-2 --images draft-2/out/keyframes/KF-6D-1.jpg`

```
Image 1 is the seated shot. Change only the man in the chair and the letter: he now leans forward with his right hand flat on the letter, pushing it across the desk toward the camera, and looks straight into the lens. Keep the room, the camera position, his face and clothes, and the people behind the glass exactly as in image 1.
```

`Run: python3 flux.py video 6D --mode i2v --aspect 16:9 --duration 8 --keyframes draft-2/out/keyframes/KF-6D-1.jpg draft-2/out/keyframes/KF-6D-2.jpg`

```
Core summary: A pirate reads an exit offer, asks about his crew, gets no answer, looks back at them through the glass and pushes the letter back.
Scene: A small human resources office with a glass wall onto a corridor. One continuous frontal take, no cuts.
Subjects: {{KLAUS}} Behind the glass: {{ELEVEN_2026}}
Beat 1 [0.0s-2.0s]: Frontal medium shot, locked off. Klaus looks down at the letter.
Beat 2 [2.0s-3.5s]: He raises his eyes to the camera and speaks quietly.
Beat 3 [3.5s-5.0s]: Silence. Nobody answers. He does not move.
Beat 4 [5.0s-6.5s]: He turns his head and looks over his shoulder through the glass at the woman in the mustard cardigan.
Beat 5 [6.5s-8.0s]: He turns back, leans forward and pushes the letter across the desk toward the camera, unopened.
Audio:
Beat 2: Klaus says, "And my crew?"
Beat 5: paper sliding on a desk.
{{V_KLAUS}}
Ambience: soft air conditioning, a clock ticking.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Scene 7 — The plan · 21:9, shown at 16:9 until the offsite line

Draft 1's KF-7A is the start frame. It's shown cropped to 16:9, and the edit opens it to 21:9 on "We crash the executive offsite meeting". The four lines are split into two clips, keeping to no more than three lines per clip.

### 7A · image-to-video · 21:9 · 5 s · keyframes draft-1 KF-7A at start, KF-7A-END at end

**KF-7A-END · edit of draft-1 KF-7A**

`Run: python3 flux.py image KF-7A-END --images draft-1/out/keyframes/KF-7A.jpg`

```
Image 1 is the break room at night. Change only the painted man: he has turned from the whiteboard to face the woman in the mustard cardigan beside him. Keep his Old Master oil-painting rendering, everyone else, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py video 7A --mode i2v --aspect 21:9 --duration 5 --keyframes draft-1/out/keyframes/KF-7A.jpg draft-2/out/keyframes/KF-7A-END.jpg`

```
Core summary: In a break room at night, the accountant suggests a mutiny; the painted pirate turns from the org chart and says mutinies get you hanged.
Scene: A dim corporate break room at night. One single unbroken take, steady camera: no cuts, no new angles.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}} Around them: {{ELEVEN_2026}} holding coffee.
Beat 1 [0.0s-2.0s]: Klaus studies the org chart. Anna speaks, dry.
Beat 2 [2.0s-5.0s]: Klaus turns from the whiteboard to face her and answers flatly.
Audio:
Beat 1: Anna says, "So. A mutiny."
Beat 2: Klaus says, "No. Mutinies get you hanged."
{{V_KLAUS}} {{V_ANNA}}
Ambience: a coffee machine gurgling, a refrigerator humming.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 7B · image-to-video · 21:9 · 6 s · keyframes KF-7A-END at start, KF-7B-END at end

**KF-7B-END · edit of KF-7A-END**

`Run: python3 flux.py image KF-7B-END --images draft-2/out/keyframes/KF-7A-END.jpg`

```
Image 1 is the break room at night. Change two things: the painted man now faces the whole room, chin up, completely certain; and the eleven office workers have all looked up from their coffee at him. Keep his Old Master oil-painting rendering, every face, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py video 7B --mode i2v --aspect 21:9 --duration 6 --keyframes draft-2/out/keyframes/KF-7A-END.jpg draft-2/out/keyframes/KF-7B-END.jpg`

```
Core summary: Asked what then, the painted pirate turns to his eleven colleagues and announces they will crash the executive offsite meeting.
Scene: A dim corporate break room at night. One single unbroken take, steady camera: no cuts, no new angles.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}} Around them: {{ELEVEN_2026}} holding coffee.
Beat 1 [0.0s-1.5s]: Anna speaks, flat.
Beat 2 [1.5s-6.0s]: Klaus turns to face the whole room and speaks with calm certainty. One by one, the others look up from their coffee.
Audio:
Beat 1: Anna says, "Then what?"
Beat 2: Klaus says, "We crash the executive offsite meeting."
{{V_KLAUS}} {{V_ANNA}}
Ambience: a refrigerator humming; mugs set down.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Scene 8 — The offsite · 21:9

Scene 8 is photographic, apart from Klaus and the paint in 8F. The eleven wear the E-CATER whites and Klaus wears K-STEWARD. On the sun deck, KF-8B is the master, and 8D, 8E, 8G and 8H are edits of it. The master's caterer is the older accountant with the grey moustache, so the master holds no woman's face, and Klaus can be added to it in one step.

**Scene 8 keyframes, done 8 Dec:** 15 keyframes plus 5 rerolls, $2.94. Rejected takes are in `draft-2/out/takes/`. KF-8A took three tries: the paint leaked over the frame, then Klaus was duplicated. Rerolls also fixed Voss's glasses (8G), the flag behind Klaus (8H) and a second duplicated Klaus (8A-END). KF-8F-END painted the whole frame in warm amber rather than just the wake. It's kept, because the video spreads it gradually.

### 8A · image-to-video · 21:9 · 6 s · keyframes KF-8A at start, KF-8A-END at end

**KF-8A-BASE · 21:9 · image 1 = P-YACHT, image 2 = E-CATER**

Step 1 of the two-step build: the eleven without Klaus.

`Run: python3 flux.py image KF-8A-BASE --aspect 21:9 --images cast/plates/P-YACHT.jpg cast/characters/E-CATER.jpg`

```
Image 1 is the yacht at the quay. Image 2 is eleven caterers. A wide locked-off shot from the quay in image 1, side-on to the yacht's stern and gangway: the eleven people from image 2, in their white catering jackets and black trousers, file up the gangway in single file, each carrying a silver tray of champagne flutes or canapés at shoulder height. The first ones are already stepping onto the stern deck; the last is still on the quay at the foot of the gangway, and there is room behind the last one for one more person. Keep the yacht, its name "SYNERGY", the quay and the warehouses exactly as in image 1, and keep every face as in image 2. Real photograph, anamorphic widescreen, bright overcast morning.
```

**KF-8A · edit of KF-8A-BASE · image 2 = K-STEWARD**

Take 1 painted the whole frame amber. Take 2 says that only Klaus is painted, and that the rest stays exactly as photographed. Take 2 came out photographic, but with two Klauses. Take 3 asks for exactly one new person.

`Run: python3 flux.py image KF-8A --images draft-2/out/keyframes/KF-8A-BASE.jpg cast/characters/K-STEWARD.jpg`

```
Image 1 is the caterers boarding the yacht. Image 2 is Klaus, painted. Add exactly one new person, Klaus from image 2, and change none of the eleven caterers: there is only one Klaus in the picture. He is last in the line, on the quay at the foot of the gangway, carrying a silver tray like the others, in his too-small white steward's jacket over his long oxblood coat. He stays an Old Master oil painting exactly as in image 2, with thick brushstrokes, amber varnish and craquelure. Only Klaus is painted: the sky, the water, the warehouses, the cranes, the yacht, the quay and the eleven caterers stay a real, cool, grey-daylight photograph with exactly the colours of image 1, with no paint texture, no amber tint and no varnish anywhere except on Klaus. Keep the framing, the yacht, the gangway and the eleven caterers exactly as in image 1.
```

**KF-8A-END · edit of KF-8A**

Take 1 added a second Klaus and turned the yacht around. Take 2 says he moves off the quay, and that there is exactly one of him.

`Run: python3 flux.py image KF-8A-END --images draft-2/out/keyframes/KF-8A.jpg`

```
Image 1 is the caterers boarding the yacht. The one painted man in the steward's jacket has walked from the quay onto the gangway: he is no longer standing on the quay, which is now empty, and he is halfway up the gangway with his tray, the last person in the line. The caterers ahead of him have each moved a few steps further onto the stern deck. There is exactly one painted man in the picture. He stays an Old Master oil painting exactly as in image 1; everything else stays a real, cool, grey-daylight photograph with no paint texture. Keep the camera position, the framing, the yacht's angle and position, the quay and the light exactly as in image 1.
```

`Run: python3 flux.py video 8A --mode i2v --aspect 21:9 --duration 6 --keyframes draft-2/out/keyframes/KF-8A.jpg draft-2/out/keyframes/KF-8A-END.jpg`

```
Core summary: Eleven caterers in white jackets file up the gangway of a corporate yacht with silver trays, and last in line, a pirate who is a living oil painting follows them in a steward's jacket.
Scene: A stone quay in Hamburg harbour on an overcast morning, beside the white motor yacht SYNERGY. One single unbroken shot from a fixed camera: no cuts, the framing never changes. The yacht stays moored alongside the quay and never moves or turns. The caterers stay in single file, evenly spaced, the whole time.
Subjects: {{ELEVEN_2026}} They wear white catering jackets and carry silver trays. Last in line: {{KLAUS}} He wears a small white steward's jacket over his coat.
Beat 1 [0.0s-3.0s]: The caterers walk briskly up the gangway in single file, trays level, eyes front.
Beat 2 [3.0s-6.0s]: Klaus follows them up the gangway, tray held high and perfectly level, completely composed.
Audio:
Beat 1: footsteps ringing on the aluminium gangway, glasses chiming on the trays.
Beat 2: heavy boots on the gangway, gulls.
Ambience: harbour water lapping the quay, a distant ship's horn.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 8B · image-to-video · 21:9 · 5 s · keyframe KF-8B

**KF-8B · 21:9 · sun deck master · image 1 = P-SUNDECK, image 2 = V-QZIP, image 3 = F-2026, image 4 = E-CATER**

`Run: python3 flux.py image KF-8B --aspect 21:9 --images cast/plates/P-SUNDECK.jpg cast/characters/V-QZIP.jpg cast/characters/F-2026.jpg cast/characters/E-CATER.jpg`

```
Image 1 is the yacht's sun deck. Image 2 is Voss. Image 3 is Felix. Image 4 is the caterers. A medium-wide shot of the sun deck in image 1 at sea, the Hamburg harbour cranes falling away behind. Voss from image 2, in his navy quarter-zip, stands at the stern rail holding a glass of champagne, smiling at nobody. Felix from image 3, in his slim grey suit and white sneakers, lounges on the white sofa with his phone. Beside the bar stands the older caterer with the grey moustache from image 4, in his white jacket, holding a silver tray of flutes. The navy flag with the white wave emblem flies from the flagpole. Keep every face as in images 2, 3 and 4. Real photograph, anamorphic widescreen, bright overcast daylight.
```

`Run: python3 flux.py video 8B --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-8B.jpg`

```
Core summary: On the sun deck of a corporate yacht leaving Hamburg harbour, the chief executive raises a glass of champagne to nobody in particular.
Scene: The sun deck of the yacht SYNERGY, heading out to sea, the harbour cranes receding. Locked-off camera, one continuous take, no cuts.
Subjects: {{VOSS_2026}} He wears a navy quarter-zip instead of the suit. On the sofa: {{FELIX_2026}} By the bar: a caterer in a white jacket with a tray.
Beat 1 [0.0s-2.5s]: Voss gazes out at the sea, pleased with himself.
Beat 2 [2.5s-5.0s]: He raises his champagne glass toward the horizon in a small toast to nobody. Felix doesn't look up from his phone.
Audio:
Beat 1: wind over the deck, the engine's deep hum.
Beat 2: a faint clink of glass on the caterer's tray.
Ambience: waves rushing along the hull, gulls.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage, bright overcast daylight.
{{NO_SUBS}}
```

### 8C-1 · image-to-video · 21:9 · 5 s · keyframes KF-8C-1 at start, KF-8C-1-END at end

Replaces 8C-TEST. It's closer, and the windscreen and wipers fill the top of the frame.

**KF-8C-1 · 21:9 · image 1 = K-STEWARD, image 2 = P-BRIDGE**

`Run: python3 flux.py image KF-8C-1 --aspect 21:9 --images cast/characters/K-STEWARD.jpg cast/plates/P-BRIDGE.jpg`

```
Image 1 is Klaus, painted. Image 2 is the yacht's helm. A locked-off medium shot from just behind and beside Klaus's right shoulder at the helm in image 2: Klaus from image 1, in his too-small white steward's jacket over his oxblood coat, glares down at the big touchscreen, his right index finger jabbing at it. The raked windscreen and its two wipers, at rest, fill the top half of the frame, with the grey sea beyond. Klaus stays an Old Master oil painting exactly as in image 1, with thick brushstrokes, amber varnish and craquelure on his face, hands and clothes; everything else is a real photograph. Anamorphic widescreen, daylight.
```

**KF-8C-1-END · edit of KF-8C-1**

`Run: python3 flux.py image KF-8C-1-END --images draft-2/out/keyframes/KF-8C-1.jpg`

```
Image 1 is Klaus at the helm. Change two things: both windscreen wipers are now swung up across the middle of the glass, mid-sweep; and Klaus has straightened up, finger withdrawn, staring at the wipers with deep offence. He stays an Old Master oil painting exactly as in image 1. Keep the framing, the helm, the screen, the windscreen and the light exactly as in image 1.
```

`Run: python3 flux.py video 8C-1 --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-8C-1.jpg draft-2/out/keyframes/KF-8C-1-END.jpg`

```
Core summary: A pirate who is a living oil painting jabs a yacht's touchscreen to take the helm, and the windscreen wipers come on instead.
Scene: The helm of a modern yacht at sea, daylight. One single unbroken shot from a fixed camera: no cuts, the framing never changes.
Subjects: {{KLAUS}} He wears a small white steward's jacket over his coat.
Beat 1 [0.0s-1.5s]: Klaus jabs the touchscreen hard with one finger, twice, like hammering a stubborn latch.
Beat 2 [1.5s-5.0s]: Both windscreen wipers start sweeping back and forth at full speed across the dry glass. Klaus straightens up and stares at them, deeply offended.
Audio:
Beat 1: two hard taps on glass, a cheerful electronic chime.
Beat 2: wipers squeaking fast on dry glass.
Ambience: deep engine hum, wind.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 8C-2 · image-to-video · 21:9 · 5 s · keyframe KF-8C-2

**KF-8C-2 · edit of KF-8C-1 · image 2 = E-CATER**

The insert: the IT administrator's hand taps Autopilot.

`Run: python3 flux.py image KF-8C-2 --images draft-2/out/keyframes/KF-8C-1.jpg cast/characters/E-CATER.jpg`

```
Image 1 is the yacht's helm. Image 2 is the caterers. Reframe image 1 as a close-up insert of the touchscreen alone: the navigation chart, and in its lower corner one large clear on-screen button reading "AUTOPILOT". Entering from the right edge of the frame, a man's hand in the white sleeve of a catering jacket, the tall long-haired man from image 2, reaches toward the button, one finger extended. Keep the screen, the console and the light as in image 1. Real photograph.
```

`Run: python3 flux.py video 8C-2 --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-8C-2.jpg`

```
Core summary: A hand calmly taps the autopilot button on a yacht's touchscreen.
Scene: Close-up of a yacht's touchscreen console, daylight. Locked-off camera, one continuous take, no cuts.
Beat 1 [0.0s-2.0s]: A hand in a white catering sleeve reaches in and taps the "AUTOPILOT" button once.
Beat 2 [2.0s-5.0s]: The button lights up green. The hand withdraws. Outside the frame, the wipers stop.
Audio:
Beat 1: one soft tap, a pleasant chime.
Beat 2: the squeak of the wipers stops; the engine note rises smoothly.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage, shallow depth of field.
{{NO_SUBS}}
```

### 8D · image-to-video · 21:9 · 6 s · keyframes KF-8D at start, KF-8D-END at end

**KF-8D · edit of KF-8B**

`Run: python3 flux.py image KF-8D --images draft-2/out/keyframes/KF-8B.jpg`

```
Image 1 is the sun deck. Reframe it as a low-angle medium shot toward the stern flagpole: the caterer with the grey moustache stands at the foot of the flagpole hauling on the halyard, lowering the navy flag with the white wave emblem. In the foreground, Voss watches with his champagne glass, smiling. Keep Voss's and the caterer's faces and clothes, the yacht and the light exactly as in image 1.
```

**KF-8D-END · edit of KF-8D**

`Run: python3 flux.py image KF-8D-END --images draft-2/out/keyframes/KF-8D.jpg`

```
Image 1 is the flag being lowered. Change two things: at the top of the flagpole now flies a black flag with a simple white skull, snapping in the wind, and the navy flag lies folded over the caterer's arm; and Voss has tucked his glass under one arm and is applauding politely, delighted. Keep the framing, the faces, the yacht and the light exactly as in image 1.
```

`Run: python3 flux.py video 8D --mode i2v --aspect 21:9 --duration 6 --keyframes draft-2/out/keyframes/KF-8D.jpg draft-2/out/keyframes/KF-8D-END.jpg`

```
Core summary: A caterer swaps the corporate flag on a yacht for a black pirate flag, and the chief executive applauds it.
Scene: The sun deck of the yacht SYNERGY at sea, daylight. One continuous take from a fixed low angle, no cuts.
Subjects: {{VOSS_2026}} He wears a navy quarter-zip instead of the suit. At the flagpole: an older caterer in a white jacket with a grey moustache.
Beat 1 [0.0s-2.5s]: The caterer hauls down the navy corporate flag hand over hand.
Beat 2 [2.5s-4.5s]: He runs a black flag with a white skull up the pole; it snaps open in the wind.
Beat 3 [4.5s-6.0s]: Voss sets his glass down on the rail beside him, applauds politely and speaks, delighted.
Audio:
Beat 1-2: the halyard rattling against the pole, flag cloth cracking in the wind.
Beat 3: polite clapping. Voss says, "Love the new branding."
{{V_VOSS}}
Ambience: wind, engine hum, waves.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage, bright overcast daylight.
{{NO_SUBS}}
```

### 8E · image-to-video · 21:9 · 5 s · keyframe KF-8E

**KF-8E · edit of KF-8B**

`Run: python3 flux.py image KF-8E --images draft-2/out/keyframes/KF-8B.jpg`

```
Image 1 is the sun deck. Reframe it as a medium two-shot by the bar: Felix, delighted, has sat up on the sofa and turns to the caterer with the grey moustache, who offers him the silver tray of flutes. Keep Felix's and the caterer's faces and clothes, the deck and the light exactly as in image 1.
```

`Run: python3 flux.py video 8E --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-8E.jpg`

```
Core summary: A young executive on a yacht, thrilled, asks a caterer whether this is the team-building.
Scene: The sun deck of a yacht at sea, daylight. Locked-off camera, one continuous take, no cuts.
Subjects: {{FELIX_2026}} Beside him: an older caterer in a white jacket with a grey moustache, holding a tray of champagne flutes.
Beat 1 [0.0s-1.5s]: Felix takes a flute from the tray.
Beat 2 [1.5s-3.5s]: He leans toward the caterer and speaks, eyes bright.
Beat 3 [3.5s-5.0s]: The caterer says nothing and gives one slow nod.
Audio:
Beat 2: Felix says, "Is this the team-building?"
{{V_FELIX}}
Ambience: wind, engine hum, waves.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage, bright overcast daylight.
{{NO_SUBS}}
```

### 8F · image-to-video · 21:9 · 6 s · keyframes KF-8F at start, KF-8F-END at end

The hero shot. It repeats 8F-TEST, which passed in phase A, built from P-YACHT. The yacht heads out of the harbour toward the camera, and the paint keeps the sea's colours.

**KF-8F · 21:9 · image 1 = P-YACHT**

`Run: python3 flux.py image KF-8F --aspect 21:9 --images cast/plates/P-YACHT.jpg`

```
Image 1 is the yacht SYNERGY. A high aerial drone shot looking back toward Hamburg harbour: this same white yacht speeds out of the harbour mouth toward the camera across the grey-green Elbe, a long wide white wake fanning out behind it toward the cranes and red-brick warehouses on the horizon. A black flag flies at its stern. Real photograph, anamorphic widescreen, fine film grain, bright overcast day.
```

**KF-8F-END · edit of KF-8F**

Both pass 1 videos sailed the cog in from the left edge, because take 1 of this keyframe (`KF-8F-END.jpg`) parked it far out at the left, and they turned the whole frame amber because that keyframe did. Take 2 (pass 2, saved as `KF-8F-END.2.jpg`) puts the cog right in the wake behind the stern, streaming water as if it has just surfaced, and keeps the sky, quays and warehouses photographic.

`Run: python3 flux.py image KF-8F-END --images draft-2/out/keyframes/KF-8F.jpg`

```
Image 1 is the aerial yacht shot. Change two things and nothing else. First, only the wake and a narrow band of water on each side of it have become an Old Master oil painting: thick visible brushstrokes, varnish and craquelure, keeping the sea's own cool greys, greens and blues and the white of the foam, with no amber or brown tint. The yacht, the water ahead of it, the quays, the red-brick warehouses, the cranes and the sky stay a real, cool, overcast photograph with exactly the colours of image 1. Second, a single-masted medieval cog with one square sail, painted in the same Old Master style, rides in the painted wake just behind the yacht and slightly to its left, close enough that the wake breaks against its bow, white painted spray and water streaming off its hull as if it has just risen out of the sea. Keep the camera angle, the yacht, its position and the harbour on the horizon exactly as in image 1.
```

`Run: python3 flux.py video 8F --mode i2v --aspect 21:9 --duration 6 --keyframes draft-2/out/keyframes/KF-8F.jpg draft-2/out/keyframes/KF-8F-END.2.jpg`

Pass 2 prompt: beat 2 keeps the paint to the wake, and beat 3 says where the cog comes from and that it never enters from an edge.

```
Core summary: A corporate yacht races out of Hamburg harbour, and its wake turns into a living oil painting from which a medieval ship rises to sail alongside it.
Scene: The mouth of Hamburg harbour, overcast day. One continuous aerial shot, no cuts; the drone keeps pace ahead of the yacht.
Beat 1 [0.0s-2.0s]: High aerial tracking shot. The white yacht speeds toward camera, its photographic wake fanning out behind it.
Beat 2 [2.0s-4.0s]: The wake turns into oil paint stroke by stroke, spreading outward from the yacht's stern like wet paint soaking through canvas. The water keeps its greys, greens and blues and gains brushstrokes and varnish. Only the wake is painted: the sky, the quays and the warehouses stay a real photograph.
Beat 3 [4.0s-6.0s]: In the painted wake directly behind the yacht, a painted medieval cog with one square sail rises up from beneath the surface, water pouring off its hull, and surges forward until it sails just behind the yacht's left side. It rises out of the wake; it never enters from the edge of the frame.
Audio:
Beat 1: a powerful engine, hull slapping waves, wind.
Beat 2: the wind deepens; the hiss of foam softens.
Beat 3: water pouring off timber, canvas snapping taut, creaking rope.
{{NO_MUSIC}}
Style: Real aerial footage for the yacht and the water ahead of it; {{LOOK_1400}} for everything the paint touches.
{{NO_SUBS}}
```

### 8G · image-to-video · 21:9 · 5 s · keyframe KF-8G

**KF-8G · edit of KF-8B**

Take 1 gave Voss thick dark glasses. Take 2 asks for the rimless glasses.

`Run: python3 flux.py image KF-8G --images draft-2/out/keyframes/KF-8B.jpg`

```
Image 1 is the sun deck. Reframe it as a medium close-up of Voss at the stern rail, glass still raised, his smile just beginning to fade, the sea and the receding harbour behind him. He wears thin rimless glasses, barely visible, never thick or dark frames. Keep his face, quarter-zip and the light exactly as in image 1.
```

`Run: python3 flux.py video 8G --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-8G.jpg`

```
Core summary: The chief executive on a yacht finally realises what is happening.
Scene: The stern rail of a yacht at sea, daylight. Locked-off camera, one continuous take, no cuts.
Subjects: {{VOSS_2026}} He wears a navy quarter-zip instead of the suit.
Beat 1 [0.0s-2.0s]: Voss slowly lowers his champagne glass; the smile drains from his face.
Beat 2 [2.0s-5.0s]: He speaks quietly, as if noticing a typo.
Audio:
Beat 2: Voss says, "Wait. This is piracy."
{{V_VOSS}}
Ambience: wind, waves, engine hum.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage, bright overcast daylight.
{{NO_SUBS}}
```

### 8H · image-to-video · 21:9 · 5 s · keyframes KF-8H at start, KF-8H-END at end

**KF-8H · edit of KF-8B · image 2 = K-STEWARD**

Take 1 kept the navy flag. Take 2 names the swap.

`Run: python3 flux.py image KF-8H --images draft-2/out/keyframes/KF-8B.jpg cast/characters/K-STEWARD.jpg`

```
Image 1 is the sun deck. Image 2 is Klaus, painted. Reframe image 1 as the reverse angle: a medium close-up of Klaus from image 2 standing by the bar on this deck, in his too-small white steward's jacket over his oxblood coat, a silver tray under his arm, looking straight ahead at someone just off camera, face calm and closed. Behind him, the navy corporate flag is gone: the flagpole now flies a black flag with a simple white skull, snapping in the wind against the sea. He stays an Old Master oil painting exactly as in image 2, with thick brushstrokes, amber varnish and craquelure; the deck, the sea and the sky stay a real photograph as in image 1.
```

**KF-8H-END · edit of KF-8H**

`Run: python3 flux.py image KF-8H-END --images draft-2/out/keyframes/KF-8H.jpg`

```
Image 1 is Klaus on the deck. Change only his expression: a slow, satisfied smile through his beard. He stays an Old Master oil painting exactly as in image 1. Keep the framing, his pose, the tray, the flag, the deck and the light exactly as in image 1.
```

`Run: python3 flux.py video 8H --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-8H.jpg draft-2/out/keyframes/KF-8H-END.jpg`

```
Core summary: A pirate who is a living oil painting, dressed as a steward, smiles and agrees with the chief executive for the first time.
Scene: The sun deck of a yacht at sea under a black flag, daylight. Locked-off camera, one continuous take, no cuts.
Subjects: {{KLAUS}} He wears a small white steward's jacket over his coat.
Beat 1 [0.0s-2.0s]: Klaus holds still, looking at someone just off camera. Then a slow smile spreads through his beard.
Beat 2 [2.0s-5.0s]: He speaks, low and satisfied.
Audio:
Beat 1: wind; the black flag cracking overhead.
Beat 2: Klaus says, "Finally. Something we agree on."
{{V_KLAUS}}
Ambience: waves, engine hum.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Scene 9 — The invoice · 21:9

The salon master is built in three steps: the board, then Klaus, then Anna in catering whites. Every other angle is an edit of it. The invoice number is added in the edit over KF-INS-9.

**KF-9A-BASE · 21:9 · image 1 = P-SALON, image 2 = V-QZIP, image 3 = F-2026**

`Run: python3 flux.py image KF-9A-BASE --aspect 21:9 --images cast/plates/P-SALON.jpg cast/characters/V-QZIP.jpg cast/characters/F-2026.jpg`

```
Image 1 is the yacht's salon. Image 2 is Voss. Image 3 is Felix. A wide locked-off shot of the salon in image 1: the company board sits in a tidy row on the long white sofa, knees together, like schoolboys waiting outside the headmaster's office. Voss from image 2, in his navy quarter-zip, sits in the middle; Felix from image 3, in his slim grey suit, sits at the end; between and beside them sit three other silver-haired executives in navy and grey offsite casual wear. In front of them, the glass coffee table. There is a clear empty space standing in front of the table, facing them. Keep Voss's and Felix's faces as in images 2 and 3. Real photograph, anamorphic widescreen, soft daylight from the windows.
```

**KF-9A-K · edit of KF-9A-BASE · image 2 = K-STEWARD**

`Run: python3 flux.py image KF-9A-K --images draft-2/out/keyframes/KF-9A-BASE.jpg cast/characters/K-STEWARD.jpg`

```
Image 1 is the board on the sofa. Image 2 is Klaus, painted. Add exactly one new person, Klaus from image 2, standing in the empty space in front of the glass table, seen in three-quarter view from behind his shoulder, towering over the seated board, in his too-small white steward's jacket over his oxblood coat. He stays an Old Master oil painting exactly as in image 2, with thick brushstrokes, amber varnish and craquelure. Only Klaus is painted: the salon and the board stay a real, cool-daylight photograph exactly as in image 1. Keep the framing and every face exactly as in image 1.
```

**KF-9A · edit of KF-9A-K · image 2 = A-2026**

`Run: python3 flux.py image KF-9A --images draft-2/out/keyframes/KF-9A-K.jpg cast/characters/A-2026.jpg`

```
Image 1 is the salon with the painted man and the board. Image 2 is Anna. Add exactly one new person, Anna from image 2, standing just behind the painted man's left shoulder, now wearing a white catering jacket instead of her cardigan, a folded printout in her hand. She is a real photograph. Keep the painted man an Old Master oil painting exactly as in image 1, and keep the board, the framing and the light exactly as in image 1.
```

### 9A · image-to-video · 21:9 · 5 s · keyframes KF-9A at start, KF-9A-END at end

**KF-9A-END · edit of KF-9A**

`Run: python3 flux.py image KF-9A-END --images draft-2/out/keyframes/KF-9A.jpg`

```
Image 1 is the salon. Change only this: the painted man has leaned forward and slapped a sheet of rough paper flat onto the glass table, his hand still on it. Keep everyone else, the framing, the painted man's rendering and the light exactly as in image 1.
```

`Run: python3 flux.py video 9A --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-9A.jpg draft-2/out/keyframes/KF-9A-END.jpg`

```
Core summary: On the captured yacht, the chief executive asks the painted pirate what he wants; the pirate says his gold and slaps a sheet of paper onto the table.
Scene: The salon of a yacht at sea. One single unbroken shot from a fixed camera: no cuts, the framing never changes.
Subjects: {{KLAUS}} He wears a small white steward's jacket over his coat. Behind him: {{ANNA_2026}} She wears a white catering jacket. On the sofa: {{VOSS_2026}} He wears a navy quarter-zip. Beside him: {{FELIX_2026}}
Beat 1 [0.0s-2.0s]: Voss looks up at Klaus and speaks, polite and nervous.
Beat 2 [2.0s-3.5s]: Klaus answers, flat.
Beat 3 [3.5s-5.0s]: Klaus leans forward and slaps a sheet of paper onto the glass table.
Audio:
Beat 1: Voss says, "What do you want?"
Beat 2: Klaus says, "My gold."
Beat 3: a hard slap of a hand on glass.
{{V_VOSS}} {{V_KLAUS}}
Ambience: the hum of the engine, waves against the hull.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 9B · image-to-video · 21:9 · 6 s · keyframes KF-9B at start, KF-9B-END at end

**KF-9B · edit of KF-9A-END**

`Run: python3 flux.py image KF-9B --images draft-2/out/keyframes/KF-9A-END.jpg`

```
Image 1 is the salon. Reframe it as a medium two-shot from the sofa's side of the table, looking up at the painted man and the woman in the white catering jacket beside him; his hand is flat on the sheet of rough paper on the glass table, and she holds a printed spreadsheet. Keep both their faces and clothes exactly as in image 1. The painted man stays an Old Master oil painting exactly as in image 1; the woman and the salon stay a real photograph.
```

**KF-9B-END · edit of KF-9B**

Take 1 duplicated Anna. Take 2 says there are exactly two people.

`Run: python3 flux.py image KF-9B-END --images draft-2/out/keyframes/KF-9B.jpg`

```
Image 1 is the two-shot. There are exactly two people, the painted man and one woman, and no one else is added. The same woman, standing where she stands in image 1, now leans forward and reaches down to lay her printed spreadsheet over the rough paper on the glass table, her fingertips on it. Keep the painted man, the framing and the salon exactly as in image 1.
```

`Run: python3 flux.py video 9B --mode i2v --aspect 21:9 --duration 6 --keyframes draft-2/out/keyframes/KF-9B.jpg draft-2/out/keyframes/KF-9B-END.jpg`

Pass 2 prompt. Klaus stands between Anna and the table in both keyframes, so she can't reach his sheet: in pass 1 she squeezed behind him in a blur (take 1) or a stray pair of hands did it (take 2). Now she steps up to his shoulder and holds the spreadsheet up for the room instead of sliding it across, which matches KF-9B-END.

```
Core summary: The accountant steps up beside the pirate, holds up a printed spreadsheet and explains it's with interest, compounded since 1401.
Scene: The salon of a yacht at sea. One single unbroken shot from a fixed camera: no cuts, the framing never changes. Exactly two people stand, Klaus and Anna; the men on the sofa stay seated, and no other hands or people enter the frame.
Subjects: {{KLAUS}} He wears a small white steward's jacket over his coat. Beside him: {{ANNA_2026}} She wears a white catering jacket.
Beat 1 [0.0s-2.0s]: Anna steps forward to stand close at Klaus's left shoulder, holding her printed spreadsheet. She stays on his left and never passes behind him.
Beat 2 [2.0s-6.0s]: She holds the spreadsheet up beside him for the room to see and speaks, dry and precise. Klaus doesn't move; his hand stays flat on his sheet.
Audio:
Beat 1: two soft footsteps, paper rustling.
Beat 2: Anna says, "With interest. Compounded since 1401."
{{V_ANNA}}
Ambience: the hum of the engine.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage. {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### INS-9 · still insert · 21:9 · moved in the edit

Take 1 printed a household "MONTHLY EXPENSES" sheet. Take 2 spells out the invoice text.

**KF-INS-9 · 21:9 · insert still, moved in the edit · text to image**

`Run: python3 flux.py image KF-INS-9 --aspect 21:9`

```
Top-down close-up of a glass coffee table. A sheet of rough, stained paper covered in rows of hand-drawn ink tally marks, with a crude ink drawing of an iron-bound treasure chest in one corner. Laid half over it, a crisp white printed corporate invoice headed "INVOICE" in bold capitals, with a short table whose rows read "Principal (1401)", "Interest, compounded annually, 1401–2026" and "Late fee", each with a column of long figures, and at the bottom a large empty box outlined in bold black labelled "TOTAL DUE", with nothing written inside it. A painted man's weathered hand rests at the edge of the frame. Real photograph, shallow depth of field, soft daylight.
```

### 9C · image-to-video · 21:9 · 5 s · keyframe KF-9C

**KF-9C · edit of KF-9A**

`Run: python3 flux.py image KF-9C --images draft-2/out/keyframes/KF-9A.jpg`

```
Image 1 is the salon. Reframe it as a medium close-up of the silver-haired man in the navy quarter-zip on the sofa, holding a printed spreadsheet in both hands, reading it, his rimless glasses on. Keep his face, glasses, clothes and the light exactly as in image 1.
```

`Run: python3 flux.py video 9C --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-9C.jpg`

```
Core summary: The chief executive reads the six-hundred-year invoice and his mouth falls open.
Scene: The salon of a yacht. Locked-off camera, one continuous take, no cuts.
Subjects: {{VOSS_2026}} He wears a navy quarter-zip.
Beat 1 [0.0s-2.5s]: Voss reads down the invoice, calm.
Beat 2 [2.5s-5.0s]: His eyes reach the bottom. He stops. His mouth slowly falls open. He says nothing.
Audio:
Beat 2: a single sharp intake of breath, then silence.
Ambience: the hum of the engine.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage, soft daylight.
{{NO_SUBS}}
```

### 9D · image-to-video · 21:9 · 5 s · keyframe KF-9D

**KF-9D · edit of KF-9A**

`Run: python3 flux.py image KF-9D --images draft-2/out/keyframes/KF-9A.jpg`

```
Image 1 is the salon. Reframe it as a medium close-up of the young man with slick dark hair in the slim grey suit at the end of the sofa, leaning over to peer at the paper in the older man's hands, eager and blank. Keep his face, hair, suit and the light exactly as in image 1.
```

`Run: python3 flux.py video 9D --mode i2v --aspect 21:9 --duration 5 --keyframes draft-2/out/keyframes/KF-9D.jpg`

```
Core summary: The young head of strategy peers at the invoice and asks whether that is a lot.
Scene: The salon of a yacht. Locked-off camera, one continuous take, no cuts.
Subjects: {{FELIX_2026}}
Beat 1 [0.0s-2.0s]: Felix leans over and peers at the paper, eager.
Beat 2 [2.0s-3.5s]: He looks up and asks, genuinely curious.
Beat 3 [3.5s-5.0s]: He waits for an answer, smiling hopefully.
Audio:
Beat 2: Felix says, "Is that a lot?"
{{V_FELIX}}
Ambience: the hum of the engine.
{{NO_MUSIC}}
Style: Photorealistic anamorphic widescreen footage, soft daylight.
{{NO_SUBS}}
```
