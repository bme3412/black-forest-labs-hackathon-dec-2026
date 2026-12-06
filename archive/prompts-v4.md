# STÖRTEBEKER & CO. — FLUX PROMPTS

Source file. Tokens like `{{KLAUS}}` are filled in from the blocks below by `build_prompts.py`, which writes `prompts-expanded.md`. Edit descriptions here, once, then rebuild.

## Settings

| Job | Endpoint | Settings |
|---|---|---|
| Stills | `flux-3.1-image` | `mode: quality`, `resolution: fhd`, aspect ratio as stated per prompt |
| Still edits | `flux-3.1-image` | Base image first, `aspect_ratio: match_first_image` |
| Video drafts | `flux-3-video` | `draft: true`, `resolution: hd` |
| Video finals | `flux-3-video` | `mode: draft_enhance` with the kept draft's cache, `resolution: fhd` |

Rules used throughout:

- Reference images are named by position ("image 1") and always with the same words.
- Every face that speaks in a clip is in that clip's keyframe.
- Video prompts follow BFL's structure: core, scene, subjects, timed shots, audio, style.
- Download every result and draft cache as soon as it finishes.

## Blocks

<!-- BLOCKS -->
KLAUS: Klaus, a tall broad-shouldered man in his mid-forties with a weather-beaten face, dark-blond hair tied back, a short thick beard streaked with grey and a scar through his left eyebrow, wearing a long oxblood wool coat over a leather jerkin, a wide belt and salt-stained boots.
VOSS_2026: Voss, a lean man in his late fifties with silver hair swept back, pale eyes and a thin smile, wearing a navy suit and rimless glasses.
VOSS_1400: Voss, a lean man in his late fifties with silver hair swept back, pale eyes and a thin smile, wearing a dark green fur-trimmed merchant's robe and a heavy gold chain.
SABINE_2026: Sabine, a woman in her early forties with a neat blonde bob and a fixed warm smile, wearing a pastel blazer and a company lanyard.
SABINE_1400: Sabine, a woman in her early forties with a fixed warm smile, blonde hair tucked under a white linen coif, wearing a grey council robe.
ANNA_2026: Anna, a woman in her mid-thirties with dark curly hair tied up and tired intelligent eyes, wearing a mustard cardigan with reading glasses pushed up on her head.
ANNA_1400: Anna, a woman in her mid-thirties with dark curly hair under a headscarf and tired intelligent eyes, wearing a leather vest over a linen shirt.
FELIX: Felix, a man of twenty-six with slick dark hair and a very pleased expression, wearing a slim grey suit and white sneakers.
V_KLAUS: Klaus speaks in a low gravelly baritone, measured and dry, never hurried, with a faint North German accent.
V_VOSS: Voss speaks in a soft, smooth tenor, unhurried, and never raises his voice.
V_SABINE: Sabine speaks in a bright, friendly, slightly sing-song voice.
V_ANNA: Anna speaks in a dry, quiet alto.
V_INT: The interviewer is never visible and speaks from behind the camera in a calm, neutral woman's voice.
LOOK_1400: Anamorphic widescreen cinema, deep ocean blues and amber firelight, wet surfaces, heavy atmosphere, sweeping camera movement, fine film grain.
LOOK_OFFICE: Handheld documentary camera, washed-out gray and beige, flat fluorescent light, slightly awkward framing, natural skin tones.
LOOK_EPIC: Anamorphic widescreen cinema inside a modern office, low amber sunlight through glass, long shadows, sweeping camera movement, fine film grain, the same grandeur as a sea battle.
NO_MUSIC: Music: none. There is no score and no background music in this clip.
<!-- END BLOCKS -->

---

# Part 1 — The bible (stills)

## Characters

**K-01 · Klaus sheet · 16:9 · text-to-image**

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three full-body views of the same man side by side: front, three-quarter and profile. {{KLAUS}} Neutral expression, arms at his sides. Photorealistic, sharp detail on face and costume.
```

**V-ID, S-ID, A-ID · identity sheets · 16:9 · text-to-image**

Run once per character, replacing the description line.

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three head-and-shoulders views of the same person side by side: front, three-quarter and profile. [DESCRIPTION] Plain grey T-shirt, neutral expression. Photorealistic, sharp detail.
```

- V-ID: `A lean man in his late fifties with silver hair swept back, pale eyes and a thin smile.`
- S-ID: `A woman in her early forties with a neat blonde bob and a fixed warm smile.`
- A-ID: `A woman in her mid-thirties with dark curly hair tied up and tired intelligent eyes.`

**V-1400, V-2026, S-1400, S-2026, A-1400, A-2026 · costume sheets · edit of the identity sheet**

Image 1 is the identity sheet. Run once per costume.

```
Image 1 is the subject. Keep the face, hair colour, age and build of the person in image 1 exactly. Show the same person in three full-body views side by side, front, three-quarter and profile, on the same plain mid-grey background, now dressed as follows: [COSTUME]. Photorealistic, sharp detail.
```

