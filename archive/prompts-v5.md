# STÖRTEBEKER & CO. — FLUX PROMPTS (v5)

Source file for `script-v5.md`. Tokens like `{{KLAUS}}` are filled in from the blocks below by `build_prompts.py`, which writes `prompts-expanded.md`. Edit descriptions here, once, then rebuild. Earlier scripts and prompts are in `archive/`.

## Settings

| Job | Endpoint | Settings |
|---|---|---|
| Stills | `flux-3.1-image` | `mode: quality`, `resolution: fhd`, aspect ratio as stated |
| Still edits | `flux-3.1-image` | Base image first, `aspect_ratio: match_first_image` unless stated |
| Video drafts | `flux-3-video` | `draft: true` (always renders at `hd`) |
| Video finals | `flux-3-video` | `mode: draft_enhance` with the kept draft's cache, `resolution: fhd` |

Every entry has a `Run:` line with the exact `flux.py` command. `flux.py` files results by type: `out/characters/`, `out/plates/` (P-), `out/keyframes/` (KF-) and `out/video/`. A second take is saved as `NAME.2.jpg`; rename the take you keep to `NAME.jpg` and move the other to `out/takes/`.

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

## Blocks

<!-- BLOCKS -->
KLAUS: Klaus, a tall broad-shouldered man in his mid-forties with a weather-beaten face, dark-blond hair tied back, a short thick beard streaked with grey and a scar through his left eyebrow, wearing a long oxblood wool coat over a leather jerkin, a wide belt and salt-stained boots.
VOSS_2026: Voss, a lean man in his late fifties with silver hair swept back, pale eyes and a thin smile, wearing a navy suit and rimless glasses.
VOSS_1400: Voss, a lean man in his late fifties with silver hair swept back, pale eyes and a thin smile, wearing a dark green fur-trimmed merchant's robe and a heavy gold chain.
SABINE_2026: Sabine, a woman in her early forties with a neat blonde bob and a fixed warm smile, wearing a pastel pink blazer and a company lanyard.
SABINE_1400: Sabine, a woman in her early forties with a fixed warm smile, blonde hair tucked under a white linen coif, wearing a grey council robe.
ANNA_2026: Anna, a woman in her mid-thirties with dark curly hair tied up and tired intelligent eyes, wearing a mustard cardigan with reading glasses pushed up on her head.
ANNA_1400: Anna, a woman in her mid-thirties with dark curly hair under a headscarf and tired intelligent eyes, wearing a leather vest over a linen shirt.
FELIX_2026: Felix, a man of twenty-six with slick dark hair and a very pleased grin, wearing a slim grey suit and white sneakers.
FELIX_1400: Felix, a man of twenty-six with slick dark hair and a very pleased grin, wearing a purple velvet doublet and a black captain's hat two sizes too big.
ELEVEN_2026: eleven tired office workers in plain business-casual clothes and company lanyards, men and women of different ages, Anna among them.
ELEVEN_1400: eleven weathered sailors in worn linen shirts, leather vests and wool caps, men and women of different ages, Anna among them.
V_KLAUS: Klaus's voice: a low, gravelly baritone with a faint North German accent, recorded close to the microphone. He speaks slowly and flatly, like a sea captain stating facts, and only raises his voice where the prompt says he shouts.
V_VOSS: Voss's voice: a soft, smooth tenor, like a chairman reading prepared remarks at a press conference. Quiet, pleasant, never raised.
V_SABINE: Sabine's voice: bright and friendly with a sing-song lift at the end of each line, like a hotel receptionist welcoming a guest.
V_ANNA: Anna's voice: a quiet, dry alto, flat and tired, like an accountant at the end of a double shift.
V_FELIX: Felix's voice: fast, loud and bright, like a young founder pitching on stage.
V_INT: The interviewer is a calm woman standing behind the camera. She is never seen, and her voice sounds slightly further from the microphone than Klaus's.
LOOK_1400: Anamorphic widescreen cinema, deep ocean blues and amber firelight, wet surfaces, heavy atmosphere, sweeping camera movement, fine film grain.
LOOK_OFFICE: Handheld documentary camera, washed-out gray and beige, flat fluorescent light, slightly awkward framing, natural skin tones.
LOOK_EPIC: Anamorphic widescreen cinema inside a modern office, low amber sunlight through glass, long shadows, sweeping camera movement, fine film grain, the same grandeur as a sea battle.
NO_MUSIC: Music: none. No score and no background music.
NO_SUBS: No subtitles, no captions, and no on-screen text other than what is described above.
<!-- END BLOCKS -->

---

# Part 1 — The bible (stills)

Make these first. Everything else references them.

## Characters

**K-01 · Klaus sheet · 16:9 · text-to-image · done**

`Run: python3 flux.py image K-01 --aspect 16:9`

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three full-body views of the same man side by side: front, three-quarter and profile. {{KLAUS}} Neutral expression, arms at his sides. Photorealistic, sharp detail on face and costume.
```

**V-ID · Voss identity sheet · 16:9 · text-to-image**

`Run: python3 flux.py image V-ID --aspect 16:9`

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three head-and-shoulders views of the same person side by side: front, three-quarter and profile. A lean man in his late fifties with silver hair swept back, pale eyes and a thin smile. Plain grey T-shirt, neutral expression. Photorealistic, sharp detail.
```

**S-ID · Sabine identity sheet · 16:9 · text-to-image**

`Run: python3 flux.py image S-ID --aspect 16:9`

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three head-and-shoulders views of the same person side by side: front, three-quarter and profile. A woman in her early forties with a neat blonde bob and a fixed warm smile. Plain grey T-shirt, neutral expression. Photorealistic, sharp detail.
```

**A-ID · Anna identity sheet · 16:9 · text-to-image**

`Run: python3 flux.py image A-ID --aspect 16:9`

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three head-and-shoulders views of the same person side by side: front, three-quarter and profile. A woman in her mid-thirties with dark curly hair tied up and tired intelligent eyes. Plain grey T-shirt, neutral expression. Photorealistic, sharp detail.
```

**V-1400 · Voss, merchant · edit of V-ID**

`Run: python3 flux.py image V-1400 --images out/characters/V-ID.jpg`

```
Image 1 is the subject. Show the person in image 1 in three full-body views side by side, front, three-quarter and profile, on the same plain mid-grey background, now wearing a dark green fur-trimmed medieval merchant's robe and a heavy gold chain. Keep the face, hair, age and build of the person in image 1 exactly. Photorealistic, sharp detail.
```

**V-2026 · Voss, chief executive · edit of V-ID**

`Run: python3 flux.py image V-2026 --images out/characters/V-ID.jpg`

```
Image 1 is the subject. Show the person in image 1 in three full-body views side by side, front, three-quarter and profile, on the same plain mid-grey background, now wearing a navy suit, white shirt, dark tie and rimless glasses. Keep the face, hair, age and build of the person in image 1 exactly. Photorealistic, sharp detail.
```

**S-1400 · Sabine, council official · edit of S-ID**

`Run: python3 flux.py image S-1400 --images out/characters/S-ID.jpg`

```
Image 1 is the subject. Show the person in image 1 in three full-body views side by side, front, three-quarter and profile, on the same plain mid-grey background, now wearing a grey medieval council robe, her hair tucked under a white linen coif. Keep the face, smile, age and build of the person in image 1 exactly. Photorealistic, sharp detail.
```

**S-2026 · Sabine, HR · edit of S-ID**

`Run: python3 flux.py image S-2026 --images out/characters/S-ID.jpg`

```
Image 1 is the subject. Show the person in image 1 in three full-body views side by side, front, three-quarter and profile, on the same plain mid-grey background, now wearing a pastel pink blazer, a white blouse and a company lanyard. Keep the face, hair, smile, age and build of the person in image 1 exactly. Photorealistic, sharp detail.
```

**A-1400 · Anna, first mate · edit of A-ID**

`Run: python3 flux.py image A-1400 --images out/characters/A-ID.jpg`

```
Image 1 is the subject. Show the person in image 1 in three full-body views side by side, front, three-quarter and profile, on the same plain mid-grey background, now wearing a leather vest over a linen shirt and a headscarf over her curly hair, with rope-burned hands. Keep the face, age and build of the person in image 1 exactly. Photorealistic, sharp detail.
```

**A-2026 · Anna, accountant · edit of A-ID**

`Run: python3 flux.py image A-2026 --images out/characters/A-ID.jpg`

```
Image 1 is the subject. Show the person in image 1 in three full-body views side by side, front, three-quarter and profile, on the same plain mid-grey background, now wearing a mustard cardigan over a white shirt, reading glasses pushed up on her head and a company lanyard. Keep the face, hair, age and build of the person in image 1 exactly. Photorealistic, sharp detail.
```

