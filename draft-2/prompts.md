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

### 2C · A2 · image-to-video · 16:9 · 6 s · the coffee chug

It tests a performance: one unbroken pull from a litre tankard, with his throat working, while Klaus stays painted in a photographic office. There's no woman in the frame, so it avoids the moderation problem. If the take passes, it is the real 2C.

**KF-2C · 16:9 · image 1 = K-02, image 2 = P-OFFICE-DAY**

`Run: python3 flux.py image KF-2C --aspect 16:9 --images cast/characters/K-02.jpg cast/plates/P-OFFICE-DAY.jpg`

```
Image 1 is Klaus. Image 2 is the office. A locked-off medium shot of Klaus from image 1 sitting at the nearest desk in the office of image 2, facing the camera across his monitor, wearing a black office headset over his ears. In his right hand, resting on the desk, is a large pewter tankard full to the brim with black coffee. The brass ship's lantern glows beside his keyboard; the sword leans on the filing cabinet behind him. Klaus stays an Old Master oil painting exactly as in image 1, with thick brushstrokes, amber varnish and craquelure on his face, hands and coat. {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
```

**KF-2C-END · edit of KF-2C**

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

### 1C · A4 · image-to-video · 21:9 · 5 s · the matched close-up, part 1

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

### 2A · A4 · image-to-video · 16:9 · 5 s · the matched close-up, part 2: the call tile

**KF-2A · edit of KF-1C-END · 16:9**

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

_To be written shot by shot, following the table in `render-plan-v7.md`._