- V-1400: `a dark green fur-trimmed medieval merchant's robe and a heavy gold chain`
- V-2026: `a navy suit, white shirt, dark tie and rimless glasses`
- S-1400: `a grey medieval council robe with her hair tucked under a white linen coif`
- S-2026: `a pastel pink blazer, white blouse and a company lanyard`
- A-1400: `a leather vest over a linen shirt, a headscarf over her curly hair, rope-burned hands`
- A-2026: `a mustard cardigan over a white shirt, reading glasses pushed up on her head, a company lanyard`

**F-2026 · Felix sheet · 16:9 · text-to-image**

```
Character reference sheet on a plain mid-grey studio background, even soft light. Three full-body views of the same man side by side: front, three-quarter and profile. {{FELIX}} Photorealistic, sharp detail.
```

**E-2026 · the eleven, office · 21:9 · image 1 = A-2026**

```
Image 1 is Anna. A line-up of eleven ordinary office workers standing shoulder to shoulder, full body, on a plain mid-grey studio background, even soft light. Anna from image 1 stands in the centre. The others include an older accountant with a grey moustache and a sweater vest, a tall IT administrator with long hair and a black hoodie, a receptionist with red glasses and a floral blouse, a heavyset analyst in a short-sleeved shirt, and six more men and women of different ages in plain business-casual clothes. Everyone wears a company lanyard. Tired, unglamorous, each face clearly distinct. Photorealistic.
```

**E-1400 · the eleven, crew · edit of E-2026**

```
Image 1 is the line-up. Keep every person's face, build, height and position in image 1 exactly. Change only their clothes: all eleven now wear worn medieval sailors' clothing in browns and greys, linen shirts, leather vests, wool caps and rope belts. The woman in the centre wears a leather vest and a headscarf. Remove all lanyards and glasses. Same plain mid-grey background.
```

## Location plates

All empty of people. Text-to-image unless stated.

**P-DECK · 21:9**

```
The open deck of a medieval single-masted cog at night in a North Sea storm, seen from amidships looking toward the bow. Rain, spray, a swinging lantern, taut ropes, a straining square sail overhead. No people. {{LOOK_1400}}
```

**P-QUARTERS · 21:9**

```
The captain's quarters of a medieval cog at night. Low timber ceiling, a heavy wooden table, candles, charts pinned to the wall, a small leaded window. No people. {{LOOK_1400}}
```

**P-SQUARE · 21:9**

```
A harbour square in medieval Hamburg at dawn. A bare raised wooden platform in the centre, timber-framed houses and ships' masts behind it, mist, a low orange sun. No people, no weapons. {{LOOK_1400}}
```

**P-OFFICE-DAY · 16:9**

```
A modern open-plan corporate office in daytime. Rows of grey cubicles, beige carpet, fluorescent ceiling panels, a filing cabinet beside the nearest cubicle, a printer in the distance. No people. {{LOOK_OFFICE}}
```

**P-OFFICE-NIGHT · edit of P-OFFICE-DAY**

```
Image 1 is the office. Keep the room, furniture and camera position in image 1 exactly. Change the time to night: ceiling lights off, dark windows, one desk lamp lit on the nearest cubicle.
```

**P-BREAK · 16:9**

```
A corporate break room. A single chair facing the camera, a motivational poster on the wall behind it reading "Together, we achieve more.", a coffee machine, a whiteboard on the left wall, and on the right a glass wall looking onto an executive floor. No people. {{LOOK_OFFICE}}
```

**P-BOARD · 16:9**

```
An executive boardroom with glass walls high above Hamburg harbour. A long dark table, leather chairs, a large blank wall screen at the far end. Cool daylight. No people. {{LOOK_OFFICE}}
```

**P-HR · 16:9**

```
A small human resources office. A tidy white desk, two chairs facing each other across it, a potted plant, a box of tissues, a framed print of a sunrise. Soft daylight. No people. {{LOOK_OFFICE}}
```

**P-CORRIDOR · 21:9**

```
A long executive corridor in a corporate headquarters, perfectly symmetrical, seen from a low angle down its centre. Polished floor, glass offices on both sides, low amber sunlight streaming in from the far end. No people. {{LOOK_EPIC}}
```

**P-HALL · 21:9**

```
A vast modern conference hall set for a shareholder meeting, seen from the stage toward tall double doors at the back. Hundreds of empty seats, a podium with a microphone in the foreground, a huge blank screen. No people. {{LOOK_EPIC}}
```

---

# Part 2 — Clips

Clips follow `script-v4.md`. Each clip ID starts with its scene number. Each clip lists its keyframe prompt, then its video prompt.

## Scene 1

### 1A · text-to-video · 21:9 · 6 s