**F-2026 · Felix sheet · 16:9 · text-to-image**

`Run: python3 flux.py image F-2026 --aspect 16:9`

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three full-body views of the same man side by side: front, three-quarter and profile. {{FELIX_2026}} Photorealistic, sharp detail.
```

**F-1400 · Felix, merchant's son · edit of F-2026**

`Run: python3 flux.py image F-1400 --images out/characters/F-2026.jpg`

```
Image 1 is the subject. Show the man in image 1 in the same three full-body views on the same plain mid-grey background, now wearing a purple velvet medieval doublet, dark hose, soft leather boots and a black captain's hat two sizes too big that sits low on his ears. Keep his face, grin, hair, age and build exactly. Photorealistic, sharp detail.
```

**E-2026 · the eleven, office · 21:9 · image 1 = A-2026**

`Run: python3 flux.py image E-2026 --aspect 21:9 --images out/characters/A-2026.jpg`

```
Image 1 is Anna. A line-up of eleven ordinary office workers standing shoulder to shoulder, full body, on a plain mid-grey studio background, even soft light. Anna from image 1 stands in the centre. The others include an older accountant with a grey moustache and a sweater vest, a tall IT administrator with long hair and a black hoodie, a receptionist with red glasses and a floral blouse, a heavyset analyst in a short-sleeved shirt, and six more men and women of different ages in plain business-casual clothes. Everyone wears a company lanyard. Tired, unglamorous, each face clearly distinct. Photorealistic.
```

**E-1400 · the eleven, crew · edit of E-2026**

`Run: python3 flux.py image E-1400 --images out/characters/E-2026.jpg`

```
Image 1 is the line-up. Change only their clothes: all eleven now wear worn medieval sailors' clothing in browns and greys, linen shirts, leather vests, wool caps and rope belts. The woman in the centre wears a leather vest and a headscarf. Remove all lanyards and glasses. Keep every person's face, build, height and position in image 1 exactly, on the same plain mid-grey background.
```

## Location plates

All empty of people.

**P-DECK · 21:9**

`Run: python3 flux.py image P-DECK --aspect 21:9`

```
The open deck of a medieval single-masted cog at night in a North Sea storm, seen from amidships looking toward the bow. Rain, spray, a swinging lantern, taut ropes, a straining square sail overhead. No people. {{LOOK_1400}}
```

**P-QUARTERS · 21:9**

`Run: python3 flux.py image P-QUARTERS --aspect 21:9`

```
The captain's quarters of a medieval cog at night. Low timber ceiling, a heavy wooden table, candles, charts pinned to the wall, a small leaded window. No people. {{LOOK_1400}}
```

**P-SQUARE · 21:9**

`Run: python3 flux.py image P-SQUARE --aspect 21:9`

```
A harbour square in medieval Hamburg at dawn. A bare raised wooden platform in the centre, timber-framed houses and ships' masts behind it, mist, a low orange sun. No people, no weapons. {{LOOK_1400}}
```

**P-OFFICE-DAY · 16:9**

`Run: python3 flux.py image P-OFFICE-DAY --aspect 16:9`

```
A modern open-plan corporate office in daytime. Rows of grey cubicles, beige carpet, fluorescent ceiling panels, a filing cabinet beside the nearest cubicle, a printer in the distance. No people. {{LOOK_OFFICE}}
```

**P-OFFICE-NIGHT · edit of P-OFFICE-DAY**

`Run: python3 flux.py image P-OFFICE-NIGHT --images out/plates/P-OFFICE-DAY.jpg`

```
Image 1 is the office. Change the time to night: ceiling lights off, windows dark, one desk lamp lit on the nearest cubicle, casting a warm pool of light. Keep the room, the furniture and the camera position in image 1 exactly.
```

**P-BREAK · 16:9 · done**

`Run: python3 flux.py image P-BREAK --aspect 16:9`

```
A corporate break room. A single chair facing the camera, a motivational poster on the wall behind it reading "Together, we achieve more.", a coffee machine, a whiteboard on the left wall, and on the right a glass wall looking onto an executive floor. No people. {{LOOK_OFFICE}}
```

**P-BREAK-NIGHT · edit of P-BREAK · 21:9**

`Run: python3 flux.py image P-BREAK-NIGHT --aspect 21:9 --images out/plates/P-BREAK.jpg`

```
Image 1 is the break room. Widen the view to show more of the room on both sides, and change the time to night: ceiling lights dimmed, only the light over the coffee machine on, the executive floor beyond the glass wall dark. On the whiteboard on the left wall, draw a company org chart in black marker: a single box at the top labelled "CEO", branching down to rows of smaller boxes. Keep the poster, the coffee machine and the glass wall from image 1. No people.
```

**P-BOARD · 16:9**

`Run: python3 flux.py image P-BOARD --aspect 16:9`

```
An executive boardroom with glass walls high above Hamburg harbour. A long dark table, leather chairs, a large blank wall screen at the far end. Cool daylight. No people. {{LOOK_OFFICE}}
```

**P-HR · 16:9**

`Run: python3 flux.py image P-HR --aspect 16:9`

```
A small human resources office seen from behind the HR manager's desk. A tidy white desk in the foreground with a box of tissues on it, an empty visitor's chair facing the camera, and behind the chair a floor-to-ceiling glass wall looking onto an office corridor. A potted plant in the corner. Soft daylight. No people. {{LOOK_OFFICE}}
```

**P-CORRIDOR · 21:9**

`Run: python3 flux.py image P-CORRIDOR --aspect 21:9`

```
A long executive corridor in a corporate headquarters, perfectly symmetrical, seen from a low angle down its centre. Polished floor, glass offices on both sides, low amber sunlight streaming in from the far end. No people. {{LOOK_EPIC}}
```

**P-HALL · 21:9**

`Run: python3 flux.py image P-HALL --aspect 21:9`

```
A vast modern conference hall set for a shareholder meeting, seen from the stage toward tall double doors at the back. Hundreds of empty seats, a podium with a microphone in the foreground, a huge blank screen. No people. {{LOOK_EPIC}}
```

---

# Part 2 — Clips

Clip IDs start with the scene number in `script-v5.md`. Each clip lists its keyframe prompts, then its video prompt.

## Scene 1 — The legend

### 1A · text-to-video · 21:9 · 6 s

`Run: python3 flux.py video 1A --mode t2v --aspect 21:9 --duration 6`

```
Core summary: A medieval cog bursts out of the darkness in a violent North Sea storm, then is dwarfed by an enormous wave.
Scene: Open sea at night, 1400. Black water, driving rain, lightning.
Shot 1 [0.0s-3.0s]: Black frame. A flash of lightning reveals a single-masted medieval cog driving bow-first through spray toward the camera, its square sail straining. Low static shot at water level.
HARD CUT.
Shot 2 [3.0s-6.0s]: Extreme wide shot, slow push-in. The same ship climbs the face of an enormous wave and looks tiny against it.
Audio:
Shot 1: a thunder crack with the lightning, creaking timber, straining rope.
Shot 2: a roaring wave, howling wind, canvas snapping.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 1B · image-to-video · 21:9 · 8 s · keyframes KF-1B at start, KF-1B-END at end

**KF-1B · 21:9 · image 1 = K-01, image 2 = A-1400, image 3 = P-DECK**

`Run: python3 flux.py image KF-1B --aspect 21:9 --images out/characters/K-01.jpg out/characters/A-1400.jpg out/plates/P-DECK.jpg`

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. A low-angle medium close-up of Klaus from image 1 standing at the bow of the ship in image 3, rain running down his face, his oxblood coat billowing, mouth closed, eyes on the horizon. Behind his left shoulder and slightly out of focus stands Anna from image 2. {{LOOK_1400}}
```

**KF-1B-END · edit of KF-1B**

`Run: python3 flux.py image KF-1B-END --images out/keyframes/KF-1B.jpg`

```
Image 1 is the bow shot. Change only the man in the centre: he now holds a sword raised high above his head in his right fist, and his mouth is open in mid-shout. Keep the framing, the ship, the storm, the woman behind his shoulder and the position of his face exactly as in image 1.
```

`Run: python3 flux.py video 1B --mode i2v --aspect 21:9 --duration 8 --keyframes out/keyframes/KF-1B.jpg out/keyframes/KF-1B-END.jpg`

```
Core summary: A pirate captain stands at the bow in a storm, draws his sword and starts a rousing speech that is cut off mid-sentence.
Scene: The bow of a medieval cog at night in a storm, 1400. One continuous take, no cuts. Rain, spray, a swinging lantern.
Subjects: {{KLAUS}} Behind his left shoulder: {{ANNA_1400}}
Beat 1 [0.0s-3.0s]: Low-angle medium close-up, slow push-in. Klaus stares at the horizon with his mouth closed, rain running down his face.
Beat 2 [3.0s-5.0s]: Klaus draws his sword and raises it high in his right fist.
Beat 3 [5.0s-8.0s]: Sword raised, Klaus shouts to his crew. His last word is cut off abruptly.
Audio:
Beat 1: An off-screen voiceover in Klaus's voice says exactly once, "I have robbed the richest merchants in Europe." Klaus's mouth stays closed.
Beat 2: steel scraping out of a scabbard.
Beat 3: Klaus shouts at full voice, "Hear me, all of you! Today, we—"
Ambience throughout: storm wind, rain on timber, waves slamming the hull.
{{V_KLAUS}}
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

## Scene 2 — The office

### 2A · image-to-video · 16:9 · 5 s · keyframe KF-2A

Sabine's two lines over the end of 1B.

**KF-2A · 16:9 · image 1 = S-2026**

`Run: python3 flux.py image KF-2A --aspect 16:9 --images out/characters/S-2026.jpg`

```
Image 1 is Sabine. A full-frame webcam view of Sabine from image 1 on a video call, head and shoulders, looking into the lens with a patient smile. Slight wide-angle webcam distortion, a blurred meeting room behind her, flat office light.
```

`Run: python3 flux.py video 2A --mode i2v --aspect 16:9 --duration 5 --keyframes out/keyframes/KF-2A.jpg`

```
Core summary: A cheerful HR manager on a video call politely tells a colleague he is on mute.
Scene: A webcam view of a woman in a meeting room. Locked-off camera, one continuous take.
Subjects: {{SABINE_2026}}
Beat 1 [0.0s-1.5s]: Sabine leans slightly toward the lens and speaks.
Beat 2 [1.5s-3.0s]: She waits, smiling patiently.
Beat 3 [3.0s-5.0s]: She speaks again, still smiling.
Audio:
Beat 1: Sabine says, "Klaus?"
Beat 3: Sabine says, "Klaus, I think you're on mute."
{{V_SABINE}} Her voice has the thin, compressed sound of a laptop speaker.
Ambience: a faint keyboard clatter in her meeting room.
{{NO_MUSIC}}
Style: Webcam image, slight wide-angle distortion, flat office light.
{{NO_SUBS}}
```

### 2B · image-to-video · 16:9 · 6 s · keyframe KF-2B

**KF-2B · edit of KF-1B-END, then cropped to 16:9 around Klaus · image 2 = A-2026, image 3 = P-OFFICE-DAY**

`Run: python3 flux.py image KF-2B --images out/keyframes/KF-1B-END.jpg out/characters/A-2026.jpg out/plates/P-OFFICE-DAY.jpg`, then crop to 16:9 around Klaus.

```
Image 1 is the ship shot. Image 2 is Anna in modern clothes. Image 3 is the office. Change three things. First, replace the sword in the man's raised right fist with a black computer mouse, its cable hanging down to the desk, and close his mouth. Second, replace the ship and the storm with the office in image 3: he stands at the nearest cubicle, a sword leaning against the filing cabinet beside him, and his monitor shows a video call with a smiling blonde woman and five blank faces. Third, replace the woman behind his shoulder with Anna from image 2, seated at the next desk and looking at her own screen. Keep the framing and the man's position, pose, face and clothes exactly as in image 1. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 2B --mode i2v --aspect 16:9 --duration 6 --keyframes out/keyframes/KF-2B.jpg`

```
Core summary: A medieval pirate in a modern office holds a computer mouse in the air like a sword until a colleague unmutes him, then looks into the camera.
Scene: An open-plan corporate office in daytime. One continuous handheld take, no cuts.
Subjects: {{KLAUS}} At the next desk: {{ANNA_2026}}
Beat 1 [0.0s-2.0s]: Klaus stands frozen with the mouse raised in his fist. Without looking up from her own screen, Anna reaches across and taps one key on his keyboard.
Beat 2 [2.0s-4.0s]: Klaus lowers his fist, leans toward his monitor and speaks.
Beat 3 [4.0s-6.0s]: Klaus slowly turns his head and looks straight into the camera lens, expressionless.
Audio:
Beat 1: one key tap.
Beat 2: Klaus says, "Can you hear me now?"
{{V_KLAUS}}
Ambience: fluorescent hum, distant keyboards, a printer far away.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 2C · image-to-video · 16:9 · 8 s · keyframe KF-2A

Sabine carries on. Same keyframe as 2A.

`Run: python3 flux.py video 2C --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-2A.jpg`

```
Core summary: A cheerful HR manager on a video call brightens and launches into corporate jargon.
Scene: A webcam view of a woman in a meeting room. Locked-off camera, one continuous take.
Subjects: {{SABINE_2026}}
Beat 1 [0.0s-1.0s]: Sabine brightens.
Beat 2 [1.0s-8.0s]: She speaks briskly and cheerfully into the lens, nodding along with her own words.
Audio:
Beat 1: Sabine says, "Perfect."
Beat 2: Sabine says, "So, before we wrap up, I'd like to circle back on the action items from our last alignment session."
{{V_SABINE}} Her voice has the thin, compressed sound of a laptop speaker.
Ambience: a faint keyboard clatter in her meeting room.
{{NO_MUSIC}}
Style: Webcam image, slight wide-angle distortion, flat office light.
{{NO_SUBS}}
```

## Scene 3 — Meet Klaus

### 3A · image-to-video · 16:9 · 10 s · keyframe KF-3A

The edit cuts to 3B after "Hostile acquisitions?".

**KF-3A · 16:9 · image 1 = K-01, image 2 = P-BREAK · done**

`Run: python3 flux.py image KF-3A --aspect 16:9 --images out/characters/K-01.jpg out/plates/P-BREAK.jpg`

```
Image 1 is Klaus. Image 2 is the setting. A documentary interview shot of Klaus from image 1 seated in the chair in image 2, facing just off camera, holding a white coffee mug printed with "HANSA GLOBAL". The poster reading "Together, we achieve more." is visible above his head and the glass wall to the executive floor is on the right. Medium shot. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 3A --mode i2v --aspect 16:9 --duration 10 --keyframes out/keyframes/KF-3A.jpg`

```
Core summary: A deadpan documentary interview with a medieval pirate who works in a modern office.
Scene: A corporate break room. One continuous interview take with slight handheld drift, no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-2.5s]: Medium shot. Klaus listens to a question, mug in hand.
Beat 2 [2.5s-5.0s]: Klaus answers plainly, as if reading his job title.
Beat 3 [5.0s-7.0s]: He listens to a second question.
Beat 4 [7.0s-8.5s]: A beat. He does not move.
Beat 5 [8.5s-10.0s]: He answers with one word.
Audio:
Beat 1: An off-screen woman behind the camera asks exactly once, "What did you do before Hansa Global?"
Beat 2: Klaus says, "International maritime acquisitions."
Beat 3: The off-screen woman behind the camera asks exactly once, "Hostile acquisitions?"
Beat 5: Klaus says, "Exclusively."
{{V_KLAUS}} {{V_INT}}
Ambience: a humming refrigerator, a coffee machine dripping.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 3B · image-to-video · 21:9 · 5 s · keyframe KF-3B

**KF-3B · 21:9 · image 1 = K-01, image 2 = V-1400, image 3 = F-1400**

`Run: python3 flux.py image KF-3B --aspect 21:9 --images out/characters/K-01.jpg out/characters/V-1400.jpg out/characters/F-1400.jpg`

```
Image 1 is Klaus. Image 2 is Voss. Image 3 is Felix. A wide shot across the deck of a medieval merchant ship in daylight, thick smoke drifting. Klaus from image 1 swings in on a rope at the centre of the frame, sword in hand, with a dozen sailors climbing over the rail behind him and grappling hooks in the air. In the right foreground Voss from image 2 clutches an iron-bound strongbox to his chest, terrified. Behind Voss, Felix from image 3 crouches behind a barrel, clutching his oversized hat. No blood. {{LOOK_1400}}
```

`Run: python3 flux.py video 3B --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-3B.jpg`