```
Core: A medieval cog bursts out of the darkness in a violent North Sea storm.
Scene: Open sea at night, 1400. Black water, rain, lightning.
Shots:
0–3 s: Black frame. A flash of lightning reveals a single-masted medieval cog driving bow-first through spray toward the camera, its square sail straining.
3–6 s: Hard cut to an extreme wide shot. The same ship climbs the face of an enormous wave and looks tiny against it.
Audio:
Ambience: storm wind, crashing waves, rolling thunder.
Effects: creaking timber, straining rope, canvas snapping.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

### 1B · image-to-video · 21:9 · 8 s · keyframes KF-1B at start, KF-1B-END at end

**KF-1B · 21:9 · image 1 = K-01, image 2 = A-1400, image 3 = P-DECK**

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. A low-angle medium close-up of Klaus from image 1 standing at the bow of the ship in image 3, rain running down his face, his oxblood coat billowing, mouth closed, eyes on the horizon. Behind his left shoulder and slightly out of focus stands Anna from image 2. {{LOOK_1400}}
```

**KF-1B-END · edit of KF-1B**

```
Image 1 is the bow shot. Keep the framing, the ship, the storm and the position of the man's face in image 1 exactly. He now holds a sword raised high above his head in his right fist, and his mouth is open in mid-shout. The woman behind his shoulder is unchanged.
```

```
Core: A pirate captain stands at the bow in a storm, thinks, then raises his sword and begins a rousing speech to his crew that is cut off mid-sentence.
Scene: The bow of a medieval cog at night in a storm, 1400. One continuous shot.
Subjects: {{KLAUS}} Behind him: {{ANNA_1400}}
Shots:
0–3 s: Hold on Klaus's face. His mouth stays closed. Rain runs down his face.
3–5 s: Klaus draws his sword and raises it high in his right fist.
5–8 s: Sword raised, Klaus speaks on camera. He is cut off in the middle of the sentence.
Audio:
Voiceover, Klaus, 0–3 s, mouth closed: "I have robbed the richest merchants in Europe."
Dialogue, Klaus, on camera, 5–8 s, at full voice, rousing: "Hear me, all of you! Today, we—"
{{V_KLAUS}}
Ambience: storm wind, waves against the hull.
Effects: a sword drawn from its scabbard at 3 s.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

## Scene 2

### 2A · image-to-video · 16:9 · 8 s · keyframe KF-2A

**KF-2A · 16:9 · image 1 = S-2026**

```
Image 1 is Sabine. A full-frame webcam view of Sabine from image 1 on a video call, head and shoulders, looking into the lens with a patient smile. Slight wide-angle webcam distortion, a blurred meeting room behind her, flat office light.
```

```
Core: A cheerful HR manager on a video call tells a colleague he is on mute, then carries on with the meeting.
Scene: A webcam view of a woman in a meeting room. The camera is locked off.
Subjects: {{SABINE_2026}}
Shots:
0–2 s: Sabine leans slightly toward the lens and speaks.
2–5 s: She waits, smiling.
5–8 s: She brightens and speaks briskly.
Audio:
Dialogue, Sabine, on camera, 0–2 s: "Klaus? You're on mute."
Dialogue, Sabine, on camera, 5–8 s: "Perfect. Let's circle back on the action items."
{{V_SABINE}} Her voice has the thin, compressed sound of a laptop speaker.
Ambience: quiet room tone.
{{NO_MUSIC}}
Style: Webcam footage, flat light, slight compression.
```

### 2B · image-to-video · 16:9 · 6 s · keyframe KF-2B

**KF-2B · edit of KF-1B-END, then cropped to 16:9 around Klaus · image 2 = A-2026, image 3 = P-OFFICE-DAY**

```
Image 1 is the ship shot. Image 2 is Anna in modern clothes. Image 3 is the office. Keep the framing and the position, pose, face and clothes of the man in image 1 exactly, including his raised right fist. Replace the sword in his fist with a black computer mouse, its cable hanging down to a desk. His mouth is now closed. Replace the ship and the storm with the office in image 3: he stands at the nearest cubicle in front of a monitor showing a video call grid, and a sword leans against the filing cabinet beside him. Replace the woman behind his shoulder with Anna from image 2, seated at the next desk, typing and not looking at him. Dry hair, dry clothes, flat fluorescent light.
```

```
Core: A medieval pirate in a modern office holds a computer mouse in the air like a sword until a colleague unmutes him, then looks into the camera.
Scene: An open-plan corporate office in daytime. One continuous shot.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Shots:
0–2 s: Klaus stands frozen with the mouse raised in his fist. Without looking up from her own screen, Anna reaches across and taps one key on his keyboard.
2–4 s: Klaus lowers his fist, leans toward the monitor and speaks.
4–6 s: Klaus slowly turns his head and looks straight into the camera lens, expressionless.
Audio:
Dialogue, Klaus, on camera, 2–4 s: "Can you hear me now?"
{{V_KLAUS}}
Ambience: fluorescent hum, keyboards, a distant printer.
Effects: one key tap at 1 s.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

## Scene 3 and post-title

### 3A · image-to-video · 16:9 · 8 s · keyframe KF-3A

**KF-3A · 16:9 · image 1 = K-01, image 2 = P-BREAK**

```
Image 1 is Klaus. Image 2 is the setting. A documentary interview shot of Klaus from image 1 seated in the chair in image 2, facing just off camera, holding a white coffee mug printed with "HANSA GLOBAL". The poster reading "Together, we achieve more." is visible above his head and the glass wall to the executive floor is on the right. Medium shot. {{LOOK_OFFICE}}
```