```
Core summary: Pirates board a merchant ship through smoke while a terrified merchant clutches his strongbox and his son hides.
Scene: The deck of a medieval merchant ship at sea in daylight, 1400. One wide take.
Subjects: {{KLAUS}} In the foreground: {{VOSS_1400}} Behind him: {{FELIX_1400}}
Beat 1 [0.0s-5.0s]: Wide shot, slow push-in. Klaus lands on the deck from the rope. Sailors pour over the rail behind him. Voss backs away holding the strongbox. Felix ducks fully behind the barrel, his hat sliding over his eyes. No blood, no wounds.
Audio:
Beat 1: grappling hooks biting into wood, boots hitting the deck, a crowd of sailors roaring, Voss yelping once.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

## Scene 4 — Record profits

### 4A · image-to-video · 16:9 · 10 s · keyframes KF-4A-1 at 0 s, KF-4A-2 at 6 s

**KF-4A-1 · 16:9 · image 1 = V-2026, image 2 = P-BOARD**

`Run: python3 flux.py image KF-4A-1 --aspect 16:9 --images out/characters/V-2026.jpg out/plates/P-BOARD.jpg`

```
Image 1 is Voss. Image 2 is the setting. Voss from image 1 stands beside the wall screen in the boardroom in image 2, holding a slide clicker, facing a table of seated executives seen from behind. The screen shows a clean white corporate slide with "RECORD PROFITS" in large navy letters and "€2.4 BILLION" below it. Medium wide shot. {{LOOK_OFFICE}}
```

**KF-4A-2 · edit of KF-4A-1**

`Run: python3 flux.py image KF-4A-2 --images out/keyframes/KF-4A-1.jpg`

```
Image 1 is the boardroom shot. Change only the text on the wall screen so that it reads "WORKFORCE OPTIMIZATION" in the same font, colour and position. Keep the rest of the image unchanged.
```

`Run: python3 flux.py video 4A --mode i2v --aspect 16:9 --duration 10 --keyframes out/keyframes/KF-4A-1.jpg@0 out/keyframes/KF-4A-2.jpg@6`

```
Core summary: A chief executive presents record profits, takes polite applause, then clicks to a slide about job cuts.
Scene: A glass-walled executive boardroom above Hamburg harbour. One continuous handheld take, no cuts.
Subjects: {{VOSS_2026}}
Beat 1 [0.0s-3.5s]: Medium wide shot. Voss gestures at the slide reading "RECORD PROFITS €2.4 BILLION" and speaks.
Beat 2 [3.5s-5.5s]: The executives clap politely. Voss nods.
Beat 3 [5.5s-6.0s]: Voss presses the clicker. The slide changes to "WORKFORCE OPTIMIZATION".
Beat 4 [6.0s-10.0s]: Voss turns back to the table and speaks, calm and pleasant.
Audio:
Beat 1: Voss says, "The strongest year in our company's history."
Beat 2: a dozen people clapping politely.
Beat 3: one soft click.
Beat 4: Voss says, "Which means some difficult decisions on headcount."
{{V_VOSS}}
Ambience: air conditioning hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4B · image-to-video · 16:9 · 8 s · keyframe KF-4B

**KF-4B · 16:9 · image 1 = K-01, image 2 = V-2026, image 3 = P-BOARD**

`Run: python3 flux.py image KF-4B --aspect 16:9 --images out/characters/K-01.jpg out/characters/V-2026.jpg out/plates/P-BOARD.jpg`

```
Image 1 is Klaus. Image 2 is Voss. Image 3 is the setting. In the boardroom in image 3, Klaus from image 1 sits at the near end of the long table in the left foreground, his hand raised like a schoolboy, his face turned three-quarters toward the camera. Voss from image 2 stands at the far end of the table on the right, facing him, his face clearly visible. Executives in suits sit between them and stare at their notepads. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 4B --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-4B.jpg`

```
Core summary: A pirate with his hand raised sincerely questions a chief executive about job cuts, and the executive answers with one smug word.
Scene: A glass-walled executive boardroom above Hamburg harbour. One continuous handheld take, no cuts.
Subjects: {{KLAUS}} At the far end of the table: {{VOSS_2026}}
Beat 1 [0.0s-2.5s]: Klaus keeps his hand raised and speaks sincerely toward Voss.
Beat 2 [2.5s-4.0s]: Voss answers with one word and a thin smile.
Beat 3 [4.0s-8.0s]: Klaus lowers his hand and speaks again, puzzled. The executives keep staring at their notepads.
Audio:
Beat 1: Klaus says, "But the voyage was profitable."
Beat 2: Voss says, "Extremely."
Beat 3: Klaus says, "Then why are you abandoning the crew?"
{{V_KLAUS}} {{V_VOSS}}
Ambience: air conditioning hum, a pen tapping once.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4C · image-to-video · 16:9 · 8 s · keyframe KF-4C

The edit plays the line, cuts to 4D, then returns for the sip.

**KF-4C · 16:9 · image 1 = V-2026, image 2 = P-BOARD**

`Run: python3 flux.py image KF-4C --aspect 16:9 --images out/characters/V-2026.jpg out/plates/P-BOARD.jpg`

```
Image 1 is Voss. Image 2 is the setting. A medium close-up of Voss from image 1 standing at the far end of the table in the boardroom in image 2, one hand resting on a chair back, a glass of water on the table beside him, a thin smile, looking toward the left of the frame. The glass wall and the harbour are behind him. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 4C --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-4C.jpg`

```
Core summary: A chief executive answers a hard question with a smooth euphemism, then takes a slow sip of water without looking away.
Scene: A glass-walled executive boardroom above Hamburg harbour. One continuous take, no cuts.
Subjects: {{VOSS_2026}}
Beat 1 [0.0s-3.5s]: Medium close-up. Voss answers smoothly with a thin smile, looking toward the left of the frame.
Beat 2 [3.5s-5.0s]: He holds still and says nothing.
Beat 3 [5.0s-8.0s]: He picks up the glass and takes a slow sip. Over the rim, his eyes stay fixed on the left of the frame.
Audio:
Beat 1: Voss says, "We're not abandoning anyone. We're rightsizing."
Beat 3: a glass lifted from the table, a small sip.
{{V_VOSS}}
Ambience: air conditioning hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4D · image-to-video · 16:9 · 5 s · keyframe KF-4D

**KF-4D · 16:9 · image 1 = K-01, image 2 = P-BOARD**

`Run: python3 flux.py image KF-4D --aspect 16:9 --images out/characters/K-01.jpg out/plates/P-BOARD.jpg`

```
Image 1 is Klaus. Image 2 is the setting. A medium close-up of Klaus from image 1 seated at the near end of the long table in the boardroom in image 2, hands folded on the table, looking toward the right of the frame. Blurred executives beside him. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 4D --mode i2v --aspect 16:9 --duration 5 --keyframes out/keyframes/KF-4D.jpg`

```
Core summary: A pirate asks a chief executive a two-word question and waits.
Scene: A glass-walled executive boardroom above Hamburg harbour. One continuous take, no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-1.0s]: Medium close-up. Klaus looks toward the right of the frame.
Beat 2 [1.0s-2.5s]: He speaks quietly.
Beat 3 [2.5s-5.0s]: He waits, perfectly still, eyes on the right of the frame.
Audio:
Beat 2: Klaus says, "How many?"
{{V_KLAUS}}
Ambience: air conditioning hum, then nothing but the hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4E · image-to-video · 16:9 · 8 s · keyframes KF-4E-1 at start, KF-4E-2 at end

Make KF-4E-2 first; KF-4E-1 is an edit of it.

**KF-4E-2 · 16:9 · image 1 = V-2026, image 2 = F-2026, image 3 = P-OFFICE-DAY**

`Run: python3 flux.py image KF-4E-2 --aspect 16:9 --images out/characters/V-2026.jpg out/characters/F-2026.jpg out/plates/P-OFFICE-DAY.jpg`

```
Image 1 is Voss. Image 2 is Felix. Image 3 is the setting. In the office in image 3, Voss from image 1 shakes hands with Felix from image 2 in the aisle between the cubicles, their clasped hands in the centre of the frame, both faces clearly visible. Voss faces the room with a thin smile. Felix grins broadly. Office workers stand at their desks around them, unsure whether to clap. Medium wide shot. {{LOOK_OFFICE}}
```

**KF-4E-1 · edit of KF-4E-2**

`Run: python3 flux.py image KF-4E-1 --images out/keyframes/KF-4E-2.jpg`

```
Image 1 is the handshake. Show a tight close-up of the two clasped hands from image 1 filling the centre of the frame: on the left the older hand with a navy suit cuff and white shirt cuff, on the right the younger hand with a slim grey suit cuff. The office behind them is out of focus. Keep the cuffs, the grip and the lighting from image 1.
```

`Run: python3 flux.py video 4E --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-4E-1.jpg out/keyframes/KF-4E-2.jpg`

```
Core summary: A handshake in close-up widens to show a chief executive introducing a very young, very pleased new executive to the office.
Scene: An open-plan corporate office in daytime. One continuous take, no cuts.
Subjects: {{VOSS_2026}} Beside him: {{FELIX_2026}}
Beat 1 [0.0s-1.5s]: Close-up on the handshake.
Beat 2 [1.5s-5.0s]: The camera pulls back to a medium wide shot of Voss and Felix, still shaking hands. Voss speaks to the room.
Beat 3 [5.0s-8.0s]: Felix beams at the room and speaks.
Audio:
Beat 2: Voss says, "Everyone, please welcome Felix, our new Head of Maritime Strategy."
Beat 3: Felix says, "Super excited to disrupt the ocean."
{{V_VOSS}} {{V_FELIX}}
Effects: two people clapping uncertainly after Felix speaks.
Ambience: fluorescent hum, distant keyboards.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 4F · image-to-video · 16:9 · 8 s · keyframe KF-4F