```
Core: A deadpan documentary interview with a medieval pirate who works in a modern office.
Scene: A corporate break room. One continuous interview shot with slight handheld movement. No cuts.
Subjects: {{KLAUS}}
Shots:
0–2 s: Klaus listens to a question.
2–3 s: Klaus answers with one word.
3–5 s: He listens to a second question.
5–6 s: A beat. He does not move.
6–8 s: He answers with one word.
Audio:
Off-screen voice, the interviewer, 0–2 s: "What did you do before this?"
Dialogue, Klaus, on camera, 2–3 s: "Acquisitions."
Off-screen voice, the interviewer, 3–5 s: "Hostile?"
Dialogue, Klaus, on camera, 6–8 s: "Exclusively."
{{V_KLAUS}} {{V_INT}}
Ambience: a humming refrigerator, a coffee machine dripping.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

### 3B · image-to-video · 21:9 · 5 s · keyframe KF-3B

**KF-3B · 21:9 · image 1 = K-01, image 2 = V-1400**

```
Image 1 is Klaus. Image 2 is Voss. A wide shot across the deck of a medieval merchant ship in daylight, thick smoke drifting. Klaus from image 1 swings in on a rope at the centre of the frame, sword in hand, with a dozen sailors climbing over the rail behind him and grappling hooks in the air. In the right foreground Voss from image 2 clutches an iron-bound strongbox to his chest, terrified. No blood. {{LOOK_1400}}
```

```
Core: Pirates board a merchant ship through smoke while a terrified merchant clutches his strongbox.
Scene: The deck of a medieval merchant ship at sea in daylight, 1400.
Subjects: {{KLAUS}} In the foreground: {{VOSS_1400}}
Shots:
0–5 s: One wide shot. Klaus lands on the deck from the rope. Sailors pour over the rail behind him. Voss backs away holding the strongbox. No blood, no wounds.
Audio:
Ambience: shouting men, wind, waves.
Effects: grappling hooks biting into wood, boots hitting the deck.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

### 3C · image-to-video · 16:9 · 6 s · keyframe KF-3A

Post-title scene. Uses the same keyframe as 3A.

```
Core: A deadpan documentary interview with a medieval pirate who works in a modern office.
Scene: A corporate break room. One continuous interview shot with slight handheld movement. No cuts.
Subjects: {{KLAUS}}
Shots:
0–2 s: Klaus listens to a question.
2–5 s: He glances through the glass wall on the right, then speaks.
5–6 s: He takes a sip from his mug.
Audio:
Off-screen voice, the interviewer, 0–2 s: "Do you miss being a pirate?"
Dialogue, Klaus, on camera, 3–5 s: "I'm surrounded by them."
{{V_KLAUS}} {{V_INT}}
Ambience: a humming refrigerator, a coffee machine dripping.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

## Scene 4

### 4A · image-to-video · 16:9 · 8 s · keyframes KF-4A-1 at 0 s, KF-4A-2 at 4 s

**KF-4A-1 · 16:9 · image 1 = V-2026, image 2 = P-BOARD**

```
Image 1 is Voss. Image 2 is the setting. Voss from image 1 stands beside the wall screen in the boardroom in image 2, holding a slide clicker, facing a table of seated executives seen from behind. The screen shows a clean corporate slide with the text "RECORD PROFITS" and below it "€2.4 BILLION". Medium wide shot. {{LOOK_OFFICE}}
```

**KF-4A-2 · edit of KF-4A-1**

```
Image 1 is the boardroom shot. Keep everything in image 1 exactly as it is. Change only the text on the wall screen so that it reads "WORKFORCE OPTIMIZATION".
```

```
Core: A chief executive presents record profits, then clicks to a slide about job cuts.
Scene: A glass-walled executive boardroom above Hamburg harbour. One continuous shot.
Subjects: {{VOSS_2026}}
Shots:
0–3 s: Voss gestures at the slide reading "RECORD PROFITS €2.4 BILLION" and speaks.
3–4 s: Voss presses the clicker. The slide changes to "WORKFORCE OPTIMIZATION".
4–8 s: Voss turns back to the table and speaks, calm and pleasant.
Audio:
Dialogue, Voss, on camera, 0–2 s: "Record profits."
Dialogue, Voss, on camera, 4–8 s: "So. Difficult decisions on headcount."
{{V_VOSS}}
Ambience: air conditioning.
Effects: one click at 3 s.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

### 4B · image-to-video · 16:9 · 5 s · keyframe KF-4B

**KF-4B · 16:9 · image 1 = K-01, image 2 = V-2026, image 3 = P-BOARD**

```
Image 1 is Klaus. Image 2 is Voss. Image 3 is the setting. In the boardroom in image 3, Klaus from image 1 sits at the near end of the long table in the left foreground, his hand raised like a schoolboy, his face turned three-quarters toward the camera. Voss from image 2 stands at the far end of the table on the right, facing him. Executives in suits sit between them and stare at their notepads. {{LOOK_OFFICE}}
```

```
Core: A pirate with his hand raised sincerely questions a chief executive about job cuts.
Scene: A glass-walled executive boardroom above Hamburg harbour. One continuous shot.
Subjects: {{KLAUS}} At the far end of the table: {{VOSS_2026}}
Shots:
0–5 s: Klaus keeps his hand raised and speaks sincerely toward Voss. Voss listens and says nothing.
Audio:
Dialogue, Klaus, on camera, 0–5 s: "The voyage was profitable. Why abandon the crew?"
{{V_KLAUS}}
Ambience: air conditioning, a chair creaking.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

### 4C · image-to-video · 16:9 · 5 s · keyframe KF-4C

**KF-4C · 16:9 · image 1 = V-2026, image 2 = P-BOARD**

```
Image 1 is Voss. Image 2 is the setting. A medium close-up of Voss from image 1 standing at the far end of the table in the boardroom in image 2, one hand resting on a chair back, a thin smile, looking just past the camera. The glass wall and the harbour are behind him. {{LOOK_OFFICE}}
```

```
Core: A chief executive answers a hard question with a smooth euphemism.
Scene: A glass-walled executive boardroom above Hamburg harbour. One continuous shot.
Subjects: {{VOSS_2026}}
Shots:
0–5 s: Voss answers smoothly with a thin smile and does not move.
Audio:
Dialogue, Voss, on camera, 0–5 s: "We're not abandoning anyone. We're rightsizing."
{{V_VOSS}}
Ambience: air conditioning.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

### 4D · image-to-video · 21:9 · 5 s · keyframes KF-4D at start, KF-4D-END at end

Hands only. Klaus's line here is a voiceover and plays where it is generated.

**KF-4D · 21:9 · image 1 = P-QUARTERS**

```
Image 1 is the setting. A close shot of the wooden table in the cabin in image 1, lit by candles. An open iron-bound chest full of gold coins sits at the left of the frame. A man's weathered hands in oxblood wool sleeves rest on the table beside small equal piles of coins. No faces. {{LOOK_1400}}
```

**KF-4D-END · edit of KF-4D**

```
Image 1 is the table shot. Keep the table, the chest, the piles of coins and the candlelight in image 1 exactly. In the exact centre of the frame, the man's right hand now presses a single gold coin into the small open palm of a ship's boy, whose hand enters from the right. No faces.
```

```
Core: A captain shares out gold in exactly equal piles and presses a coin into a ship's boy's hand.
Scene: The candlelit captain's quarters of a medieval cog at night, 1400. Hands only, no faces.
Shots:
0–3 s: Close on the table. A man's weathered hands in oxblood wool sleeves slide coins from the chest into equal piles.
3–5 s: The man's right hand presses one coin into a ship's boy's small open palm in the centre of the frame and holds it there.
Audio:
Voiceover, Klaus, 0–3 s: "Even amongst thieves, we had standards."
{{V_KLAUS}}
Ambience: creaking hull, candle flames.
Effects: coins clinking on wood.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

## Scene 5

### 5A · image-to-video · 16:9 · 5 s · keyframes KF-5A-1 at start, KF-5A-2 at end

Voss's face is in the end keyframe, not the start keyframe, so that the clip can open on the hands.

**KF-5A-1 · edit of KF-4D-END, then cropped to 16:9 around the hands**

```
Image 1 is the coin shot. Keep the framing and the position of the two hands in the centre of image 1 exactly. Replace them with two men's hands gripped in a handshake: on the left a lean older hand with a navy suit cuff and a white shirt cuff, on the right a younger hand with a slim grey suit cuff. Replace the table and the cabin with the blurred background of a fluorescent-lit open-plan office.
```

**KF-5A-2 · 16:9 · image 1 = V-2026, image 2 = F-2026, image 3 = P-OFFICE-DAY**

```
Image 1 is Voss. Image 2 is Felix. Image 3 is the setting. In the office in image 3, Voss from image 1 shakes hands with Felix from image 2 in the aisle between the cubicles, their clasped hands in the centre of the frame. Voss faces the room. Felix grins. Office workers stand at their desks around them, unsure whether to clap. Medium wide shot. {{LOOK_OFFICE}}
```

```
Core: A handshake in close-up widens to show a chief executive introducing a very young, very pleased new executive to the office.
Scene: An open-plan corporate office in daytime. One continuous shot.
Subjects: {{VOSS_2026}} Beside him: {{FELIX}}
Shots:
0–1 s: Close on the handshake.
1–5 s: The camera pulls back to a medium wide shot of Voss and Felix, still shaking hands. Voss speaks to the room. Felix beams.
Audio:
Dialogue, Voss, on camera, 2–5 s: "Felix. Our new Head of Strategy."
{{V_VOSS}}
Ambience: fluorescent hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

### 5B · image-to-video · 16:9 · 8 s · keyframe KF-5B