**KF-4F · 16:9 · image 1 = K-01, image 2 = A-2026, image 3 = P-OFFICE-DAY**

`Run: python3 flux.py image KF-4F --aspect 16:9 --images out/characters/K-01.jpg out/characters/A-2026.jpg out/plates/P-OFFICE-DAY.jpg`

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. In the office in image 3, Klaus from image 1 and Anna from image 2 stand side by side behind a cubicle wall, both looking off to the right at something across the room. Klaus has his arms folded. Anna holds a folder. Medium two-shot, both faces clearly visible. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 4F --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-4F.jpg`

```
Core summary: Two colleagues watch an announcement across the office and comment under their breath.
Scene: An open-plan corporate office in daytime. One continuous handheld two-shot, no cuts.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Beat 1 [0.0s-3.0s]: Klaus watches across the room and asks his question without turning his head.
Beat 2 [3.0s-5.0s]: Anna answers flatly, also without turning.
Beat 3 [5.0s-8.0s]: Klaus nods slowly, then speaks.
Audio:
Beat 1: Klaus says quietly, "Has he ever commanded a ship?"
Beat 2: Anna says, "His father's on the board."
Beat 3: Klaus says, "Ah. A monarchy."
{{V_KLAUS}} {{V_ANNA}}
Ambience: fluorescent hum, distant keyboards.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

## Scene 5 — The list

### 5A · image-to-video · 16:9 · 8 s · keyframe KF-5A

The edit plays Anna's line, cuts to 5B, then returns for the look and "Eleven."

**KF-5A · 16:9 · image 1 = K-01, image 2 = A-2026, image 3 = P-OFFICE-NIGHT**

`Run: python3 flux.py image KF-5A --aspect 16:9 --images out/characters/K-01.jpg out/characters/A-2026.jpg out/plates/P-OFFICE-NIGHT.jpg`

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. In the dark office in image 3, Klaus from image 1 sits at his desk in the pool of light from the desk lamp. Anna from image 2 stands beside him and lays a printed list of names on the desk. Both faces are lit by the lamp and clearly visible. Medium shot. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 5A --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-5A.jpg`

```
Core summary: Late at night an accountant shows a pirate the list of colleagues being laid off, and he finds her name on it.
Scene: An empty open-plan office at night, lit by one desk lamp. One continuous take, no cuts.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Beat 1 [0.0s-3.5s]: Anna lays the printout under the lamp and speaks quietly.
Beat 2 [3.5s-5.0s]: Klaus looks down at the list, then slowly up at Anna. She gives a tired shrug.
Beat 3 [5.0s-6.5s]: Silence. They look at each other.
Beat 4 [6.5s-8.0s]: Klaus speaks one word.
Audio:
Beat 1: Anna says, "They paid themselves bonuses. Then they picked who pays for them."
Beat 4: Klaus says, "Eleven."
{{V_KLAUS}} {{V_ANNA}}
Effects: paper sliding on a desk.
Ambience: a cleaner's vacuum somewhere far away, the hum of the desk lamp.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 5B · image-to-video · 16:9 · 5 s · keyframe KF-5B

Insert. No dialogue.

**KF-5B · 16:9 · image 1 = K-01**

`Run: python3 flux.py image KF-5B --aspect 16:9 --images out/characters/K-01.jpg`

```
Image 1 is Klaus, for his hand and sleeve. A top-down close-up of a printed A4 page on a desk under the warm light of a desk lamp at night. At the top of the page, in bold type: "WORKFORCE OPTIMIZATION — PHASE 1". Below it a typed list of eleven names, one per line: "JÜRGEN BRANDT\nPETRA KOCH\nMEHMET YILDIZ\nANNA WEBER\nTHOMAS KRÜGER\nLENA HOFFMANN\nDIETER SCHULZ\nAYLIN DEMIR\nMARKUS BECK\nSVENJA LANGE\nOLAF PETERSEN". A man's weathered forefinger in an oxblood wool sleeve, as worn by the man in image 1, rests on the first name. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 5B --mode i2v --aspect 16:9 --duration 5 --keyframes out/keyframes/KF-5B.jpg`

```
Core summary: A finger runs down a list of names and stops on one.
Scene: A printed page on a desk under a lamp at night. One continuous top-down take, no cuts.
Beat 1 [0.0s-3.0s]: Locked-off top-down close-up. The weathered forefinger slides slowly down the list of names.
Beat 2 [3.0s-5.0s]: The finger stops on "ANNA WEBER" and stays there.
Audio:
Beat 1: a fingertip dragging across paper.
Ambience: the hum of the desk lamp.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
No subtitles or captions. The only text is the printed list, which stays exactly as it is.
```

### 5C · image-to-video · 21:9 · 5 s · keyframes KF-5C at start, KF-5C-END at end

Hands only. Klaus's voiceover plays where it is generated.

**KF-5C · 21:9 · image 1 = P-QUARTERS**

`Run: python3 flux.py image KF-5C --aspect 21:9 --images out/plates/P-QUARTERS.jpg`

```
Image 1 is the setting. A close shot of the wooden table in the cabin in image 1, lit by candles. An open iron-bound chest full of gold coins sits at the left of the frame. A man's weathered hands in oxblood wool sleeves rest on the table beside small equal piles of coins. No faces. {{LOOK_1400}}
```

**KF-5C-END · edit of KF-5C**

`Run: python3 flux.py image KF-5C-END --images out/keyframes/KF-5C.jpg`

```
Image 1 is the table shot. Change only the hands: the man's right hand now presses a single gold coin into the small open palm of a ship's boy, whose hand enters from the right, in the exact centre of the frame. Keep the table, the chest, the piles of coins and the candlelight from image 1 exactly. No faces.
```

`Run: python3 flux.py video 5C --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-5C.jpg out/keyframes/KF-5C-END.jpg`

```
Core summary: A captain shares out gold in exactly equal piles and presses a coin into a ship's boy's hand.
Scene: The candlelit captain's quarters of a medieval cog at night, 1400. Hands only, no faces. One continuous take.
Beat 1 [0.0s-3.0s]: Close shot, slow push-in. A man's weathered hands in oxblood wool sleeves slide coins from the chest into equal piles.
Beat 2 [3.0s-5.0s]: His right hand presses one coin into a ship's boy's small open palm in the centre of the frame and holds it there.
Audio:
Beat 1: An off-screen voiceover in Klaus's voice says exactly once, "On my ship, the cabin boy got the same share as the captain."
Effects throughout: coins clinking on wood, a candle flame fluttering.
{{V_KLAUS}}
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

## Scene 6 — The bargain

The 1400 shots are 21:9; the HR office is still 16:9.

### 6A · image-to-video · 21:9 · 5 s · keyframe KF-6A

**KF-6A · 21:9 · image 1 = K-01, image 2 = E-1400, image 3 = P-SQUARE**

`Run: python3 flux.py image KF-6A --aspect 21:9 --images out/characters/K-01.jpg out/characters/E-1400.jpg out/plates/P-SQUARE.jpg`

```
Image 1 is Klaus. Image 2 is the crew of eleven. Image 3 is the setting. The square in image 3, filled with a huge silent crowd seen from behind. On the platform stands Klaus from image 1, a tall silhouette in a long coat against the rising sun. Below the platform the eleven sailors from image 2 stand in a single line, the woman in the headscarf first. Across the planks at Klaus's feet lies the long shadow of a hooded figure leaning on a long sword; the figure itself is out of frame. No blood. {{LOOK_1400}}
```

`Run: python3 flux.py video 6A --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-6A.jpg`

```
Core summary: A condemned captain stands in silhouette before a silent crowd at dawn, his crew lined up below him.
Scene: A harbour square in medieval Hamburg at sunrise, 1400. One wide take.
Beat 1 [0.0s-5.0s]: Wide shot, slow crane up over the heads of the crowd toward the platform. Nobody moves. The long shadow on the planks stays still. No blood, no violence.
Audio:
Beat 1: wind across the square, gulls, a murmuring crowd falling quiet, one distant church bell.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 6B · image-to-video · 21:9 · 8 s · keyframe KF-6B