**KF-5B · 16:9 · image 1 = K-01, image 2 = A-2026, image 3 = P-OFFICE-DAY**

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. In the office in image 3, Klaus from image 1 and Anna from image 2 stand side by side behind a cubicle wall, both looking off to the right at something across the room. Klaus has his arms folded. Anna holds a folder. Medium two-shot, both faces clearly visible. {{LOOK_OFFICE}}
```

```
Core: Two colleagues watch an announcement across the office and comment under their breath.
Scene: An open-plan corporate office in daytime. One continuous two-shot.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Shots:
0–3 s: Klaus watches across the room and asks his question without turning his head.
3–5 s: Anna answers flatly, also without turning.
5–8 s: Klaus nods slowly, then speaks.
Audio:
Dialogue, Klaus, on camera, 0–3 s: "Has he commanded a ship?"
Dialogue, Anna, on camera, 3–5 s: "His father's on the board."
Dialogue, Klaus, on camera, 6–8 s: "Ah. A monarchy."
{{V_KLAUS}} {{V_ANNA}}
Ambience: fluorescent hum, keyboards.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

## Scene 6

### 6A · image-to-video · 16:9 · 7 s · keyframe KF-6A

**KF-6A · 16:9 · image 1 = K-01, image 2 = A-2026, image 3 = P-OFFICE-NIGHT**

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. In the dark office in image 3, Klaus from image 1 sits at his desk in the pool of light from the desk lamp. Anna from image 2 stands beside him and lays a printed list of names on the desk. Both faces are lit by the lamp and clearly visible. Medium shot. {{LOOK_OFFICE}}
```

```
Core: Late at night an accountant shows a pirate a list of colleagues who are about to be blamed.
Scene: An empty open-plan office at night, lit by one desk lamp. One continuous shot.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Shots:
0–4 s: Anna lays the printout under the lamp and speaks quietly.
4–7 s: Klaus runs a finger down the list of names and speaks.
Audio:
Dialogue, Anna, on camera, 0–4 s: "They took the bonuses. We take the blame."
Dialogue, Klaus, on camera, 5–7 s: "Eleven."
{{V_KLAUS}} {{V_ANNA}}
Ambience: a computer fan, a vacuum cleaner far away.
Effects: paper sliding on a desk.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

### 6B · image-to-video · 21:9 · 6 s · keyframe KF-6B

Shown cropped to 16:9 until "A mutiny.", then opened to full width in the edit.

**KF-6B · 21:9 · image 1 = K-01, image 2 = A-2026, image 3 = P-OFFICE-NIGHT**

```
Image 1 is Klaus. Image 2 is Anna. Image 3 is the setting. In the dark office in image 3, Klaus from image 1 sits at his desk in the pool of light from the desk lamp, looking down at a printed list of names. Anna from image 2 stands beside him, looking at him. Both faces are lit by the lamp and clearly visible. Keep Klaus and Anna within the middle of the frame. Medium shot. {{LOOK_OFFICE}}
```

```
Core: An accountant asks a pirate whether he means a formal grievance, and he proposes a mutiny.
Scene: An empty open-plan office at night, lit by one desk lamp. One continuous shot.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}}
Shots:
0–3 s: Anna speaks, doubtful. Klaus keeps his eyes on the list.
3–6 s: Klaus raises his eyes from the list and speaks.
Audio:
Dialogue, Anna, on camera, 0–3 s: "A formal grievance?"
Dialogue, Klaus, on camera, 4–6 s: "A mutiny."
{{V_KLAUS}} {{V_ANNA}}
Ambience: a computer fan.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}}
```

## Scene 7

7A to 7F are 21:9 with no dialogue. Each office keyframe is an edit of its 1400 twin.

### 7A · image-to-video · 5 s · keyframe KF-7A

**KF-7A · 21:9 · text-to-image**

```
A fleet of medieval cogs seen head-on at dawn, arranged in even ranks receding to the horizon like a grid. On every ship a square sail is halfway up its mast. Perfectly symmetrical composition, vanishing point in the centre. {{LOOK_1400}}
```

```
Core: A pirate fleet raises its sails as one.
Scene: Open sea at dawn, 1400.
Shots:
0–5 s: One symmetrical wide shot. On every ship the square sail rises to the top of the mast at the same moment and fills with wind.
Audio:
Ambience: wind, water.
Effects: canvas unfurling, ropes running, a ship's bell.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

### 7B · image-to-video · 5 s · keyframe KF-7B

**KF-7B · edit of KF-7A · image 2 = P-OFFICE-DAY**

```
Image 1 is the fleet. Image 2 is the office. Keep the composition, vanishing point, spacing and horizon line of image 1 exactly. Replace every ship with a grey office cubicle from image 2 and every half-raised sail with an office worker halfway out of their chair. Replace the sea with beige carpet and the sky with a ceiling of fluorescent panels. Low amber sunlight from the left.
```

```
Core: An entire office stands up at the same moment.
Scene: An open-plan corporate office, low sunlight.
Shots:
0–5 s: One symmetrical wide shot. In every cubicle an office worker rises to their feet at the same moment and turns to face the camera.
Audio:
Ambience: fluorescent hum.
Effects: dozens of office chairs rolling back at once.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
```

### 7C · image-to-video · 5 s · keyframe KF-7C

**KF-7C · 21:9 · text-to-image**

```
The massive iron-studded wooden gates of a medieval harbour fortress, seen head-on and perfectly symmetrical, closed, with a thin line of bright light down the central seam. Torches on both sides. {{LOOK_1400}}
```

```
Core: Fortress gates grind open.
Scene: The gates of a medieval harbour fortress, 1400.
Shots:
0–5 s: One symmetrical shot. The two gates swing slowly apart from the centre and bright light floods through the gap.
Audio:
Effects: heavy timber and iron grinding, chains running.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

### 7D · image-to-video · 5 s · keyframe KF-7D

**KF-7D · edit of KF-7C**

```
Image 1 is the gates. Keep the framing, symmetry and the bright central seam of image 1 exactly. Replace the wooden gates with tall brushed-steel executive elevator doors set in a marble wall. Replace the torches with two wall lights.
```

```
Core: Executive elevator doors slide open.
Scene: An elevator lobby on the executive floor of a corporate headquarters.
Shots:
0–5 s: One symmetrical shot. The steel doors slide apart from the centre and bright amber light floods through the gap.
Audio:
Effects: an elevator chime, doors sliding.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
```

### 7E · image-to-video · 5 s · keyframe KF-7E

**KF-7E · 21:9 · image 1 = K-01, image 2 = E-1400, image 3 = P-DECK**

```
Image 1 is Klaus. Image 2 is the crew of eleven. Image 3 is the setting. A low-angle symmetrical shot down the centre of the deck in image 3. Klaus from image 1 strides straight toward the camera in the centre of the frame. The eleven sailors from image 2 follow in a V formation behind him. Smoke and wind, coats and hair blowing. {{LOOK_1400}}
```

```
Core: A pirate captain leads his crew across the deck toward the camera.
Scene: The deck of a medieval cog in wind and smoke, 1400.
Subjects: {{KLAUS}} Behind him, eleven sailors.
Shots:
0–5 s: One low symmetrical shot in slow motion. Klaus and the crew walk straight toward the camera. The camera pulls back at their pace.
Audio:
Ambience: wind.
Effects: boots on wet timber, steel jangling.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

### 7F · image-to-video · 5 s · keyframe KF-7F

**KF-7F · edit of KF-7E · image 2 = E-2026, image 3 = P-CORRIDOR**

```
Image 1 is the deck shot. Image 2 is the group of eleven office workers. Image 3 is the corridor. Keep the framing, the low angle and the position and pose of every figure in image 1 exactly. Keep the man in the centre exactly as he is. Replace the eleven sailors behind him with the eleven office workers from image 2, in the same positions, their lanyards swinging. Replace the ship's deck with the corridor from image 3.
```

```
Core: A pirate leads eleven office workers down an executive corridor like a boarding party.
Scene: A long executive corridor, low amber sunlight.
Subjects: {{KLAUS}} Behind him, eleven office workers in business-casual clothes.
Shots:
0–5 s: One low symmetrical shot in slow motion. Klaus and the office workers walk straight toward the camera. Lanyards swing. The camera pulls back at their pace.
Audio:
Effects: many footsteps on a polished floor, lanyards and keycards clicking.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
```

### 7G · image-to-video · 21:9 · 5 s · keyframe KF-7G

**KF-7G · 21:9 · image 1 = V-2026, image 2 = P-HALL**

```
Image 1 is Voss. Image 2 is the setting. A medium close-up of Voss from image 1 at the podium in the hall in image 2, both hands on the lectern, a microphone in front of him, a huge screen glowing behind him. He stares past the camera, very still. {{LOOK_EPIC}}
```

```
Core: A chief executive at a podium says three quiet words into a live microphone.
Scene: The stage of a vast conference hall.
Subjects: {{VOSS_2026}}
Shots:
0–2 s: Voss stares past the camera, motionless.
2–5 s: He speaks quietly, without raising his voice.
Audio:
Dialogue, Voss, on camera, 2–5 s: "This is piracy."
{{V_VOSS}} His voice echoes through the hall's loudspeakers.
Ambience: a silent hall.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
```

### 7H · image-to-video · 21:9 · 8 s · keyframe KF-7H

**KF-7H · 21:9 · image 1 = K-01, image 2 = E-2026, image 3 = P-HALL**

```
Image 1 is Klaus. Image 2 is the group of eleven office workers. Image 3 is the setting. The hall in image 3, now full of seated shareholders seen from behind. The tall double doors at the back stand open with light pouring through. Klaus from image 1 stands in the doorway in the centre of the frame, with the eleven office workers from image 2 behind him. {{LOOK_EPIC}}
```

```
Core: A pirate and eleven office workers walk into a shareholder meeting, and he answers an accusation with a smile.
Scene: A vast conference hall during a shareholder meeting.
Subjects: {{KLAUS}} Behind him, eleven office workers.
Shots:
0–3 s: Wide. Klaus and the office workers walk down the centre aisle toward the camera. Shareholders turn in their seats.
3–5 s: Medium close-up of Klaus. He stops and listens to someone on the stage. He says nothing.
5–8 s: The same close-up. A slow smile. He speaks.
Audio:
Dialogue, Klaus, on camera, 6–8 s: "Finally. Something we agree on."
{{V_KLAUS}}
Ambience: the murmur of a large audience from 0 to 3 s, then complete quiet.
Effects: footsteps in the aisle.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
```

## Scene 8

### 8A · image-to-video · 21:9 · 5 s · keyframe KF-8A

**KF-8A · 21:9 · image 1 = P-SQUARE**

```
Image 1 is the setting. The square in image 1, now filled with a huge silent crowd seen from behind. On the platform stands the black silhouette of a tall man in a long coat against the rising sun. Below the platform eleven men stand in a single line, also in silhouette. No weapons anywhere in the frame. {{LOOK_1400}}
```

```
Core: A condemned captain stands in silhouette before a silent crowd at dawn.
Scene: A harbour square in medieval Hamburg at sunrise, 1400.
Shots:
0–5 s: One wide shot. The camera rises slowly over the heads of the crowd toward the silhouette on the platform. Nobody moves. No weapons are visible.
Audio:
Ambience: wind, gulls.
Effects: one distant church bell.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