**KF-6B · 21:9 · image 1 = S-1400, image 2 = P-SQUARE**

`Run: python3 flux.py image KF-6B --aspect 21:9 --images out/characters/S-1400.jpg out/plates/P-SQUARE.jpg`

```
Image 1 is Sabine. Image 2 is the setting. A frontal medium shot of Sabine from image 1 in the exact centre of the frame, standing in the square in image 2 with the dawn sky behind her. She holds an unrolled parchment in both hands at chest height and smiles warmly at the camera. {{LOOK_1400}}
```

`Run: python3 flux.py video 6B --mode i2v --aspect 21:9 --duration 8 --keyframes out/keyframes/KF-6B.jpg`

```
Core summary: A smiling council official announces a condemned man's single mercy as if it were good news.
Scene: A harbour square in medieval Hamburg at sunrise, 1400. One continuous frontal take, no cuts.
Subjects: {{SABINE_1400}}
Beat 1 [0.0s-1.0s]: Frontal medium shot, locked off. Sabine looks up from the parchment into the camera.
Beat 2 [1.0s-8.0s]: She speaks pleasantly and clearly, as if announcing a festival.
Audio:
Beat 2: Sabine says, "The council is pleased to offer you one mercy. When the sword has fallen, every man you walk past goes free."
{{V_SABINE}} She projects outdoors to a large crowd.
Ambience: wind, gulls, a silent crowd.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 6C · image-to-video · 16:9 · 6 s · keyframe KF-6C

**KF-6C · edit of KF-6B · image 2 = S-2026 · 16:9**

`Run: python3 flux.py image KF-6C --aspect 16:9 --images out/keyframes/KF-6B.jpg out/characters/S-2026.jpg`

```
Image 1 is the official. Image 2 is Sabine in modern clothes. Change three things. Dress the woman as in image 2. Seat her behind a tidy white desk in a small human resources office, with a framed print of a sunrise and a potted plant on the wall behind her. Replace the parchment with a single printed letter that she holds flat on the desk with both hands. Keep the framing, her central position and her warm smile exactly as in image 1. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 6C --mode i2v --aspect 16:9 --duration 6 --keyframes out/keyframes/KF-6C.jpg`

```
Core summary: A smiling HR manager slides a letter across the desk and offers an exit package.
Scene: A small human resources office. One continuous frontal take, no cuts.
Subjects: {{SABINE_2026}}
Beat 1 [0.0s-1.5s]: Frontal medium shot. Sabine slides the letter across the desk toward the camera.
Beat 2 [1.5s-6.0s]: She speaks warmly, still smiling.
Audio:
Beat 1: paper sliding on a desk.
Beat 2: Sabine says, "We're pleased to offer you a very generous exit package. Just you."
{{V_SABINE}}
Ambience: soft air conditioning, a phone ringing in another office.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

### 6D · image-to-video · 16:9 · 8 s · keyframes KF-6D-1 at start, KF-6D-2 at end

**KF-6D-1 · 16:9 · image 1 = K-01, image 2 = E-2026, image 3 = P-HR**

`Run: python3 flux.py image KF-6D-1 --aspect 16:9 --images out/characters/K-01.jpg out/characters/E-2026.jpg out/plates/P-HR.jpg`

```
Image 1 is Klaus. Image 2 is the group of eleven office workers. Image 3 is the setting. A frontal medium shot of Klaus from image 1 seated in the visitor's chair in image 3, in the centre of the frame, looking down at a single printed letter on the desk in front of him. Through the glass wall behind him, the eleven office workers from image 2 stand in a line in the corridor, holding cardboard boxes, watching. The woman in the mustard cardigan stands nearest the glass. {{LOOK_OFFICE}}
```

**KF-6D-2 · edit of KF-6D-1**

`Run: python3 flux.py image KF-6D-2 --images out/keyframes/KF-6D-1.jpg`

```
Image 1 is the seated shot. Change only the man in the chair and the letter: he now leans forward with his right hand flat on the letter, pushing it across the desk toward the camera, and looks straight into the lens. Keep the room, the camera position, his face and clothes, and the people behind the glass exactly as in image 1.
```

`Run: python3 flux.py video 6D --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-6D-1.jpg out/keyframes/KF-6D-2.jpg`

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
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

## Scene 7 — The mutiny

### 7A · image-to-video · 21:9 · 6 s · keyframe KF-7A

Shown cropped to 16:9 until "a mutiny", then opened to full width in the edit. Keep Klaus and Anna in the middle of the frame.

**KF-7A · 21:9 · image 1 = K-01, image 2 = E-2026, image 3 = P-BREAK-NIGHT**

`Run: python3 flux.py image KF-7A --aspect 21:9 --images out/characters/K-01.jpg out/characters/E-2026.jpg out/plates/P-BREAK-NIGHT.jpg`

```
Image 1 is Klaus. Image 2 is the group of eleven office workers. Image 3 is the setting. In the dim break room in image 3 at night, Klaus from image 1 stands at the whiteboard with the org chart, half turned toward the room, studying it like a sea chart. The eleven office workers from image 2 stand around the room holding coffee mugs, tired. The woman in the mustard cardigan stands closest to him. Klaus and that woman are in the middle third of the frame, both faces clearly visible. {{LOOK_OFFICE}}
```

`Run: python3 flux.py video 7A --mode i2v --aspect 21:9 --duration 6 --keyframes out/keyframes/KF-7A.jpg`

```
Core summary: A tired accountant asks a pirate if he means a formal complaint, and he turns from the org chart and proposes a mutiny.
Scene: A dim corporate break room at night. One continuous handheld take, no cuts.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}} Around them: {{ELEVEN_2026}}
Beat 1 [0.0s-3.0s]: Medium wide shot. Klaus studies the org chart. Anna speaks, doubtful.
Beat 2 [3.0s-4.0s]: Klaus turns from the whiteboard to face the room.
Beat 3 [4.0s-6.0s]: Klaus speaks calmly. The others look up from their coffee.
Audio:
Beat 1: Anna says, "You're suggesting a formal grievance?"
Beat 3: Klaus says, "I'm suggesting a mutiny."
{{V_KLAUS}} {{V_ANNA}}
Ambience: a coffee machine gurgling, a refrigerator humming.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

## Scene 8 — The hostile takeover

8A to 8F are 21:9 with no dialogue. Each office keyframe is an edit of its 1400 twin, so the match cuts line up.

### 8A · image-to-video · 21:9 · 5 s · keyframe KF-8A

**KF-8A · 21:9 · text-to-image**

`Run: python3 flux.py image KF-8A --aspect 21:9`

```
A fleet of medieval cogs seen head-on at dawn, arranged in even ranks receding to the horizon like a grid. On every ship a square sail is halfway up its mast. Perfectly symmetrical composition, vanishing point in the centre. {{LOOK_1400}}
```

`Run: python3 flux.py video 8A --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8A.jpg`

```
Core summary: A pirate fleet raises its sails as one.
Scene: Open sea at dawn, 1400. One take.
Beat 1 [0.0s-5.0s]: Symmetrical wide shot, locked off. On every ship the square sail rises to the top of the mast at the same moment and fills with wind.
Audio:
Beat 1: canvas unfurling, ropes running through blocks, a ship's bell.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 8B · image-to-video · 21:9 · 5 s · keyframe KF-8B

**KF-8B · edit of KF-8A · image 2 = P-OFFICE-DAY**

`Run: python3 flux.py image KF-8B --images out/keyframes/KF-8A.jpg out/plates/P-OFFICE-DAY.jpg`

```
Image 1 is the fleet. Image 2 is the office. Replace every ship with a grey office cubicle from image 2 and every half-raised sail with an office worker halfway out of their chair. Replace the sea with beige carpet and the sky with a ceiling of fluorescent panels. Add low amber sunlight from the left. Keep the composition, vanishing point, spacing and horizon line of image 1 exactly.
```

`Run: python3 flux.py video 8B --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8B.jpg`

```
Core summary: An entire office stands up at the same moment.
Scene: An open-plan corporate office in low amber sunlight. One take.
Beat 1 [0.0s-5.0s]: Symmetrical wide shot, locked off. In every cubicle an office worker rises to their feet at the same moment and turns to face the camera.
Audio:
Beat 1: dozens of office chairs rolling back at once.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
{{NO_SUBS}}
```