### 8B · image-to-video · 21:9 · 6 s · keyframe KF-8B

**KF-8B · 21:9 · image 1 = S-1400, image 2 = P-SQUARE**

```
Image 1 is Sabine. Image 2 is the setting. A frontal medium shot of Sabine from image 1 in the exact centre of the frame, standing in the square in image 2 with the dawn sky behind her. She holds an unrolled parchment in both hands at chest height and smiles warmly at the camera. {{LOOK_1400}}
```

```
Core: A smiling council official reads out a single mercy.
Scene: A harbour square in medieval Hamburg at sunrise, 1400. One continuous frontal shot.
Subjects: {{SABINE_1400}}
Shots:
0–6 s: Sabine looks up from the parchment into the camera and speaks pleasantly, as if announcing good news.
Audio:
Dialogue, Sabine, on camera, 1–5 s: "Every man you walk past goes free."
{{V_SABINE}}
Ambience: wind, gulls.
{{NO_MUSIC}}
Style: {{LOOK_1400}}
```

### 8C · image-to-video · 21:9 · 5 s · keyframe KF-8C

**KF-8C · edit of KF-8B · image 2 = S-2026, image 3 = P-HR**

```
Image 1 is the official. Image 2 is Sabine in modern clothes. Image 3 is the office. Keep the framing, the position of the woman and her expression in image 1 exactly. Dress her as in image 2. Seat her behind the desk in the office in image 3. Replace the parchment with a single printed letter that she holds flat on the desk with both hands.
```

```
Core: A smiling HR manager slides a letter across a desk.
Scene: A small human resources office. One continuous frontal shot.
Subjects: {{SABINE_2026}}
Shots:
0–2 s: Sabine slides the letter across the desk toward the camera.
2–5 s: She speaks warmly.
Audio:
Dialogue, Sabine, on camera, 2–5 s: "A generous exit package. For you."
{{V_SABINE}}
Ambience: quiet room tone, a wall clock ticking.
Effects: paper sliding on a desk.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
```

### 8D · image-to-video · 21:9 · 8 s · keyframes KF-8D-1 at start, KF-8D-2 at end

**KF-8D-1 · 21:9 · image 1 = K-01, image 2 = P-HR**

```
Image 1 is Klaus. Image 2 is the setting. A frontal medium shot of Klaus from image 1 seated in the visitor's chair in the office in image 2, in the exact centre of the frame, looking down at a letter on the desk in front of him. {{LOOK_EPIC}}
```

**KF-8D-2 · edit of KF-8D-1**

```
Image 1 is the seated shot. Keep the room, the camera position and the man's face and clothes in image 1 exactly. He is now standing at full height behind the chair, looking straight into the camera. The letter lies untouched on the desk.
```

```
Core: A pirate reads a termination letter, asks about his crew, gets no answer and stands up.
Scene: A small human resources office. One continuous frontal shot.
Subjects: {{KLAUS}}
Shots:
0–2 s: Klaus looks down at the letter.
2–4 s: He raises his eyes to the camera and speaks quietly.
4–6 s: Silence. He does not move.
6–8 s: He stands up slowly to his full height.
Audio:
Dialogue, Klaus, on camera, 2–4 s: "And my crew?"
{{V_KLAUS}}
Ambience: quiet room tone, a wall clock ticking.
Effects: a chair pushed back at 6 s.
{{NO_MUSIC}}
Style: {{LOOK_EPIC}}
```

---

# Totals

- Stills: 13 character images, 10 location plates, 30 keyframes.
- Video: 27 clips, 163 seconds requested.
- Klaus speaks in eleven clips: 1B, 2B, 3A, 3C, 4B, 4D (voiceover only), 5B, 6A, 6B, 7H, 8D.
- Added in the edit: title cards, lower third, the widening bars in 6B, the final footstep, all music.