### 8C · image-to-video · 21:9 · 5 s · keyframe KF-8C

**KF-8C · 21:9 · text-to-image**

`Run: python3 flux.py image KF-8C --aspect 21:9`

```
The massive iron-studded wooden gates of a medieval harbour fortress, seen head-on and perfectly symmetrical, closed, with a thin line of bright light down the central seam. Torches on both sides. {{LOOK_1400}}
```

`Run: python3 flux.py video 8C --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8C.jpg`

```
Core summary: Fortress gates grind open.
Scene: The gates of a medieval harbour fortress, 1400. One take.
Beat 1 [0.0s-5.0s]: Symmetrical shot, slow push-in. The two gates swing slowly apart from the centre and bright light floods through the gap.
Audio:
Beat 1: heavy timber and iron grinding, chains running.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 8D · image-to-video · 21:9 · 5 s · keyframe KF-8D

**KF-8D · edit of KF-8C**

`Run: python3 flux.py image KF-8D --images out/keyframes/KF-8C.jpg`

```
Image 1 is the gates. Replace the wooden gates with tall brushed-steel executive elevator doors set in a marble wall, and replace the torches with two wall lights. Keep the framing, the symmetry and the bright central seam of image 1 exactly.
```

`Run: python3 flux.py video 8D --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8D.jpg`

```
Core summary: Executive elevator doors slide open.
Scene: An elevator lobby on the executive floor of a corporate headquarters. One take.
Beat 1 [0.0s-5.0s]: Symmetrical shot, slow push-in. The steel doors slide apart from the centre and bright amber light floods through the gap.
Audio:
Beat 1: an elevator chime, doors sliding.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
{{NO_SUBS}}
```

### 8E · image-to-video · 21:9 · 5 s · keyframe KF-8E

**KF-8E · 21:9 · image 1 = K-01, image 2 = E-1400, image 3 = P-DECK**

`Run: python3 flux.py image KF-8E --aspect 21:9 --images out/characters/K-01.jpg out/characters/E-1400.jpg out/plates/P-DECK.jpg`

```
Image 1 is Klaus. Image 2 is the crew of eleven. Image 3 is the setting. A low-angle symmetrical shot down the centre of the deck in image 3. Klaus from image 1 strides straight toward the camera in the centre of the frame. The woman in the headscarf from image 2 walks at his right shoulder, and the other ten sailors follow in a V formation behind them. Smoke and wind, coats and hair blowing. {{LOOK_1400}}
```

`Run: python3 flux.py video 8E --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8E.jpg`

```
Core summary: A pirate captain leads his crew across the deck toward the camera.
Scene: The deck of a medieval cog in wind and smoke, 1400. One take.
Subjects: {{KLAUS}} At his right shoulder: {{ANNA_1400}} Behind them: {{ELEVEN_1400}}
Beat 1 [0.0s-5.0s]: Low symmetrical shot in slow motion, the camera pulling back at their pace. Klaus and the crew walk straight toward the camera.
Audio:
Beat 1: boots on wet timber, steel jangling, wind.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 8F · image-to-video · 21:9 · 5 s · keyframe KF-8F

**KF-8F · edit of KF-8E · image 2 = E-2026, image 3 = P-CORRIDOR**

`Run: python3 flux.py image KF-8F --images out/keyframes/KF-8E.jpg out/characters/E-2026.jpg out/plates/P-CORRIDOR.jpg`

```
Image 1 is the deck shot. Image 2 is the group of eleven office workers. Image 3 is the corridor. Replace the eleven sailors with the eleven office workers from image 2 in the same positions, their lanyards swinging; the woman in the mustard cardigan takes the place of the woman in the headscarf at the man's right shoulder. Replace the ship's deck with the corridor in image 3. Keep the man in the centre exactly as he is, and keep the framing, the low angle and every figure's position and pose from image 1. {{LOOK_EPIC}}
```

`Run: python3 flux.py video 8F --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8F.jpg`

```
Core summary: A pirate leads eleven office workers down an executive corridor like a boarding party.
Scene: A long executive corridor in low amber sunlight. One take.
Subjects: {{KLAUS}} At his right shoulder: {{ANNA_2026}} Behind them: {{ELEVEN_2026}}
Beat 1 [0.0s-5.0s]: Low symmetrical shot in slow motion, the camera pulling back at their pace. Klaus and the office workers walk straight toward the camera. Lanyards swing.
Audio:
Beat 1: many footsteps on a polished floor, keycards clicking against lanyards.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
{{NO_SUBS}}
```

### 8G · image-to-video · 21:9 · 5 s · keyframe KF-8G

**KF-8G · 21:9 · image 1 = K-01, image 2 = E-2026, image 3 = P-HALL**

`Run: python3 flux.py image KF-8G --aspect 21:9 --images out/characters/K-01.jpg out/characters/E-2026.jpg out/plates/P-HALL.jpg`

```
Image 1 is Klaus. Image 2 is the group of eleven office workers. Image 3 is the setting. The hall in image 3, now full of seated shareholders seen from behind. The tall double doors at the back stand open with light pouring through. Klaus from image 1 stands in the doorway in the centre of the frame, the woman in the mustard cardigan from image 2 at his right shoulder and the other ten office workers behind them. {{LOOK_EPIC}}
```

`Run: python3 flux.py video 8G --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8G.jpg`

```
Core summary: A pirate and eleven office workers walk into a shareholder meeting.
Scene: A vast conference hall during a shareholder meeting. One take.
Subjects: {{KLAUS}} At his right shoulder: {{ANNA_2026}} Behind them: {{ELEVEN_2026}}
Beat 1 [0.0s-5.0s]: Wide shot from the stage, slow push-in. Klaus and the office workers walk down the centre aisle toward the camera. Shareholders turn in their seats.
Audio:
Beat 1: heavy doors swinging shut behind them, footsteps in the aisle, a murmur spreading through the hall.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
{{NO_SUBS}}
```

### 8H · image-to-video · 21:9 · 5 s · keyframes KF-8H-1 at 0 s, KF-8H-2 at 2.5 s

**KF-8H-1 · 21:9 · image 1 = K-01, image 2 = V-2026, image 3 = P-HALL**

`Run: python3 flux.py image KF-8H-1 --aspect 21:9 --images out/characters/K-01.jpg out/characters/V-2026.jpg out/plates/P-HALL.jpg`

```
Image 1 is Klaus. Image 2 is Voss. Image 3 is the setting. An over-the-shoulder shot from behind Klaus from image 1, standing in the centre aisle of the hall in image 3, his right arm raised, pointing a slide clicker at the stage. On the stage, small in the frame, Voss from image 2 stands at the podium. Behind Voss the huge screen shows "RECORD PROFITS" in large white letters on navy. Shareholders' heads in the foreground. {{LOOK_EPIC}}
```

**KF-8H-2 · edit of KF-8H-1**

`Run: python3 flux.py image KF-8H-2 --images out/keyframes/KF-8H-1.jpg`

```
Image 1 is the hall shot. Change only the text on the huge screen so that it reads "EQUAL SHARES" in the same font, colour and position. Keep the rest of the image unchanged.
```

`Run: python3 flux.py video 8H --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8H-1.jpg@0 out/keyframes/KF-8H-2.jpg@2.5`

```
Core summary: A pirate clicks a slide remote and the giant screen behind a chief executive changes to a new slogan.
Scene: A vast conference hall during a shareholder meeting. One continuous take, no cuts.
Subjects: {{KLAUS}} On the stage: {{VOSS_2026}}
Beat 1 [0.0s-2.0s]: Over-the-shoulder shot, locked off. Klaus holds the clicker pointed at the stage.
Beat 2 [2.0s-2.5s]: He presses it. The screen changes from "RECORD PROFITS" to "EQUAL SHARES".
Beat 3 [2.5s-5.0s]: Voss turns slowly to look up at the screen.
Audio:
Beat 2: one sharp click, then a gasp rippling through the hall.
Beat 3: a rising murmur from the shareholders.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
No subtitles or captions. The only text is on the screen, as described.
```

### 8I · image-to-video · 21:9 · 5 s · keyframe KF-8I

**KF-8I · 21:9 · image 1 = V-2026, image 2 = P-HALL**

`Run: python3 flux.py image KF-8I --aspect 21:9 --images out/characters/V-2026.jpg out/plates/P-HALL.jpg`

```
Image 1 is Voss. Image 2 is the setting. A medium close-up of Voss from image 1 at the podium in the hall in image 2, both hands on the lectern, a microphone in front of him. Behind him the huge screen glows with "EQUAL SHARES" in large white letters on navy, partly out of focus. He stares past the camera, very still. {{LOOK_EPIC}}
```

`Run: python3 flux.py video 8I --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8I.jpg`

```
Core summary: A chief executive at a podium says three quiet words into a live microphone.
Scene: The stage of a vast conference hall. One continuous take, no cuts.
Subjects: {{VOSS_2026}}
Beat 1 [0.0s-2.0s]: Medium close-up, slow push-in. Voss stares past the camera, motionless.
Beat 2 [2.0s-5.0s]: He speaks quietly, without raising his voice.
Audio:
Beat 2: Voss says, "This is piracy."
{{V_VOSS}} His voice comes through the hall's loudspeakers with a slight echo.
Ambience: a hushed hall, someone coughing far away.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
{{NO_SUBS}}
```

### 8J · image-to-video · 21:9 · 5 s · keyframe KF-8J

**KF-8J · 21:9 · image 1 = K-01, image 2 = A-2026, image 3 = P-HALL**

`Run: python3 flux.py image KF-8J --aspect 21:9 --images out/characters/K-01.jpg out/characters/A-2026.jpg out/plates/P-HALL.jpg`

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. A medium close-up of Klaus from image 1 standing in the centre aisle of the hall in image 3, looking toward the stage just past the camera, face composed. Anna from image 2 stands at his right shoulder, slightly out of focus. Shareholders blurred behind them. {{LOOK_EPIC}}
```

`Run: python3 flux.py video 8J --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-8J.jpg`

```
Core summary: A pirate answers an accusation of piracy with a slow smile.
Scene: The centre aisle of a vast conference hall. One continuous take, no cuts.
Subjects: {{KLAUS}} At his right shoulder: {{ANNA_2026}}
Beat 1 [0.0s-2.0s]: Medium close-up, locked off. Klaus listens, perfectly still.
Beat 2 [2.0s-3.0s]: A slow smile.
Beat 3 [3.0s-5.0s]: He speaks.
Audio:
Beat 3: Klaus says, "Finally. Something we agree on."
{{V_KLAUS}}
Ambience: a completely hushed hall, a single chair creaking.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
{{NO_SUBS}}
```

## Scene 9 — The walk

Three short clips cut together. No dialogue. If BFL moderates 9C, use the fallback, which removes the sword from the shadow.

### 9A · image-to-video · 21:9 · 5 s · keyframe KF-9A

**KF-9A · 21:9 · image 1 = K-01, image 2 = P-SQUARE**

`Run: python3 flux.py image KF-9A --aspect 21:9 --images out/characters/K-01.jpg out/plates/P-SQUARE.jpg`

```
Image 1 is Klaus. Image 2 is the setting. A medium close-up of Klaus from image 1 standing on the platform in the square in image 2 at dawn, low orange sun behind him rim-lighting his hair and beard, wind in his coat. He looks down to the right of the frame, calm. {{LOOK_1400}}
```

`Run: python3 flux.py video 9A --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-9A.jpg`

```
Core summary: A condemned captain looks down at his crew in silence.
Scene: A platform in a harbour square in medieval Hamburg at dawn, 1400. One continuous take, no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-5.0s]: Medium close-up, very slow push-in. Klaus looks down to the right of the frame. His expression softens slightly. Wind moves his hair and coat.
Audio:
Beat 1: wind across the square, gulls far away.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 9B · image-to-video · 21:9 · 5 s · keyframe KF-9B

**KF-9B · 21:9 · image 1 = A-1400, image 2 = P-SQUARE**

`Run: python3 flux.py image KF-9B --aspect 21:9 --images out/characters/A-1400.jpg out/plates/P-SQUARE.jpg`

```
Image 1 is Anna. Image 2 is the setting. A medium close-up of Anna from image 1 standing at the front of a line of sailors below the platform in the square in image 2 at dawn, looking up toward the top left of the frame. Warm low sunlight on her face. The other sailors behind her are out of focus. {{LOOK_1400}}
```

`Run: python3 flux.py video 9B --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-9B.jpg`

```
Core summary: A first mate looks up at her captain on the platform above her.
Scene: Below a platform in a harbour square in medieval Hamburg at dawn, 1400. One continuous take, no cuts.
Subjects: {{ANNA_1400}}
Beat 1 [0.0s-5.0s]: Medium close-up, locked off. Anna looks up toward the top left of the frame, steady, her eyes wet. She gives the smallest nod.
Audio:
Beat 1: wind, cloth flapping, a gull.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

### 9C · image-to-video · 21:9 · 5 s · keyframe KF-9C

**KF-9C · 21:9 · image 1 = K-01, image 2 = P-SQUARE**

`Run: python3 flux.py image KF-9C --aspect 21:9 --images out/characters/K-01.jpg out/plates/P-SQUARE.jpg`

```
Image 1 is Klaus. Image 2 is the setting. A low shot along the wooden planks of the platform in image 2 at dawn. In the centre of the frame, the salt-stained boots and the hem of the oxblood coat of Klaus from image 1, standing still. Across the planks beside him lies the long shadow of a hooded figure holding a long sword point-down; the figure itself is out of frame. No blood. {{LOOK_1400}}
```

`Run: python3 flux.py video 9C --mode i2v --aspect 21:9 --duration 5 --keyframes out/keyframes/KF-9C.jpg`

```
Core summary: On a platform at dawn, a shadow raises a sword while a man calmly takes one step forward.
Scene: The planks of a platform in a harbour square in medieval Hamburg at dawn, 1400. One continuous take, no cuts.
Subjects: The boots and coat hem of {{KLAUS}}
Beat 1 [0.0s-3.0s]: Low shot along the planks, locked off. The hooded shadow slowly lifts the sword upright. The boots do not move.
Beat 2 [3.0s-5.0s]: One boot lifts and takes a single firm step forward toward the camera. Hold on the step. Nothing else happens. No blood, no violence.
Audio:
Beat 1: wind, the creak of the planks.
Beat 2: one heavy footstep on wood.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
{{NO_SUBS}}
```

**9C fallback.** Make KF-9C without the shadow: replace the sentence about the shadow with `The planks are bare.` In the video prompt, replace beat 1 with `Beat 1 [0.0s-3.0s]: Low shot along the planks, locked off. The boots stand still. The low sun flickers as a figure out of frame passes in front of it.`

## Post-title

### PT · image-to-video · 16:9 · 8 s · keyframe KF-3A

Same keyframe as 3A.

`Run: python3 flux.py video PT --mode i2v --aspect 16:9 --duration 8 --keyframes out/keyframes/KF-3A.jpg`

```
Core summary: A deadpan documentary interview with a medieval pirate who works in a modern office.
Scene: A corporate break room. One continuous interview take with slight handheld drift, no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-2.0s]: Medium shot. Klaus listens to a question, mug in hand.
Beat 2 [2.0s-3.5s]: He looks puzzled and answers.
Beat 3 [3.5s-4.5s]: He glances through the glass wall on the right toward the executive floor.
Beat 4 [4.5s-6.5s]: He gestures at the glass wall with his mug and speaks.
Beat 5 [6.5s-8.0s]: He takes a sip from the mug.
Audio:
Beat 1: An off-screen woman behind the camera asks exactly once, "Do you ever miss being a pirate?"
Beat 2: Klaus says, "I don't understand the question."
Beat 4: Klaus says, "I'm surrounded by them."
{{V_KLAUS}} {{V_INT}}
Ambience: a humming refrigerator, a coffee machine dripping.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
{{NO_SUBS}}
```

---

# Totals

- **Stills:** 14 character images (K-01 done), 11 location plates (P-BREAK done), 38 keyframes (KF-3A done). At about $0.02 each, under $2.
- **Video:** 35 clips, 219 seconds requested for about 120 on screen. The logged drafts cost about $0.06 a second, so one draft of everything is about $13, before retakes and finals.
- **Klaus speaks in 12 clips:** 1B, 2B, 3A, 4B, 4D, 4F, 5A, 5C (voiceover), 6D, 7A, 8J, PT. If his voice drifts between them, convert them to one voice in an audio tool.
- **Order of work:** identity sheets, then costume sheets and the eleven, then plates, then keyframes in the order listed (some are edits of earlier ones), then video drafts.
- **Added in the edit:** title cards, the lower third, the widening bars in 7A, all music, the drum hit after 9C.
- **The existing `3A.draft` and `1A.draft`** were made from the v3 prompts. 1A's prompt is nearly unchanged, so its draft is still usable. 3A needs a new draft.
