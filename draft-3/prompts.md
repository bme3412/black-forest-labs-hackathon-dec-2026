# STÖRTEBEKER & CO. — FLUX PROMPTS (draft 3 · v8 opening)

Source file for `draft-3/scene-1.md` (Scenes 1 and 2 only). Build with `python3 build_prompts.py draft-3`, run with `python3 flux.py --draft draft-3 --scene scene-1 ...`. Blocks are copied word for word from `draft-2/prompts.md`.

Reused as they are: 1A and 1B (draft 1), 1C take 2, 2C take 1 and 2E take 1 (draft 2). Shot names below are draft 3's own.

Continuity rules for this scene:
- **Opening rewrite (10 Dec):** the call tile is now 2T (KF-2T, an edit of 1C at the cut's out point, 21:9, cropped to 16:9 in the edit). There is no mute icon and no arm: 2A, 2B and 2AN are no longer cut in. See "Opening, beats 1a–1b" below.
- (Earlier) Klaus's call tile was built from the last frame of 1C take 2 (`GRAB-1C-t2-last.jpg`), padded to 16:9 so his face keeps its size and position.
- Every tile of Klaus is an edit of KF-2A. The wide is an edit of draft 2's KF-2B master.
- Anna is on the left and Klaus on the right, in the tiles and in the wide. Her cardigan is mustard.
- The mute icon, tile frames, names and Sabine's voice are added in the edit.
- **Klaus's voice (changed 10 Dec):** Ralf Eisend from the ElevenLabs library, one v3 read per scene (`tools/voice.py` READS). Before that (9 Dec): every line he speaks in draft 3 was in ElevenLabs' George voice. `draft-3/tools/voice.py` converts his own performance in each clip (speech-to-speech), so FLUX's delivery and lip sync stay; only a line FLUX garbles is read fresh and fitted to his mouth. Takes are judged on picture, mouth timing and delivery, not on the sound of the voice.

## Blocks

<!-- BLOCKS -->
KLAUS: Klaus, a tall broad-shouldered man in his mid-forties with a weather-beaten face, dark-blond hair tied back, a short thick beard streaked with grey and a scar through his left eyebrow, wearing a long oxblood wool coat over a leather jerkin, a wide belt and salt-stained boots. Klaus is a living Old Master oil painting: thick visible brushstrokes, warm amber varnish, fine craquelure and Rembrandt chiaroscuro on his face, lit by his own candle-warm light wherever he stands.
SABINE_2026: Sabine, a woman in her early forties with a neat blonde bob and a fixed warm smile, wearing a pastel pink blazer and a company lanyard.
ANNA_2026: Anna, a woman in her mid-thirties with a round freckled face, a wide slightly crooked nose, heavy dark eyebrows, a small gap between her front teeth, dark curly hair tied up and tired intelligent eyes, wearing a mustard cardigan with reading glasses pushed up on her head.
V_KLAUS: Klaus's voice: a low, gravelly baritone with a faint North German accent, recorded close to the microphone. He speaks slowly and flatly, like a sea captain stating facts, and only raises his voice where the prompt says he shouts.
V_ANNA: Anna's voice: a quiet, dry alto, flat and tired, like an accountant at the end of a double shift.
LOOK_OFFICE: Photorealistic handheld documentary footage, like a real workplace mockumentary. A lived-in Hamburg office: cluttered desks, coffee cups, sticky notes, tangled cables, real faces with natural skin texture, neutral fluorescent light mixed with grey northern daylight, and through the windows the cranes of Hamburg harbour and red-brick warehouses. Slightly awkward framing.
PAINT_IN_OFFICE: Klaus is the only painted thing in the frame, and he stays an oil painting in every single frame of the shot: his face, hands and coat always show thick brushstrokes and amber varnish, never photographic skin. Everything and everyone else is fully photorealistic, like a real photograph, and nobody reacts to him. He casts a real shadow on the real floor.
NO_MUSIC: Music: none. No score and no background music.
NO_SUBS: No subtitles, no captions, and no on-screen text other than what is described above.
PAINT_SPREAD: The oil paint spreads outward from Klaus like wet paint soaking through canvas, turning the photographic room into a painting stroke by stroke, from the centre of the frame to the edges, until the whole frame is painted.
VOSS_2026: Voss, a lean man in his late fifties with silver hair swept back, pale eyes and a thin smile, wearing a navy suit and rimless glasses.
FELIX_2026: Felix, a man of twenty-six with slick dark hair and a very pleased grin, wearing a slim grey suit and white sneakers.
V_VOSS: Voss's voice: a soft, smooth tenor, like a chairman reading prepared remarks at a press conference. Quiet, pleasant, never raised.
ANNA_1400: Anna, a woman in her mid-thirties with a round freckled face, a wide slightly crooked nose, heavy dark eyebrows, a small gap between her front teeth, dark curly hair under a headscarf and tired intelligent eyes, wearing a leather vest over a linen shirt.
ELEVEN_1400: eleven weathered sailors in worn linen shirts, leather vests and wool hoods, men and women of different ages, Anna among them.
LOOK_1400: A moving Old Master oil painting brought to life at epic scale: Flemish and Dutch chiaroscuro, thick visible brushstrokes, warm amber varnish and fine craquelure, deep North Sea greys and blues lit by candle, fire and storm light, sweeping camera movement. Grounded Hanseatic detail of the year 1400: single-mast cogs with one square sail, wool hoods and cloaks, timber and rope.
ELEVEN_2026: eleven tired office workers in plain business-casual clothes and company lanyards, men and women of different ages, Anna among them.
<!-- END BLOCKS -->

## Opening, beats 1a–1b (10 Dec rewrite of `scene-1.md`)

The legend gets a raid and the crew's roar; the reveal is the roar stopping dead on his call tile. These supersede 2A, 2B and 2AN (no mute icon, no arm). 1A, 1B and 1C stay as they are. The crew in 1K is scene 4's eleven, so the crew has the same faces everywhere.

### 1R · image-to-video · 21:9 · 5 s · keyframe KF-1R

The raid. Klaus's V.O. runs over 1A before it; the crew's roar starts on 1K after it.

**KF-1R · 21:9 · image 1 = P-DECK, image 2 = K-02**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-1R --aspect 21:9 --resolution fhd --images cast/plates/P-DECK.jpg cast/characters/K-02.jpg`

```
Image 1 is the deck of a medieval cog in a storm. Image 2 is Klaus. A wide shot at night in a storm at sea in the year 1400. From the deck of the cog in image 1 we look across to a big Hanseatic merchant cog lashed alongside it, and the merchant ship is burning: flames climb its square sail and rigging, and orange firelight glows through the rain and smoke. Grappling hooks on ropes bite into the merchant ship's rail, and sailors in wool hoods and leather vests climb across the ropes and swarm over its side with swords and axes, through smoke and sparks. In the middle distance Klaus from image 2, in his long oxblood coat, stands on the rail with his sword raised, leading them. On the merchant ship's deck a wooden chest has split open and silver coins pour across the wet planks. A moving Old Master oil painting, edge to edge: thick brushstrokes, warm amber varnish, fine craquelure, Rembrandt chiaroscuro, storm light and firelight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 1R --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-1/keyframes/KF-1R-219.jpg` (KF-1R came back 16:9; cropped to 21:9 at y=120, keeping the flames and the chest)

```
Core summary: At night in a storm, a pirate crew boards a burning merchant ship, their captain at the rail with his sword raised, silver spilling across the deck.
Scene: Two medieval cogs lashed together on a heaving black sea in a storm, 1400. One single unbroken shot: a slow push in towards the burning ship, no cuts.
Subjects: {{KLAUS}} Around him, a crew of sailors in wool hoods and leather vests.
Beat 1 [0.0s-5.0s]: The crew swarm across the grappling ropes and over the burning ship's rail. Flames roar up the merchant ship's sail. Klaus, on the rail, swings his sword forward and the crew surge past him. Silver coins keep spilling from the split chest across the wet deck. Rain lashes through the firelight.
Audio:
Beat 1: no clear words. Roaring fire, the storm, thunder, the crew shouting, steel clashing, timber cracking.
{{NO_MUSIC}}
Style: {{LOOK_1400}} Night, storm light and firelight.
{{NO_SUBS}}
```

### 1K · image-to-video · 21:9 · 5 s · keyframe KF-1K

The crew roars his name. Their roar runs under 1B and 1C and stops dead at the cut to his call tile.

**KF-1K · edit of scene 4's KF-5C-219**

KF-5C-219 has already passed moderation; if this edit is refused, generate it fresh from A-1400, E-1400 and P-DECK at night, as KF-5C was.

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-1K --images draft-3/out/scene-4/keyframes/KF-5C-219.jpg`

```
Image 1 is eleven sailors on the deck of a cog at dusk. Change the time and the weather: it is now night in a violent storm, rain lashing across the deck, lightning in the clouds behind them, the sea black and heaving. The only warm light comes from a ship's lantern and from a fire glowing orange far off on the horizon. The eleven sailors are soaked and streaked with smoke, and every one of them raises a sword, an axe or a fist high into the air, mouths wide open, roaring in triumph straight at the camera as if at their captain. Keep the same eleven people with the same faces and the same clothes, in the same places, with Anna in her leather vest and headscarf first on the left. Keep it a moving Old Master oil painting, edge to edge: thick brushstrokes, warm amber varnish, fine craquelure, storm light. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 1K --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-1/keyframes/KF-1K.jpg`

```
Core summary: On a storm-lashed deck at night, eleven sailors raise their weapons and roar their captain's name in unison.
Scene: The deck of a medieval cog at night in a storm, 1400. One single unbroken shot: a slow push in towards the crew, no cuts.
Subjects: {{ELEVEN_1400}} Anna, in a leather vest and headscarf, stands first on the left.
Beat 1 [0.0s-5.0s]: The eleven roar their captain's name over and over, pumping their swords, axes and fists into the air in time, rain streaming down their faces, lightning flashing behind them.
Audio:
Beat 1: the crew chant one name together, again and again, loud and raw over the storm: "Störtebeker! Störtebeker! Störtebeker!" Thunder and rain.
{{NO_MUSIC}}
Style: {{LOOK_1400}} Night, storm light.
{{NO_SUBS}}
```

### 2T · image-to-video · 21:9 · 6 s · keyframe KF-2T

His call tile. The cut from 1C lands here on the same face at the same size; shown 16:9 in the edit by cropping the sides. The name label and live-mic pill are added in the edit; there is no mute icon.

**KF-2T · edit of GRAB-1C-495 (dub/1C.mp4 at 4.95 s, the cut's out point) · image 2 = K-HEADSET**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2T --images draft-3/out/scene-1/keyframes/GRAB-1C-495.jpg cast/characters/K-HEADSET.jpg`

```
Image 1 is a painted close-up of a man in a storm. Image 2 shows the same man wearing a headset. Add one thing: he now wears the black office headset from image 2 over his ears, with a small microphone boom by his mouth. Keep everything else in image 1 exactly as it is: the same frame, his face the same size and in the same position, the same expression and wet skin, and the same storm clouds and rain behind him. The whole picture stays an Old Master oil painting: thick visible brushstrokes, amber varnish, craquelure and Rembrandt chiaroscuro. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2T --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-1/keyframes/KF-2T.jpg`

```
Core summary: A pirate captain who is a living oil painting, wearing an office headset, finishes a shouted word and then waits, breathing hard, for a cheer that never comes.
Scene: A head-and-shoulders close-up of a man in front of a painted storm sky. Locked-off camera, one continuous take, no cuts, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset.
Beat 1 [0.0s-1.5s]: His mouth, open on the end of a shouted word, closes. His chest heaves.
Beat 2 [1.5s-6.0s]: He holds still, eyes blazing, then slowly widening, waiting for the roar of his crew. Nothing comes. Behind him the storm clouds roll slowly, and along the edge of his hair and shoulders the painted storm flickers and shimmers very slightly, like a video-call virtual background.
Audio:
Beat 1: no voice at all and no storm sound. Only the soft hiss of a laptop microphone.
{{NO_MUSIC}}
Style: A moving Old Master oil painting: thick visible brushstrokes, warm amber varnish, fine craquelure, Rembrandt chiaroscuro. The whole frame is painted.
{{NO_SUBS}}
```

### 2TY · image-to-video · 21:9 · 6 s · keyframe KF-2T (10 Dec: he yells on, and is cut off)

Replaces 2T in the cut. After the glitch his tile shows him still yelling, "…we TAKE what is OURS! We will—", until Sabine's flat "…Great. Thanks, Klaus." lands on top of him and he stops mid-word. His voice is dubbed (tools/voice.py); the clip's own speech only gives his mouth the words.

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2TY --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-1/keyframes/KF-2T.jpg`

```
Core summary: A pirate captain who is a living oil painting, wearing an office headset, yells a battle cry into his headset microphone and is cut off mid-word.
Scene: A head-and-shoulders close-up of a man in front of a painted storm sky. Locked-off camera, one continuous take, no cuts, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset with a small microphone boom by his mouth.
Beat 1 [0.0s-3.0s]: He yells with his whole chest, mouth wide, teeth bared, forming every word clearly, his head jutting forward on each stressed word: "We TAKE what is OURS! We will—"
Beat 2 [3.0s-3.6s]: He stops dead mid-word, mouth still half open, as if someone has just spoken over him.
Beat 3 [3.6s-6.0s]: He holds completely still, mouth slowly closing, eyes blazing and then slowly widening. Behind him the storm clouds roll slowly, and along the edge of his hair and shoulders the painted storm flickers very slightly, like a video-call virtual background.
Audio:
Beat 1: a deep, rough male voice yells, close to a headset microphone: "We TAKE what is OURS! We will—"
Beat 2: the voice cuts off.
Beat 3: silence, only the soft hiss of a laptop microphone.
{{NO_MUSIC}}
Style: A moving Old Master oil painting: thick visible brushstrokes, warm amber varnish, fine craquelure, Rembrandt chiaroscuro. The whole frame is painted.
{{NO_SUBS}}
```

## Scene 2 — The call, then the office · 16:9

### 2A · image-to-video · 16:9 · 5 s · keyframe KF-2A

**KF-2A · edit of GRAB-1C-t2-last padded to 16:9 · image 2 = K-HEADSET**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2A --resolution fhd --images draft-3/out/scene-1/keyframes/GRAB-1C-t2-pad.jpg cast/characters/K-HEADSET.jpg`

```
Image 1 is a painted close-up of a man in a storm, with a black bar above it and a black bar below it. Image 2 shows the same man wearing a headset. Fill the two black bars by continuing the painting: more dark storm cloud and rain above his head, and more of his shoulders and oxblood wool coat below, so the picture fills the whole frame edge to edge with no bars and no border. Keep everything already painted in image 1 exactly as it is: his face the same size, in the same position, with the same expression and wet skin, and the same storm clouds and rain behind him. Add one thing: he now wears the black office headset from image 2 over his ears, with a small microphone boom by his mouth. The whole picture stays an Old Master oil painting: thick visible brushstrokes, amber varnish, craquelure and Rembrandt chiaroscuro. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2A --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-1/keyframes/KF-2A.jpg`

```
Core summary: A pirate captain who is a living oil painting, wearing an office headset, keeps shouting a rousing speech with total conviction in front of a painted storm.
Scene: A head-and-shoulders close-up of a man in front of a dark storm sky. Locked-off camera, one continuous take, no cuts, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset.
Beat 1 [0.0s-5.0s]: Klaus keeps shouting straight ahead with total conviction, eyes blazing, his mouth moving constantly and his head staying in the same place in the frame. Behind him the storm clouds roll slowly and rain falls.
Audio:
Beat 1: no voice at all and no storm sound. Only the soft hiss of a laptop microphone.
{{NO_MUSIC}}
Style: A moving Old Master oil painting: thick visible brushstrokes, warm amber varnish, fine craquelure, Rembrandt chiaroscuro. The whole frame is painted.
{{NO_SUBS}}
```

### 2B · image-to-video · 16:9 · 6 s · keyframes KF-2A at 0 s, KF-2B-ARM at 1.5 s, KF-2B-END at 6 s

The risk shot: a photographic arm reaches into the painted tile. Fallback: no arm, only the icon clearing (run with KF-2A and KF-2B-END only).

**KF-2B-ARM · edit of KF-2A**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2B-ARM --images draft-3/out/scene-1/keyframes/KF-2A.jpg`

```
Image 1 is a painted close-up of a man in a headset in front of a storm. Add one thing: a woman's arm reaches into the picture from the left edge of the frame, at the height of his chest, in the sleeve of a mustard-yellow knitted cardigan. Her forearm angles down and her hand goes out of the bottom edge of the frame in front of him, as if pressing a key on a keyboard just below the picture. Only her arm is visible, no other part of her. The arm is a real photograph, not a painting: real knitted wool and real skin under flat fluorescent office light, sharp and modern. Also change his mouth: it is open wide in mid-shout. Keep the man, his headset, the storm, the framing and the painted rendering of everything except the arm exactly as in image 1.
```

**KF-2B-END · edit of KF-2A**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2B-END --images draft-3/out/scene-1/keyframes/KF-2A.jpg`

```
Image 1 is a painted close-up of a man in a headset in front of a storm. Change only his expression: his mouth is closed, his chin is lifted and his chest is raised mid-breath, his eyes wide and expectant, like a man who has just finished a great speech and is waiting for the cheer. Keep his face the same size and in the same position, and keep the headset, the storm, the framing and the painted rendering exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2B --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-1/keyframes/KF-2A.jpg@0 draft-3/out/scene-1/keyframes/KF-2B-ARM.jpg@1.5 draft-3/out/scene-1/keyframes/KF-2B-END.jpg@6`

```
Core summary: A painted pirate captain in a headset is shouting a speech when a colleague's real arm reaches into frame and presses a key; he roars the last line, then waits, breathing hard, for a cheer that never comes.
Scene: A head-and-shoulders close-up of a man in front of a dark storm sky. Locked-off camera, one continuous take, no cuts, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset. The arm belongs to a woman in a mustard-yellow knitted cardigan; only her arm is ever seen, and it is a real photograph, not painted.
Beat 1 [0.0s-1.5s]: Klaus shouts straight ahead. A woman's arm in a mustard cardigan sleeve reaches in from the left edge of the frame, and her hand goes down out of the bottom of the frame and presses a key.
Beat 2 [1.5s-3.5s]: Klaus roars his last line at full voice. The arm withdraws the way it came and is gone.
Beat 3 [3.5s-6.0s]: Klaus stops. Mouth closed, chin up, chest heaving, eyes wide, he waits for a cheer. Nothing happens. The storm rolls behind him.
Audio:
Beat 1: one key tap.
Beat 2: Klaus shouts at full voice, "And take what is ours!"
Beat 3: only his heavy breathing.
{{V_KLAUS}}
{{NO_MUSIC}}
Style: A moving Old Master oil painting: thick visible brushstrokes, warm amber varnish, fine craquelure, Rembrandt chiaroscuro. Only the woman's arm is photographic.
{{NO_SUBS}}
```

### 2AN · image-to-video · 16:9 · 5 s · keyframe KF-2AN

**KF-2AN · 16:9 · image 1 = A-2026, image 2 = P-OFFICE-DAY**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2AN --aspect 16:9 --resolution fhd --images cast/characters/A-2026.jpg cast/plates/P-OFFICE-DAY.jpg`

```
Image 1 is Anna. Image 2 is the office. A laptop webcam view of Anna from image 1 at her desk in the open-plan office of image 2, head and shoulders, slightly left of centre in the frame, with empty space on the right. Her eyes are down on her screen just below the lens, not looking at the camera, expression flat and tired. She wears the mustard cardigan over a white top, a company lanyard, and reading glasses pushed up into her dark curly hair, which is tied up. Both her arms go down out of the bottom of the frame to her keyboard. Behind her, soft and out of focus: desks, colleagues and the windows onto Hamburg harbour. Flat fluorescent light, slight wide-angle webcam distortion. A real photograph; nothing painted. No text, no screen border.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2AN --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-1/keyframes/KF-2AN.jpg`

```
Core summary: Seen through her laptop webcam, a tired accountant keeps her eyes on her spreadsheet while she reaches one arm out of frame to press a key on her neighbour's keyboard, then takes it back.
Scene: A webcam view of a woman at her desk in an open-plan office, head and shoulders. Locked-off webcam, one continuous take, no cuts.
Subjects: {{ANNA_2026}}
Beat 1 [0.0s-1.5s]: Anna types, eyes down on her own screen.
Beat 2 [1.5s-3.0s]: Without looking up or turning her head, she stretches her left arm straight out sideways, past the right edge of the frame, holds it there for a moment, and presses something out of frame. Her other hand keeps typing.
Beat 3 [3.0s-5.0s]: She brings the arm back and carries on typing. Her eyes never leave her screen and her expression never changes.
Audio:
Beat 1-3: soft keyboard typing. Beat 2: one key tap. No speech.
Ambience: fluorescent hum, distant keyboards.
{{NO_MUSIC}}
Style: Photorealistic webcam footage of a real office; flat fluorescent light, slight wide-angle distortion.
{{NO_SUBS}}
```

### 2G · image-to-video · 16:9 · 5 s · keyframe KF-2G

**KF-2G · 16:9 · image 1 = E-2026, image 2 = S-2026**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2G --aspect 16:9 --resolution fhd --images cast/characters/E-2026.jpg cast/characters/S-2026.jpg`

```
Image 1 is a line-up of office workers. Image 2 is Sabine. A video-call gallery filling the frame: a grid of six webcam tiles, three across and two down, all the same size, separated by thin dark grey gaps. No text, no names, no icons, no buttons, no window frame. Top-left tile: Sabine from image 2, in her pastel pink blazer in a glass meeting room, smiling. The other five tiles each show one different person from image 1, head and shoulders through a laptop webcam: the long-haired man in the black hoodie, the woman with red glasses, the older man in the navy sweater vest, the young man in the plaid shirt, and the grey-haired woman in the green blouse. Each sits at a desk in a fluorescent open-plan office or at home, wears earbuds or a headset, and looks bored at the screen. Real photographs, flat webcam light, slight wide-angle distortion. Nothing painted.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2G --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-1/keyframes/KF-2G.jpg`

```
Core summary: Six bored people on a video call all flinch at the same instant when a deafening shout blasts through their headphones.
Scene: A video-call gallery of six webcam tiles in a fixed three-by-two grid. The grid never changes: the six tiles stay the same size in the same places, no cuts, no zoom.
Subjects: Six office workers, one per tile, each seen head and shoulders through a webcam, each wearing earbuds or a headset.
Beat 1 [0.0s-1.0s]: All six sit bored and still, looking at their screens.
Beat 2 [1.0s-2.5s]: At the same instant all six flinch violently, as if a deafening noise has burst in their ears: heads jerk back, eyes squeeze shut, shoulders jump. The long-haired man tears out an earbud. The older man pulls his headset off his ears.
Beat 3 [2.5s-5.0s]: They recover slowly, wincing and rubbing their ears, and look back at their screens.
Audio:
Beat 1-3: no speech. A few startled gasps on beat 2.
{{NO_MUSIC}}
Style: Photorealistic webcam footage; flat light, slight wide-angle distortion in every tile.
{{NO_SUBS}}
```

### 2W · image-to-video · 16:9 · 6 s · keyframes KF-2W at start, KF-2W-END at end

The first wide. It follows the shout, so nobody is looking at him. Sabine's voice from the laptop is added in the edit.

**KF-2W · edit of draft 2's KF-2B**

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2W --images draft-2/out/keyframes/KF-2B.jpg`

```
Image 1 is the office with the painted man. Change four things: the painted man's mouth is closed and his chest is lifted mid-breath, his fist still raised in the air, his eyes on his laptop; the woman at the next desk has both hands on her own keyboard and her eyes on her own screen; every colleague in the background faces their own screen and nobody looks at him; and his laptop screen shows a small bright painting of a dark stormy sea. Keep the painted man an Old Master oil painting exactly as in image 1, and keep the room, the sword, the lantern, the tankard, the framing and the light exactly as in image 1.
```

**KF-2W-END · edit of KF-2W · take 2**

Take 1 added a second laptop and moved the camera (`draft-3/out/scene-1/takes/KF-2W-END.r1.jpg`).

`Run: python3 flux.py --draft draft-3 --scene scene-1 image KF-2W-END --images draft-3/out/scene-1/keyframes/KF-2W.jpg`

```
Image 1 is the office with the painted man. Change only the painted man's pose: he sits back in his chair in the same place, his fist lowered, his right hand closed around the handle of the pewter tankard that already stands on his desk, his shoulders dropped, his eyes on his screen. Add no new objects: no extra laptop, no extra screen. The camera has not moved: every desk, monitor, the lantern, the sword, the woman and every colleague are in exactly the same place and at the same size as in image 1. Keep him an Old Master oil painting exactly as in image 1, and keep the light exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2W --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-1/keyframes/KF-2W.jpg draft-3/out/scene-1/keyframes/KF-2W-END.jpg`

```
Core summary: In a real open-plan office where nobody takes any notice, a pirate who is a living oil painting stands with his fist in the air after a great speech, realises no cheer is coming, and sinks back into his chair.
Scene: An open-plan corporate office in daytime. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset. At the adjoining desk: {{ANNA_2026}}
Beat 1 [0.0s-2.0s]: Klaus holds his fist in the air, chest heaving, mouth closed, waiting. Nobody in the office looks at him. Anna types, eyes on her own screen.
Beat 2 [2.0s-4.0s]: He slowly lowers his fist and sinks back into his chair.
Beat 3 [4.0s-6.0s]: He looks at his laptop, and his right hand closes around the handle of the pewter tankard on his desk.
Audio:
Beat 1-3: no speech at all. Keyboards typing.
Ambience: fluorescent hum, distant keyboards, a phone ringing far away.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 2D · image-to-video · 16:9 · 7 s · draft 2's keyframes KF-2D at start, KF-2D-END at end

New lines, and the belch is now performed and heard in the clip (it was silent in draft 2 and added in the edit).

`Run: python3 flux.py --draft draft-3 --scene scene-1 video 2D --mode i2v --aspect 16:9 --duration 7 --keyframes draft-2/out/keyframes/KF-2D.jpg draft-2/out/keyframes/KF-2D-END.jpg`

```
Core summary: A painted pirate has just drained a litre of coffee; his dry accountant colleague points out that it was a litre, he agrees, and then he lets out a long, loud, contented belch.
Scene: An open-plan corporate office in daytime. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He wears a black office headset. At the adjoining desk: {{ANNA_2026}}
Beat 1 [0.0s-1.0s]: Anna looks at the empty tankard, then at Klaus. Klaus answers a question without looking at her.
Beat 2 [1.0s-3.0s]: Anna speaks, flat and precise.
Beat 3 [3.0s-4.0s]: Klaus answers, still not looking at her.
Beat 4 [4.0s-7.0s]: Klaus's chest swells, he opens his mouth and belches: one long, loud, rolling belch that lasts two full seconds, then a small satisfied sigh. His eyes half close in deep contentment. Anna keeps looking at him and does not react.
Audio:
Beat 1: Klaus says, "Yes."
Beat 2: Anna says, "That was a litre."
Beat 3: Klaus says, "Aye."
Beat 4: Klaus lets out a long, deep, loud, rolling belch, clearly audible across the room, followed by a small satisfied sigh.
{{V_ANNA}} {{V_KLAUS}}
Ambience: fluorescent hum, distant keyboards.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Scene 3 — The interview · 16:9 with one 21:9 insert (`draft-3/scene-2.md`)

A flashback to Klaus's job interview in the HR office. Renders are filed in `draft-3/out/scene-2/`. Reused: 3B (draft 1's boarding shot).

Continuity rules for this scene:
- One keyframe, KF-3A, starts every clip of Klaus in the room, and ends the two interview clips, so the clips cut together in the same framing without a jump and the hard cut back from 1400 returns to the same picture.
- Sabine is never seen. All three of her lines are added in the edit in the same ElevenLabs voice as the opening, so the clips must contain no voice but Klaus's.
- Klaus has no headset here (K-02, not K-HEADSET): it is before he was hired.
- The paint transition ends in daytime smoke and sails, taken from 3B's first frame (`GRAB-3B-first.jpg`), not in a night storm.
- The caption TWO MONTHS EARLIER is added in the edit.

### 3A-1 · image-to-video · 16:9 · 5 s · keyframe KF-3A at start and end

Klaus listens to Sabine's first question. No speech in the clip.

**KF-3A · 16:9 · image 1 = K-02, image 2 = P-HR**

`Run: python3 flux.py --draft draft-3 --scene scene-2 image KF-3A --aspect 16:9 --resolution fhd --images cast/characters/K-02.jpg cast/plates/P-HR.jpg`

```
Image 1 is Klaus, painted. Image 2 is a small HR office seen from the interviewer's side of a white desk. Keep the room, the camera position and the framing of image 2 exactly: the white desk and tissue box in the foreground, the plant, the glass wall and the corridor behind. Klaus from image 1 sits in the small beige visitor's chair facing the desk, bolt upright, far too big for the chair, both hands around a small white paper cup of water on his knee, looking straight at the interviewer just beside the camera, mouth closed, face grave and patient. He wears his long oxblood wool coat over a leather jerkin. A plain white visitor's badge with no writing is clipped to his coat. He wears no headset and nothing on his head. Klaus stays an Old Master oil painting exactly as in image 1: thick visible brushstrokes, amber varnish, craquelure and Rembrandt chiaroscuro on his face, hands and coat. Everything else is a real photograph under flat daylight and fluorescent light. No other people. No text anywhere.
```

`Run: python3 flux.py --draft draft-3 --scene scene-2 video 3A-1 --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-2/keyframes/KF-3A.jpg draft-3/out/scene-2/keyframes/KF-3A.jpg`

```
Core summary: At a job interview in a small HR office, a pirate who is a living oil painting sits bolt upright in a visitor's chair and listens, gravely and patiently, to a long question.
Scene: A small HR office in daytime, seen from the interviewer's side of the desk. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He holds a small paper cup of water in both hands and wears a blank visitor's badge.
Beat 1 [0.0s-5.0s]: Klaus listens without speaking. He sits very still, looking at the interviewer just beside the camera. He blinks slowly once, and once gives the smallest nod. His mouth stays closed the whole time.
Audio:
Beat 1: no speech at all, from anyone. Only the quiet room.
Ambience: a faint air-conditioning hum, a distant office phone.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 3A-2 · image-to-video · 16:9 · 6 s · keyframe KF-3A at start and end

His answer, then he holds still while the follow-up question is asked off-screen (added in the edit).

**Takes.** FLUX could not say this line: take 1 (the prompt below) and takes 2 to 4 (5 s, the answer in the first 2.5 s, the line written as "M&A", "M and A" and "em-and-ay", each syllable spelled out) all came out garbled. The cut uses take 2's picture with the line read by ElevenLabs' George voice and fitted to his mouth by `draft-3/tools/voice.py`. Takes 2 to 4 were rendered as `3A-2.a`, `.b` and `.c` (their names in `log.jsonl`) and renamed.

`Run: python3 flux.py --draft draft-3 --scene scene-2 video 3A-2 --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-2/keyframes/KF-3A.jpg draft-3/out/scene-2/keyframes/KF-3A.jpg`

```
Core summary: At a job interview, a pirate who is a living oil painting describes his career in flat corporate language, then sits perfectly still, waiting for the next question.
Scene: A small HR office in daytime, seen from the interviewer's side of the desk. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He holds a small paper cup of water in both hands and wears a blank visitor's badge.
Beat 1 [0.0s-3.0s]: Klaus answers the interviewer, slowly and flatly, like a man stating a fact, looking just beside the camera.
Beat 2 [3.0s-6.0s]: He closes his mouth and sits perfectly still, listening. He does not move, speak or look away.
Audio:
Beat 1: Klaus says, "International maritime M and A, and divestitures."
Beat 2: no speech at all, from anyone. Only the quiet room.
{{V_KLAUS}}
Ambience: a faint air-conditioning hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 3T · image-to-video · 16:9 · 5 s · keyframes KF-3A at start, KF-3T-END at end

The paint spreads from Klaus and the HR office becomes the deck of a ship in battle smoke. It cuts to 3B.

**Takes.** In take 1 the paint rose from the desk in the foreground. The beats below (takes 2 and 3, rendered as `3T.a` and `3T.b`) start it at the edges of his body and leave the desk until last. The cut uses take 3.

**KF-3T-END · edit of KF-3A · image 2 = GRAB-3B-first**

`Run: python3 flux.py --draft draft-3 --scene scene-2 image KF-3T-END --images draft-3/out/scene-2/keyframes/KF-3A.jpg draft-3/out/scene-2/keyframes/GRAB-3B-first.jpg`

```
Image 1 is a painted man sitting in a photographic office. Image 2 is an oil painting of a sea fight in daylight. Keep the man from image 1 exactly as he is: the same size, the same position in the frame, the same upright seated pose, the same face, coat and paper cup. Replace the whole office around him with the world of image 2, painted in the same Old Master style as him: he now sits on a sea chest on the deck of a medieval cog in daylight, with drifting grey battle smoke, a patched square sail and rigging behind him, a grey-green sea beyond the rail, and weathered deck planking and coiled rope in the foreground where the desk was. Daylight, not night; smoke, not storm; no lightning. The whole frame is now one oil painting with thick brushstrokes and amber varnish. No other people. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-2 video 3T --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-2/keyframes/KF-3A.jpg draft-3/out/scene-2/keyframes/KF-3T-END.jpg`

```
Core summary: A painted pirate sits motionless in a real HR office while oil paint spreads outward from him and turns the room into the smoke-filled deck of a medieval ship.
Scene: A small HR office in daytime that becomes the deck of a cog at sea in daylight. One single unbroken shot from a fixed tripod: no cuts, the framing never changes, and Klaus never moves.
Subjects: {{KLAUS}} He holds a small paper cup in both hands.
Beat 1 [0.0s-0.8s]: Klaus sits perfectly still in the real office, mouth closed, staring just beside the camera.
Beat 2 [0.8s-2.0s]: Oil paint bleeds outward from the edges of Klaus's own body, like wet paint soaking through canvas: first the chair under him and the floor at his feet, then the wall and glass directly behind his head and shoulders. The desk in the foreground and the corners of the room are still a real photograph.
Beat 3 [2.0s-3.5s]: The paint keeps spreading outward from him in every direction, stroke by stroke: the white walls dissolve into drifting battle smoke and a patched sail, the glass corridor becomes open sea, the plant becomes rigging.
Beat 4 [3.5s-5.0s]: Last of all the paint reaches the edges of the frame: the white desk and the tissue box in the foreground become deck planking and rope. The whole frame is a painting of a ship's deck in daylight and smoke. Klaus has not moved.
Audio:
Beat 1: the quiet room.
Beat 2-4: the room hum is swallowed by rising wind, creaking timber, flapping canvas and distant shouting men. No speech.
{{NO_MUSIC}}
Style: Starts as photorealistic documentary footage with one painted man; ends as a moving Old Master oil painting, thick brushstrokes and amber varnish, in grey daylight and smoke.
{{NO_SUBS}}
```

### 3C · image-to-video · 16:9 · 5 s · keyframe KF-3A at start

The hard cut back. One line, then he waits; Sabine's "…Great. When can you start?" is added in the edit.

`Run: python3 flux.py --draft draft-3 --scene scene-2 video 3C --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-2/keyframes/KF-3A.jpg`

```
Core summary: At a job interview, a pirate who is a living oil painting gives a two-word answer with complete honesty, then waits calmly.
Scene: A small HR office in daytime, seen from the interviewer's side of the desk. One single unbroken shot from a fixed tripod: no cuts, no new angles, the framing never changes.
Subjects: {{KLAUS}} He holds a small paper cup of water in both hands and wears a blank visitor's badge.
Beat 1 [0.0s-0.7s]: Klaus sits still, looking just beside the camera.
Beat 2 [0.7s-2.2s]: He answers, flat and certain, with the smallest shrug of one shoulder.
Beat 3 [2.2s-5.0s]: He closes his mouth and waits, perfectly still. Then he takes one small, dignified sip from the paper cup.
Audio:
Beat 2: Klaus says, "Almost exclusively."
Beat 1 and 3: no speech at all, from anyone.
{{V_KLAUS}}
Ambience: a faint air-conditioning hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Scene 4 — The all-hands · 16:9 (`draft-3/scene-3.md`)

The company all-hands in the auditorium. Renders are filed in `draft-3/out/scene-3/`. Everything here is new: draft 2's boardroom clips don't fit the new room or staging.

Continuity rules for this scene:
- One master, KF-4M (the wide from the back of the hall), sets the room: the stage, the lectern on the left, the giant blank screen, and the glass case with the chest to the right of the lectern. Every shot of Voss and of the front row is an edit of it, so the room never changes.
- Klaus and Anna's row is its own master, KF-4K, built in two steps (Klaus first, then Anna). Anna sits on Klaus's left, which is screen right. She wears the mustard cardigan.
- Klaus faces the stage, so in his shots the stage is behind the camera. He looks a little to the left of the lens, towards the lectern; the chest is a little right of that.
- Text is added in the edit, not by FLUX: the slides on the screen, the plaque, and the word KLAUS on the index card. Screens, plaque and card are blank in every keyframe.
- Voices: Klaus is George and Voss is his draft 2 ElevenLabs voice with a PA sound, both through `tools/voice.py`: converted from the clip where FLUX said the line clearly (4A, 4G, 4J), read fresh and fitted to the mouth where it didn't (4B, 4C, 4D, 4H). Voss's line introducing Felix is heard from the PA over 4J and 4F, added in the edit; his "...the strongest start to a year" bridge is at the end of scene 2.
- **Takes:** one take of every clip; all used. Known faults: in 4D nobody turns to look when Klaus stands, and his head leaves the top of the frame at about 2.5 s before the framing widens to KF-4K-STAND's; in 4J the writing reads only with the edit's punch-in; the hall plate is late-afternoon light.

### 4A · image-to-video · 16:9 · 5 s · keyframe KF-4M

The cut in from the interview, on the applause. Voss's first line.

**KF-4M · 16:9 · image 1 = V-2026, image 2 = P-HALL, image 3 = P-BOARD-CASE**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4M --aspect 16:9 --resolution fhd --images cast/characters/V-2026.jpg cast/plates/P-HALL.jpg cast/plates/P-BOARD-CASE.jpg`

```
Image 1 is Voss. Image 2 is a company auditorium with a giant screen and a lectern. Image 3 shows an iron-bound wooden chest in a glass display case. A wide shot of a company all-hands meeting in the auditorium of image 2, seen from the back of the hall, over the heads and shoulders of about two hundred seated office workers in business-casual clothes and company lanyards, all facing a low stage at the far end. On the stage: Voss from image 1, in his navy suit, stands behind a dark wooden lectern on the left of the stage with a slim microphone, in a warm spotlight; behind him a giant screen hangs above the stage, completely blank and pale grey; to the right of the lectern stands the glass display case from image 3 on a black plinth, with the iron-bound chest inside and a small blank brass plaque. Flat grey Hamburg daylight through the tall windows, plus stage light. Photorealistic, like a real corporate event photograph. No text anywhere: the screen, the plaque and the lectern are blank.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4A --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-3/keyframes/KF-4M.jpg`

```
Core summary: At a packed company all-hands, the applause dies down and the CEO, small on the distant stage, announces record profits.
Scene: A company auditorium in daytime, seen from the back of the hall over the heads of the seated staff. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{VOSS_2026}} He stands at the lectern on the stage. About two hundred seated staff, seen from behind.
Beat 1 [0.0s-1.5s]: The audience applauds politely and the applause dies away.
Beat 2 [1.5s-5.0s]: Voss leans to the microphone and speaks, pleased with himself, one hand opening towards the blank screen behind him.
Audio:
Beat 1: polite applause in a large hall, fading out.
Beat 2: Voss says, amplified through the hall's speakers, "Record profits. Two point four billion euros."
{{V_VOSS}}
Ambience: a large hall, the faint hum of a PA system, a cough.
{{NO_MUSIC}}
Style: Photorealistic documentary footage of a real corporate event; flat daylight and stage light.
{{NO_SUBS}}
```

### 4B · image-to-video · 16:9 · 5 s · keyframe KF-4V at start and end

**KF-4V · edit of KF-4M · image 2 = V-2026**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4V --images draft-3/out/scene-3/keyframes/KF-4M.jpg cast/characters/V-2026.jpg`

```
Image 1 is a wide shot of a company all-hands. Image 2 is Voss. Reframe image 1 as a medium shot on the stage, taken from the middle of the audience: Voss from image 2 stands behind the lectern on the left of the frame, seen from the waist up, facing the audience, one hand resting on the lectern beside the slim microphone. To the right of him, the glass display case with the iron-bound chest on its black plinth, with its small blank brass plaque. Behind him, the lower edge of the giant blank pale-grey screen. The same stage, lectern, case, chest and light as image 1. Photorealistic. No text anywhere.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4B --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-3/keyframes/KF-4V.jpg draft-3/out/scene-3/keyframes/KF-4V.jpg`

```
Core summary: On stage at an all-hands, a smooth CEO rests his hand on a glass case holding his company's founding treasure chest and praises six centuries of stewardship.
Scene: A company auditorium stage in daytime. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{VOSS_2026}} He stands at the lectern beside a glass display case holding an iron-bound chest.
Beat 1 [0.0s-1.5s]: Voss steps half a pace to his right and lays one flat palm on top of the glass case, smiling at the audience.
Beat 2 [1.5s-4.5s]: With his hand still resting on the glass, he speaks into the microphone, warm and proud.
Beat 3 [4.5s-5.0s]: He takes his hand back to the lectern.
Audio:
Beat 2: Voss says, amplified through the hall's speakers, "Built on six centuries of responsible stewardship."
{{V_VOSS}}
Ambience: a large quiet hall, the faint hum of a PA system.
{{NO_MUSIC}}
Style: Photorealistic documentary footage of a real corporate event; stage light.
{{NO_SUBS}}
```

### 4C · image-to-video · 16:9 · 6 s · keyframe KF-4V at start and end

The click to WORKFORCE OPTIMIZATION (the slide is added in the edit).

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4C --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-3/keyframes/KF-4V.jpg draft-3/out/scene-3/keyframes/KF-4V.jpg`

```
Core summary: On stage at an all-hands, a smooth CEO clicks a presentation remote and announces layoffs in the gentlest possible corporate language.
Scene: A company auditorium stage in daytime. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{VOSS_2026}} He stands at the lectern beside a glass display case holding an iron-bound chest.
Beat 1 [0.0s-1.0s]: Voss raises a small presentation clicker and clicks it once, glancing back at the screen behind him.
Beat 2 [1.0s-5.5s]: He turns back to the audience and speaks into the microphone, smooth and reasonable, with a small sympathetic tilt of the head.
Beat 3 [5.5s-6.0s]: He stops and smiles.
Audio:
Beat 1: one soft click.
Beat 2: Voss says, amplified through the hall's speakers, "Which is why, to protect that legacy, we are taking the opportunity to rightsize."
{{V_VOSS}}
Ambience: a large hall going very quiet.
{{NO_MUSIC}}
Style: Photorealistic documentary footage of a real corporate event; stage light.
{{NO_SUBS}}
```

### 4G · image-to-video · 16:9 · 6 s · keyframe KF-4V at start and end

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4G --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-3/keyframes/KF-4V.jpg draft-3/out/scene-3/keyframes/KF-4V.jpg`

```
Core summary: On stage at an all-hands, a smooth CEO answers a heckler from the audience with a thin smile and a euphemism.
Scene: A company auditorium stage in daytime. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{VOSS_2026}} He stands at the lectern beside a glass display case holding an iron-bound chest.
Beat 1 [0.0s-1.0s]: Voss looks out towards the back of the hall, at someone standing in the audience, with a thin smile.
Beat 2 [1.0s-5.5s]: He leans to the microphone and answers, soft and pleasant, never raising his voice.
Beat 3 [5.5s-6.0s]: The thin smile stays.
Audio:
Beat 2: Voss says, amplified through the hall's speakers, "Nobody is being cut. They're being invited to explore other opportunities."
{{V_VOSS}}
Ambience: a silent large hall.
{{NO_MUSIC}}
Style: Photorealistic documentary footage of a real corporate event; stage light.
{{NO_SUBS}}
```

### 4J · image-to-video · 16:9 · 5 s · keyframe KF-4V at start and end

"Thank you, Klaus. I love the passion." He writes on an index card. His next line, introducing Felix, plays from the PA over 4F.

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4J --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-3/keyframes/KF-4V.jpg draft-3/out/scene-3/keyframes/KF-4V.jpg`

```
Core summary: On stage at an all-hands, a smooth CEO thanks a heckler warmly while quietly writing something on an index card on the lectern without looking down.
Scene: A company auditorium stage in daytime. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{VOSS_2026}} He stands at the lectern beside a glass display case holding an iron-bound chest. A small blank white index card and a pen lie on the lectern.
Beat 1 [0.0s-2.5s]: Voss looks out at the back of the hall and speaks into the microphone, warm and smiling.
Beat 2 [2.5s-5.0s]: Still smiling at the audience, and without looking down, he picks up the pen and writes one short word on the index card on the lectern.
Audio:
Beat 1: Voss says, amplified through the hall's speakers, "Thank you, Klaus. I love the passion."
Beat 2: the faint scratch of a pen. No speech.
{{V_VOSS}}
Ambience: a quiet large hall.
{{NO_MUSIC}}
Style: Photorealistic documentary footage of a real corporate event; stage light.
{{NO_SUBS}}
```

### 4K · image-to-video · 16:9 · 5 s · keyframe KF-4K at start and end

Klaus in the audience looks at the chest. No speech.

**KF-4K-BASE · 16:9 · image 1 = K-02, image 2 = KF-4M**

Take 1 (`takes/KF-4K-BASE.r1.jpg`, from the prompt below) put the giant screen and the chest behind the audience, which breaks the room's geography: they are on the stage, behind the camera. Asking for that in this prompt was refused twice by moderation ("Protected Content"), so the fix is an edit of take 1, KF-4K-BASE-FIX below, saved as KF-4K-BASE. KF-4K, KF-4K-STAND and KF-4E-END are rebuilt from it; take 1's set is in `takes/` as `.r1`.

**KF-4K-BASE-FIX · edit of takes/KF-4K-BASE.r1**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4K-BASE --images draft-3/out/scene-3/takes/KF-4K-BASE.r1.jpg --prompt-file <this block>`

```
Image 1 is a painted man seated in an auditorium audience. Change only the background high up behind the audience: remove the large pale-grey projection screen and remove the glass display case with the wooden chest. In their place continue the back of the hall: tall windows with soft daylight, a glass balcony rail, and more rows of seated office workers. Keep the painted man, every person, every seat, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4K-BASE --aspect 16:9 --resolution fhd --images cast/characters/K-02.jpg draft-3/out/scene-3/keyframes/KF-4M.jpg`

```
Image 1 is Klaus, painted. Image 2 is a company all-hands in an auditorium. A medium shot inside the audience of the hall in image 2, in a row near the back, taken from the row in front and slightly to one side, looking back at the seated staff, so the stage is behind the camera. Klaus from image 1 sits upright in an auditorium seat, arms folded, far too big for the seat, looking slightly to the left of the camera towards the stage, face grave. He wears his long oxblood wool coat over a leather jerkin. The seat on his left, which is on the right of the frame, is empty. Real office workers in business-casual clothes and company lanyards fill the seats around and behind him, facing the stage, attentive and bored. Behind them is only the back half of the hall: more rows of seated staff rising towards the rear, a glass balcony and tall windows with late-afternoon light. The stage, the giant screen and the glass display case are all behind the camera and must not appear anywhere in the picture. Every name badge is blank. Klaus stays an Old Master oil painting exactly as in image 1: thick visible brushstrokes, amber varnish, craquelure and Rembrandt chiaroscuro on his face, hands and coat. Everyone and everything else is a real photograph in the same flat daylight and hall light as image 2. No text anywhere.
```

**KF-4K · edit of KF-4K-BASE · image 2 = A-2026**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4K --images draft-3/out/scene-3/keyframes/KF-4K-BASE.jpg cast/characters/A-2026.jpg`

```
Image 1 is a painted man in an auditorium audience. Image 2 is Anna. Add Anna from image 2 in the empty seat on the right of the painted man, sitting upright with a notebook and pen on her knee, looking towards the stage beyond the camera, expression flat and tired. She wears the mustard cardigan, a company lanyard with a blank white badge, and reading glasses pushed up into her dark curly hair, which is tied up. She is a real photograph. Keep the painted man an Old Master oil painting exactly as in image 1, and keep everyone else, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4K --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-3/keyframes/KF-4K.jpg draft-3/out/scene-3/keyframes/KF-4K.jpg`

```
Core summary: In the audience of a company all-hands, a pirate who is a living oil painting stares at something on the stage for a long moment, without moving.
Scene: A company auditorium in daytime, inside the audience. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{KLAUS}} At his side: {{ANNA_2026}}
Beat 1 [0.0s-1.5s]: Klaus sits with his arms folded, looking towards the stage beyond the camera. Anna beside him looks at her notebook.
Beat 2 [1.5s-5.0s]: Klaus's eyes move slightly to the right and settle on something on the stage. He stares at it, very still, his jaw tightening. Nobody around him notices.
Audio:
Beat 1-2: no speech from anyone in shot. From the stage speakers, distant and indistinct, the murmur of a man's amplified voice.
Ambience: a large hall, a cough, a creaking seat.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 4D · image-to-video · 16:9 · 6 s · keyframes KF-4K at start, KF-4K-STAND at end

Klaus stands and speaks. Every head turns.

**KF-4K-STAND · edit of KF-4K**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4K-STAND --images draft-3/out/scene-3/keyframes/KF-4K.jpg`

```
Image 1 is a painted man seated in an auditorium audience beside a woman in a mustard cardigan. Change only this: the painted man is now standing up straight at his seat, towering over the seated row, arms at his sides, looking slightly to the left of the camera towards the stage, face grave; and the seated office workers around him have all turned in their seats to look up at him. The woman in the mustard cardigan stays seated and keeps looking ahead. The camera has not moved. Keep the painted man an Old Master oil painting exactly as in image 1, and keep the woman, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4D --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-3/keyframes/KF-4K.jpg draft-3/out/scene-3/keyframes/KF-4K-STAND.jpg`

```
Core summary: At a company all-hands, a pirate who is a living oil painting stands up in the audience and calmly contradicts the CEO, and every head turns.
Scene: A company auditorium in daytime, inside the audience. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{KLAUS}} At his side: {{ANNA_2026}}
Beat 1 [0.0s-2.0s]: Klaus unfolds his arms and stands up slowly to his full height. Seats creak as the people around him turn to look up at him.
Beat 2 [2.0s-5.5s]: Standing, looking towards the stage, Klaus speaks loudly and flatly, like a captain stating a fact to the whole hall. Anna stays seated and keeps looking ahead.
Beat 3 [5.5s-6.0s]: He stays standing, still.
Audio:
Beat 1: seats creaking, a murmur.
Beat 2: Klaus says, loud and flat, "The hold is full. And you are cutting the crew."
{{V_KLAUS}}
Ambience: a large hall falling silent.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 4H · image-to-video · 16:9 · 6 s · keyframe KF-4K-STAND at start and end

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4H --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-3/keyframes/KF-4K-STAND.jpg draft-3/out/scene-3/keyframes/KF-4K-STAND.jpg`

```
Core summary: Standing in the audience at a company all-hands, a pirate who is a living oil painting answers the CEO's euphemism with a flat, terrible fact.
Scene: A company auditorium in daytime, inside the audience. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{KLAUS}} At his side: {{ANNA_2026}}
Beat 1 [0.0s-0.5s]: Klaus stands, looking towards the stage. The people around him are turned in their seats, staring up at him.
Beat 2 [0.5s-5.0s]: Klaus speaks, slow, plain and flat, without any anger, like a man remembering. Nobody moves.
Beat 3 [5.0s-6.0s]: He stays standing and silent. Anna, seated, closes her eyes for a second.
Audio:
Beat 2: Klaus says, slow and flat, "I have made men that offer. They were standing on a plank."
{{V_KLAUS}}
Ambience: a silent large hall.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 4F · image-to-video · 16:9 · 5 s · keyframe KF-4F

Felix stands in the front row and waves. Voss's "And leading our transformation, someone very close to me. My son, Felix." is added from the PA in the edit.

**KF-4F · edit of KF-4M · image 2 = F-2026**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4F --images draft-3/out/scene-3/keyframes/KF-4M.jpg cast/characters/F-2026.jpg`

```
Image 1 is a wide shot of a company all-hands. Image 2 is Felix. Reframe image 1 as a medium shot of the front row of the audience, taken from the edge of the stage looking back at the seated staff, with the hall and rows of seated office workers behind. Felix from image 2, in his slim grey suit and white sneakers, has just stood up from his seat in the middle of the front row and turned to face the room, one hand raised in a wave, with a very pleased, beaming grin. Everyone around him is seated and photographic, in business-casual clothes and lanyards. Same hall and light as image 1. Photorealistic. No text anywhere.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4F --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-3/keyframes/KF-4F.jpg`

```
Core summary: At a company all-hands, the CEO's son stands up in the front row and waves to the room with a huge pleased grin while people applaud.
Scene: A company auditorium in daytime, the front row of the audience. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{FELIX_2026}} Around him, seated office workers.
Beat 1 [0.0s-3.0s]: Felix, standing, waves to the room with one hand, turning slowly from side to side, grinning hugely.
Beat 2 [3.0s-5.0s]: He gives a double thumbs-up and sits back down. The people around him clap politely.
Audio:
Beat 1-2: polite applause in a large hall. No speech from anyone in shot.
{{NO_MUSIC}}
Style: Photorealistic documentary footage of a real corporate event.
{{NO_SUBS}}
```

### 4S · image-to-video · 16:9 · 5 s · keyframe KF-4S

The live lectern camera on the giant screen. The word KLAUS on the card is added in the edit.

**KF-4S · edit of KF-4V**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4S --images draft-3/out/scene-3/keyframes/KF-4V.jpg`

```
Image 1 is a CEO at a lectern. Make a close-up, overhead shot of the top of the same dark wooden lectern: the man's hand in a navy suit sleeve rests on the lectern beside the base of the slim microphone and a pen, and under his fingers lies a small white index card with a few lines of blank space, nothing written on it. Shallow depth of field, stage light, slightly soft like a live event camera. Photorealistic. No text anywhere.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4S --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-3/keyframes/KF-4S.jpg`

```
Core summary: A live event camera looks down at a lectern where a man's hand rests on a small index card.
Scene: A close-up, overhead shot of the top of a lectern. One single unbroken shot: no cuts, the framing barely moves, like a live event camera on a fixed arm.
Subjects: A man's hand in a navy suit sleeve, an index card, a microphone base and a pen.
Beat 1 [0.0s-5.0s]: The hand rests on the lectern beside the card. The fingers tap once, then lift slightly and settle again. The card stays in view the whole time.
Audio:
Beat 1: applause in a large hall. No speech.
{{NO_MUSIC}}
Style: Photorealistic live event footage, slightly soft focus, stage light.
{{NO_SUBS}}
```

### 4E · image-to-video · 16:9 · 5 s · keyframes KF-4K at start, KF-4E-END at end

Anna has seen the card. She looks at Klaus; he is still staring at Felix.

**KF-4E-END · edit of KF-4K**

`Run: python3 flux.py --draft draft-3 --scene scene-3 image KF-4E-END --images draft-3/out/scene-3/keyframes/KF-4K.jpg`

```
Image 1 is a painted man seated in an auditorium audience beside a woman in a mustard cardigan. Change only the woman: she has turned her head to look up at the painted man beside her, her face clearly visible, worried and thoughtful, her pen still. Keep the painted man exactly as in image 1, still looking towards the stage, an Old Master oil painting, and keep everyone else, the room, the framing and the light exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-3 video 4E --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-3/keyframes/KF-4K.jpg draft-3/out/scene-3/keyframes/KF-4E-END.jpg`

```
Core summary: In the audience of a company all-hands, a quiet accountant sees something alarming on the big screen and turns to look at the painted pirate beside her, who is still staring at the stage.
Scene: A company auditorium in daytime, inside the audience. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{KLAUS}} At his side: {{ANNA_2026}}
Beat 1 [0.0s-2.0s]: Anna looks towards the screen beyond the camera, and her eyes narrow slightly as she reads something. Klaus stares at the stage, arms folded.
Beat 2 [2.0s-5.0s]: Anna slowly turns her head and looks up at Klaus, worried. Klaus does not notice and keeps staring at the stage, very still.
Audio:
Beat 1-2: applause in a large hall, dying away. No speech.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

## Scene 5 — The list · 16:9 with one 21:9 insert (`draft-3/scene-4.md`)

Night, the open-plan office. Renders are filed in `draft-3/out/scene-4/`. Reused from draft 2: 5A-1 take 2, 5A-2 take 2 and 5D take 1 (Anna laying the pages, "You are on it" / "I formatted it"), all in the same night office with the lantern.

Continuity rules for this scene:
- 5M matches the last frame of scene 3: KF-5M is an edit of a frame grabbed from `out/scene-3/video/4E.draft.mp4` at the cut (4.55 s), so Anna's face is the same size and in the same place.
- The page inserts (5L, 5T, 5X) are all edits of one desk-top frame, KF-5L, so the desk, the lantern and the list never move.
- The list is numbered 1 to 11 with ANNA WEBER first. The exit-package sheet has one highlighted line: K. STÖRTEBEKER — VOLUNTARY EXIT PACKAGE — APPROVED: CEO. FLUX writes the text; if it comes out garbled, the page is regenerated blank and the text is added in the edit.
- Voices: Klaus is George, Anna is her ElevenLabs voice, both through `tools/voice.py`; all four lines in the reused takes are read fresh and fitted to the mouths. Klaus's V.O. over 5C is added in the edit.
- **Takes (10 Dec):** one take of every clip; all used. Keyframe rerolls: KF-5M (take 1 was refused by moderation as an edit of the scene 3 frame; take 2, an edit of that frame alone, came back as a close-up; take 3 is built from A-2026 and P-OFFICE-NIGHT with Anna placed where she sits in 4E); KF-5X-END (take 1 kept the modern title and invented names; take 2 asks for illegible old script); KF-5C (takes 1 and 2 had jeans and trainers; take 3 is an edit of take 2 that changes only the clothes, then cropped to 21:9 as KF-5C-219, which also crops most of a twelfth sailor out). Rejected stills are in `takes/`.
- **Re-edit (10 Dec):** the tear and "I formatted it." are cut. 5T is used only for its first 1.6 s (the sheet being laid down, punched in so the line reads); 5X (the palm turning the list to parchment) is no longer used. The way into 1400 is a thought zoom built in the edit by `cut_scene4.py`: an accelerating zoompan into Klaus's head in 5D (from 1.3 s, 1x to 5x over 2 s), a 0.5 s dissolve, and 5C pulling back from Anna (3x to 1x over 1.8 s). Klaus's V.O. starts 0.7 s into the zoom.
- **Known faults:** the reused draft 2 office takes (5A-1, 5A-2, 5D) are lit brighter than the new night shots 5M and 5W; the zoom's last half second enlarges a draft-resolution frame 5x, so it goes soft (the dissolve covers most of it).

### 5M · image-to-video · 16:9 · 5 s · keyframe KF-5M

**KF-5M · edit of GRAB-4E-cut (scene 3's last frame)**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5M --images draft-3/out/scene-4/keyframes/GRAB-4E-cut.jpg cast/characters/A-2026.jpg`

```
Image 1 is a frame from a film. Image 2 is Anna. Keep the woman on the right of image 1 exactly as she is: Anna from image 2, the same face, the same worried expression, the same size and the same position in the frame, the same mustard cardigan. Change everything else: it is now night and she sits alone at her own desk in a dark, empty open-plan office, lit only by the cold blue-white glow of a computer monitor just in front of her, below the frame. Her reading glasses are now down on her nose, and she looks at the screen. Remove the painted man and every other person. Behind her, out of focus, the dark office: empty desks, chairs pushed in, sleeping screens, and through distant windows the lights of harbour cranes. Photorealistic, low light, cold monitor light on her face. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-4 video 5M --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-4/keyframes/KF-5M.jpg`

```
Core summary: Late at night in an empty office, a tired accountant lit only by her monitor scrolls through files, worried, looking for something.
Scene: A dark, empty open-plan office at night. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{ANNA_2026}} Her reading glasses are on her nose.
Beat 1 [0.0s-5.0s]: Anna reads her screen, eyes moving across lines of text, her hand scrolling a mouse just below the frame. The cold light of the monitor flickers slightly on her face as pages change. Her expression hardens as she finds something.
Audio:
Beat 1: no speech. The soft click of a mouse wheel, the hum of a computer.
Ambience: a silent empty office at night, a distant air-conditioning hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} Night: the only light is her monitor.
{{NO_SUBS}}
```

### 5W · image-to-video · 16:9 · 6 s · keyframe KF-5W

The pull-back: the floor is empty. She prints.

**KF-5W · 16:9 · image 1 = A-2026, image 2 = P-OFFICE-NIGHT**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5W --aspect 16:9 --resolution fhd --images cast/characters/A-2026.jpg cast/plates/P-OFFICE-NIGHT.jpg`

```
Image 1 is Anna. Image 2 is an open-plan office at night. A wide shot of the dark, completely empty office of image 2. In the middle ground on the right, Anna from image 1 sits alone at a desk, small in the frame, lit only by the cold glow of her monitor. In the left foreground, an office printer on a low cabinet, its display dark. Far away at the back of the floor, down a long row of empty desks, one warm amber glow: a brass ship's lantern burning on a desk, with the dim silhouette of a big man in a long coat sitting behind it. Everything else is dark: chairs pushed in, screens asleep, and through the windows the lights of Hamburg harbour cranes. Photorealistic, very low light. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-4 video 5W --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-4/keyframes/KF-5W.jpg`

```
Core summary: In a dark, empty office at night, an accountant clicks print and an office printer wakes up and pushes out pages; far away, a lantern burns on one desk.
Scene: A dark, empty open-plan office at night. One single unbroken shot from a fixed tripod: no cuts, no zoom, the framing never changes.
Subjects: {{ANNA_2026}} She is small in the frame, at her desk.
Beat 1 [0.0s-1.5s]: Anna, at her monitor, clicks the mouse once.
Beat 2 [1.5s-4.5s]: In the foreground the printer wakes: its display lights up green, it whirs, and it pushes out three printed pages one after another into its tray.
Beat 3 [4.5s-6.0s]: Anna stands up from her desk and walks towards the printer.
Audio:
Beat 1: one mouse click.
Beat 2: a laser printer waking, whirring and printing three pages.
Beat 3: footsteps on carpet.
Ambience: a silent empty office at night.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} Night: the only light is her monitor, the printer's display and the lantern far away.
{{NO_SUBS}}
```

### 5L · image-to-video · 16:9 · 5 s · keyframe KF-5L

**KF-5L · edit of draft 1's KF-5B**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5L --images draft-1/out/keyframes/KF-5B.jpg`

```
Image 1 is a printed page on a desk beside a lantern, with a painted hand. Keep the desk, the lantern, the light, the painted hand and the framing exactly as in image 1. Replace everything printed on the page with this, in clean black typewriter-style capitals, large and legible, the title at the top and one name per line below it, left-aligned with the numbers: the title "WORKFORCE OPTIMIZATION — PHASE 1", then the list "1. ANNA WEBER, 2. JÜRGEN BRANDT, 3. PETRA KOCH, 4. MEHMET YILDIZ, 5. THOMAS KRÜGER, 6. LENA HOFFMANN, 7. DIETER SCHULZ, 8. AYLIN DEMIR, 9. MARKUS BECK, 10. SVENJA LANGE, 11. OLAF PETERSEN". Exactly eleven numbered lines, nothing else on the page. The painted index finger rests at the bottom of the list, on line 11.
```

`Run: python3 flux.py --draft draft-3 --scene scene-4 video 5L --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-4/keyframes/KF-5L.jpg`

```
Core summary: Under a lantern at night, a painted captain's finger runs down a printed list of eleven names and comes to rest on the first one.
Scene: A close-up from above of a printed list on a desk beside a brass ship's lantern. One single unbroken shot from a fixed camera: no cuts, the framing never changes, and the page never moves.
Subjects: A big weathered hand, a living Old Master oil painting with thick brushstrokes and amber varnish, in an oxblood wool sleeve.
Beat 1 [0.0s-2.5s]: The painted index finger moves slowly up the list, line by line, from the bottom name towards the top.
Beat 2 [2.5s-5.0s]: It stops on the first name, line 1, and stays there, pressing lightly on the paper.
Audio:
Beat 1-2: no speech. The faint brush of a fingertip on paper, the hiss of the lantern.
{{NO_MUSIC}}
Style: Photorealistic close-up at night in warm lantern light; only the hand is painted. The printed text on the page stays sharp, still and unchanged.
{{NO_SUBS}}
```

### 5T · image-to-video · 16:9 · 6 s · keyframes KF-5P at start, KF-5T-END at end

**KF-5P · edit of KF-5L**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5P --images draft-3/out/scene-4/keyframes/KF-5L.jpg`

```
Image 1 is a printed list on a desk beside a lantern. Keep the list, the desk, the lantern, the light and the framing exactly as in image 1, and remove the painted hand. Add a second printed sheet lying on the desk beside the list, partly overlapping its edge, slightly rotated. The second sheet is mostly small grey body text, but one single line across its middle is highlighted in bright yellow highlighter and reads, in large black capitals: "K. STÖRTEBEKER — VOLUNTARY EXIT PACKAGE — APPROVED: CEO". A real woman's hand in a mustard cardigan sleeve is just withdrawing at the edge of the frame. Photorealistic.
```

**KF-5T-END · edit of KF-5P**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5T-END --images draft-3/out/scene-4/keyframes/KF-5P.jpg`

```
Image 1 is two sheets on a desk beside a lantern. Change only this: the woman's hand is gone, and the highlighted strip has been torn cleanly out of the second sheet along the highlighted line, leaving a rough torn edge and a gap where it was. The list of eleven names beside it is untouched. Keep everything else exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-4 video 5T --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-4/keyframes/KF-5P.jpg draft-3/out/scene-4/keyframes/KF-5T-END.jpg`

```
Core summary: A painted captain reads one highlighted line on a sheet of paper, folds the sheet along it and tears the strip off cleanly, then takes it away.
Scene: A close-up from above of two sheets of paper on a desk beside a brass ship's lantern. One single unbroken shot from a fixed camera: no cuts, the framing never changes.
Subjects: Two big weathered hands, a living Old Master oil painting with thick brushstrokes and amber varnish, in oxblood wool sleeves. A real woman's hand in a mustard cardigan sleeve at the start.
Beat 1 [0.0s-1.0s]: The woman's hand finishes laying the second sheet beside the list and withdraws out of frame.
Beat 2 [1.0s-2.0s]: The painted hands come into frame and rest either side of the highlighted line.
Beat 3 [2.0s-4.5s]: The painted hands fold the sheet sharply along the highlighted line and tear the highlighted strip off cleanly in one slow pull.
Beat 4 [4.5s-6.0s]: One painted hand lifts the torn strip up and out of the top of the frame. The list of eleven names stays where it is.
Audio:
Beat 3: a crisp fold, then a slow paper tear.
Ambience: a silent office at night, the hiss of the lantern.
{{NO_MUSIC}}
Style: Photorealistic close-up at night in warm lantern light; only the captain's hands are painted.
{{NO_SUBS}}
```

### 5X · image-to-video · 16:9 · 6 s · keyframes KF-5X at start, KF-5X-END at end

His palm on the eleven names; the paint turns the list into a ship's roll.

**KF-5X · edit of KF-5T-END · image 2 = K-02**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5X --images draft-3/out/scene-4/keyframes/KF-5T-END.jpg cast/characters/K-02.jpg`

```
Image 1 is a printed list of eleven names on a desk beside a lantern, with a torn sheet beside it. Image 2 is Klaus, a man who is an Old Master oil painting. Add Klaus's right hand from image 2, painted exactly like him with thick brushstrokes and amber varnish, in his oxblood wool sleeve, laid flat on the list of names, covering the middle of the list with the palm, the fingers spread. Keep the list, the desk, the lantern, the light and the framing exactly as in image 1.
```

**KF-5X-END · edit of KF-5X**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5X-END --images draft-3/out/scene-4/keyframes/KF-5X.jpg`

```
Image 1 is a painted hand on a printed list beside a lantern. Turn the whole frame into an Old Master oil painting of the year 1400: the printed office paper becomes an old yellowed parchment ship's muster roll, the eleven typed names become eleven names written in brown ink in a captain's hand, the desk becomes a rough timber sea chest, and the brass lantern becomes a ship's horn lantern. The painted hand stays exactly where it is. Thick visible brushstrokes, warm amber varnish, candle light. No modern objects.
```

`Run: python3 flux.py --draft draft-3 --scene scene-4 video 5X --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-4/keyframes/KF-5X.jpg draft-3/out/scene-4/keyframes/KF-5X-END.jpg`

```
Core summary: Under a painted captain's palm, a modern printed list of names turns into a 1400 ship's muster roll as oil paint spreads out from his hand.
Scene: A close-up from above of a hand on a list beside a lantern. One single unbroken shot from a fixed camera: no cuts, the framing never changes, and the hand never moves.
Subjects: A big weathered hand, a living Old Master oil painting, in an oxblood wool sleeve, flat on the page.
Beat 1 [0.0s-1.0s]: The painted hand rests flat on the printed list. Everything else is a real photograph.
Beat 2 [1.0s-5.0s]: {{PAINT_SPREAD}} It starts at the edges of his palm and fingers: the white paper yellows into parchment, the typed names blur and re-form as brown ink handwriting, the desk becomes rough timber, the lantern becomes an old horn lantern.
Beat 3 [5.0s-6.0s]: The whole frame is an oil painting of a ship's muster roll under the captain's hand.
Audio:
Beat 1: the hiss of the lantern.
Beat 2-3: the office hum fades into creaking timber, wind and the slap of waves.
{{NO_MUSIC}}
Style: Starts as a photographic night close-up with one painted hand; ends as a moving Old Master oil painting in candle light.
{{NO_SUBS}}
```

### 5C · image-to-video · 21:9 · 5 s · keyframe KF-5C

1400: his crew. Klaus's V.O. ("I have lost a ship. I have never lost a crew.") is added in the edit.

**KF-5C · 21:9 · image 1 = A-1400, image 2 = E-1400, image 3 = P-DECK**

`Run: python3 flux.py --draft draft-3 --scene scene-4 image KF-5C --aspect 21:9 --resolution fhd --images cast/characters/A-1400.jpg cast/characters/E-1400.jpg cast/plates/P-DECK.jpg`

```
Image 1 is Anna in 1400. Image 2 is a line-up of eleven people. Image 3 is the deck of a medieval cog. A wide shot on the deck of the cog in image 3 at dusk, the last orange light low on the horizon under heavy grey clouds, the sea running high. Eleven sailors stand in a single line across the deck, facing the camera as if facing their captain, steady on the heaving deck: the same eleven people as image 2, with the same faces, now in worn linen shirts, leather vests and wool hoods. Anna from image 1, in her leather vest and headscarf, stands first in the line, nearest the camera on the left. Wind in their clothes, spray in the air, the patched square sail above them. A moving Old Master oil painting, edge to edge: thick brushstrokes, warm amber varnish, fine craquelure, dusk light. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-4 video 5C --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-4/keyframes/KF-5C.jpg`

```
Core summary: At dusk on a heaving medieval deck, eleven sailors stand in a line facing their captain, steady and loyal, wind and spray around them.
Scene: The deck of a medieval cog at sea at dusk, 1400. One single unbroken shot: a very slow push in towards the line, no cuts.
Subjects: {{ELEVEN_1400}} Anna, in a leather vest and headscarf, stands first in the line.
Beat 1 [0.0s-5.0s]: The eleven stand in their line, swaying with the deck, looking straight at the camera. Wind pulls at their hoods and shirts; spray blows across the deck. Anna lifts her chin slightly. Nobody speaks.
Audio:
Beat 1: no speech. Strong wind, creaking timber, the sail cracking, waves against the hull.
{{NO_MUSIC}}
Style: {{LOOK_1400}} Dusk light.
{{NO_SUBS}}
```


## Scene 6 — The bargain · 16:9 in the office, 21:9 in 1400 (`draft-3/scene-5.md`)

Renders are filed in `draft-3/out/scene-5/`. Reused: draft 1's 6A (the 1400 square), 6B (the Official) and 6C (Sabine at the HR desk: she slides the letter at 0.5 s, then speaks), and draft 2's 6D take 1 (Klaus at the desk, the eleven with boxes behind the glass; its "And my crew?" at 2.0–3.5 s is cut out, he looks back at 5 s and pushes the letter back at 6.5–8 s).

Continuity rules for this scene:
- 6S starts on 6D's last frame (`GRAB-6D-end.jpg`), so the walk-out is continuous.
- The corridor is the one behind 6D's glass wall: carpeted, a glass wall of offices on one side, tall windows onto the harbour cranes on the other. KF-6R and KF-6V are built from the 6D frame so it stays the same corridor.
- The eleven are E-2026 with boxes; Anna (mustard cardigan) is first in the line.
- Klaus says nothing in this scene. Sabine's two lines and the Official's line are read in her ElevenLabs voice. The faint roar echo under the fall-in is added in the edit.

### 6S · image-to-video · 16:9 · 6 s · keyframe GRAB-6D-end

`Run: python3 flux.py --draft draft-3 --scene scene-5 video 6S --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-5/keyframes/GRAB-6D-end.jpg`

```
Core summary: A painted pirate captain leaves an unopened letter on an HR desk, stands up without a word and walks out of the office.
Scene: A small human resources office with a glass wall onto a corridor. One single unbroken shot from a fixed camera: no cuts, no zoom, the framing never changes.
Subjects: {{KLAUS}} Behind the glass: {{ELEVEN_2026}} They hold cardboard boxes.
Beat 1 [0.0s-1.5s]: Klaus takes his hand off the letter, leaving it on the desk unopened, and looks straight ahead for a moment.
Beat 2 [1.5s-3.5s]: He stands up slowly from the chair, tall, and pushes the chair back.
Beat 3 [3.5s-6.0s]: He turns and walks out of the office to the left of the frame, towards the corridor, without looking back. The letter stays on the desk. Behind the glass, the eleven turn their heads to watch him go.
Audio:
Beat 1-3: no speech. A chair scraping back, heavy boots on carpet.
Ambience: soft air conditioning, a clock ticking.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 6R · image-to-video · 16:9 · 8 s · keyframe KF-6R

The walk-past and the fall-in, in one frontal shot down the corridor.

**KF-6R · 16:9 · image 1 = GRAB-6D-end, image 2 = K-02, image 3 = E-2026**

`Run: python3 flux.py --draft draft-3 --scene scene-5 image KF-6R --aspect 16:9 --resolution fhd --images draft-3/out/scene-5/keyframes/GRAB-6D-end.jpg cast/characters/K-02.jpg cast/characters/E-2026.jpg`

```
Image 1 shows an office corridor behind a glass wall. Image 2 is Klaus, a man who is a living Old Master oil painting. Image 3 is eleven office workers. A wide frontal shot looking straight down the long carpeted office corridor of image 1: tall windows onto the grey harbour cranes on the right, a glass wall of offices on the left, fluorescent ceiling lights. The eleven office workers of image 3 stand in a line along the left wall, one behind the other, facing into the corridor, each holding a cardboard box of desk belongings; the woman in the mustard cardigan stands nearest the camera. Klaus from image 2 walks down the middle of the corridor towards the camera, in the middle distance, his long oxblood coat moving, his eyes straight ahead. Only Klaus is painted, with thick brushstrokes and amber varnish; the corridor and the eleven are a real photograph with no paint texture. Grey morning light. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-5 video 6R --mode i2v --aspect 16:9 --duration 8 --keyframes draft-3/out/scene-5/keyframes/KF-6R.jpg`

```
Core summary: A painted pirate captain walks down an office corridor past eleven laid-off workers holding boxes, without looking at them; one by one they put their boxes down and fall in behind him.
Scene: A long carpeted office corridor in grey morning light. One single unbroken shot: the camera slowly backs away down the corridor in front of him, keeping him in the centre. No cuts.
Subjects: {{KLAUS}} Along the left wall: {{ELEVEN_2026}} Each holds a cardboard box. Anna, in a mustard cardigan, is nearest the camera.
Beat 1 [0.0s-3.0s]: Klaus walks steadily towards the camera down the middle of the corridor, eyes straight ahead, passing the line of workers without turning his head.
Beat 2 [3.0s-5.5s]: As he passes, the first worker sets her box down on the floor and steps in behind him, walking. Then the next one does the same, then the next.
Beat 3 [5.5s-8.0s]: More and more of them put their boxes down and fall in, until a line of workers walks behind Klaus in single file. The abandoned boxes stand in a row along the wall.
Audio:
Beat 1-3: no speech. Footsteps on carpet multiplying, cardboard boxes set down one after another.
Ambience: office air conditioning, distant phones.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 6V · image-to-video · 16:9 · 6 s · keyframe KF-6V

Voss laughs on the phone, his back to the glass, while the twelve file past behind him.

**KF-6V · 16:9 · image 1 = V-2026, image 2 = GRAB-6D-end** (take 1 put him out in the corridor; take 2 is used)

`Run: python3 flux.py --draft draft-3 --scene scene-5 image KF-6V --aspect 16:9 --resolution fhd --images cast/characters/V-2026.jpg draft-3/out/scene-5/keyframes/GRAB-6D-end.jpg`

```
Image 1 is Voss. Image 2 shows an office corridor with harbour windows. The camera is inside a large executive corner office, looking at Voss from image 1, who stands inside the office in the foreground, slightly right of centre, facing the camera, holding a phone to his ear and laughing, his free hand in his trouser pocket. Directly behind him, a floor-to-ceiling glass partition wall runs across the whole frame from left to right, parallel to the camera; through the glass, the empty carpeted office corridor of image 2 runs from left to right just beyond it, with the grey harbour cranes in tall windows on its far side. Beside him, a sleek empty executive desk and a leather chair. Photorealistic, grey morning light, documentary handheld feel. No text.
```


**KF-6V-B · edit of KF-6V take 2 · image 2 = K-02, image 3 = E-2026** (6V take 1 from KF-6V alone invented a different pirate and walked a line of strangers in suits through the office; take 2 starts with them already in the corridor; KF-6V-B take 1 had the eleven standing in a row facing the camera, take 2 had them walking in profile but with Klaus at the back; take 3 puts him at the front)

`Run: python3 flux.py --draft draft-3 --scene scene-5 image KF-6V-B --images draft-3/out/scene-5/keyframes/KF-6V.2.jpg cast/characters/K-02.jpg cast/characters/E-2026.jpg`

```
Image 1 is a man laughing on the phone in a glass-walled office. Image 2 is Klaus, a man who is a living Old Master oil painting. Image 3 is eleven office workers. Keep the man on the phone, the office, the desk, the glass wall, the light and the framing exactly as in image 1. Outside the office, beyond the glass wall behind him, in the corridor on the left half of the frame: a procession walking from left to right, seen side-on in profile mid-stride, all heading right. Klaus from image 2 leads it: he is at the front, the rightmost person in the line, just left of the man on the phone, in his long oxblood coat, eyes straight ahead, painted with thick brushstrokes and amber varnish. Following him, further to the left, the eleven office workers of image 3 walk in single file one behind another, empty-handed; the woman in the mustard cardigan is directly behind Klaus, and the line trails back to the left edge of the glass. Nobody faces the camera. They are on the far side of the glass, in the corridor, further from the camera than the man on the phone and smaller in the frame. Everyone except Klaus is photographic. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-5 video 6V --mode i2v --aspect 16:9 --duration 6 --keyframes draft-3/out/scene-5/keyframes/KF-6V-B.3.jpg`

```
Core summary: A CEO laughs on the phone in his glass office, back turned to the corridor, while behind him through the glass a painted pirate captain leads a line of eleven office workers past; he never turns around.
Scene: A glass-walled corner office. One single unbroken shot from a fixed camera: no cuts, no zoom, the framing never changes.
Subjects: {{VOSS_2026}} In the corridor behind the glass: {{KLAUS}} and behind him {{ELEVEN_2026}}
Beat 1 [0.0s-6.0s]: Voss, phone to his ear, laughs and talks, relaxed, facing the camera, and never turns around. Behind him, on the far side of the glass wall, out in the corridor, Klaus walks steadily from left to right with the eleven office workers following him in single file, empty-handed, steady and silent. They stay in the corridor behind the glass the whole time and never enter the office; Klaus walks out of the right side of the glass and the line keeps filing past behind Voss.
Audio:
Beat 1-3: Voss laughs and says, "No, no, it's all handled."
{{V_VOSS}}
Ambience: muffled footsteps through glass, office hum.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} Klaus is the only painted figure, an Old Master oil painting with thick brushstrokes and amber varnish; everything and everyone else is photorealistic.
{{NO_SUBS}}
```

## Scene 7 — The plan · 16:9, opening to 21:9 on the last line (`draft-3/scene-6.md`)

Renders are filed in `draft-3/out/scene-6/`. Straight on from scene 5's walk-out: the same grey morning, outside the Hansa Global tower on the harbour front.

Continuity rules for this scene:
- No yacht is seen here: the offsite is still days away, and SYNERGY is first seen in the offsite scene.
- The twelve carry nothing: the boxes were left in the corridor.
- The phone's reminder is drawn in the edit over a blank bright screen, so its text is exact: REMINDER · EXECUTIVE OFFSITE / Fri 09:00 · aboard MY SYNERGY / Board + CEO only · Catering: unconfirmed.
- 7F starts on 7E's last frame (`GRAB-7E-end.jpg`). Anna is left of centre, Klaus right.
- Voices: Anna in her ElevenLabs voice, Klaus in his (`tools/voice.py`, one read for the scene).

### 7E · image-to-video · 16:9 · 8 s · keyframe KF-7E

**KF-7E · 16:9 · image 1 = K-02, image 2 = E-2026** (takes 1 and 2 were refused by moderation, "Protected Content", with A-2026 as a third image; take 3 uses only K-02 and E-2026, where Anna is the woman in the mustard cardigan)

`Run: python3 flux.py --draft draft-3 --scene scene-6 image KF-7E --aspect 16:9 --resolution fhd --images cast/characters/K-02.jpg cast/characters/E-2026.jpg`

```
Image 1 is Klaus, a man who is a living Old Master oil painting. Image 2 is eleven office workers. A medium shot on the pavement outside a modern glass office building by a harbour on a grey, windy morning; behind them the building's revolving door, and across the street grey water and container cranes. Klaus from image 1 stands in front, right of centre, in his long oxblood coat, looking ahead past the camera. The woman in the mustard cardigan from image 2 stands at his right shoulder, left of centre, looking up at him. Behind them, the ten other office workers from image 2 stand together, empty-handed, waiting. Only Klaus is painted, with thick brushstrokes and amber varnish; the street, the tower and every other person are a real photograph with no paint texture. No boats close by. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-6 video 7E --mode i2v --aspect 16:9 --duration 8 --keyframes draft-3/out/scene-6/keyframes/KF-7E.jpg`

```
Core summary: Outside the office tower they have just walked out of, a tired accountant sarcastically asks a painted pirate captain, their team leader, whether they mutiny now; he flatly says no.
Scene: A pavement outside a glass office tower on the Hamburg harbour front, grey windy morning. One single unbroken shot, handheld but steady: no cuts, no zoom.
Subjects: {{KLAUS}} At his shoulder: {{ANNA_2026}} Behind them: {{ELEVEN_2026}} They carry nothing.
Beat 1 [0.0s-5.0s]: Anna looks up at Klaus and speaks, dry and sarcastic, with a small shrug.
Beat 2 [5.0s-7.0s]: Klaus answers flatly, eyes ahead, without looking at her.
Beat 3 [7.0s-8.0s]: Silence. Wind in their hair and clothes.
Audio:
Beat 1: Anna says, "So we all lost our jobs. Great! Klaus, as team leader, what's next? A mutiny?"
Beat 2: Klaus says, "No. Mutinies get you hanged."
{{V_KLAUS}} {{V_ANNA}}
Ambience: wind, gulls, distant harbour traffic.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 7F · image-to-video · 16:9 · 8 s · keyframe GRAB-7E-end (7E's last frame)

`Run: python3 flux.py --draft draft-3 --scene scene-6 video 7F --mode i2v --aspect 16:9 --duration 8 --keyframes draft-3/out/scene-6/keyframes/GRAB-7E-end.jpg`

```
Core summary: The accountant asks what then; the painted captain has no answer; her phone buzzes, she rolls her eyes at it, and he takes the phone out of her hand.
Scene: A pavement outside a glass office tower on the Hamburg harbour front, grey windy morning. One single unbroken shot, handheld but steady: no cuts, no zoom.
Subjects: {{KLAUS}} At his shoulder: {{ANNA_2026}} Behind them: {{ELEVEN_2026}} They carry nothing.
Beat 1 [0.0s-1.0s]: Anna speaks, flat.
Beat 2 [1.0s-3.0s]: Klaus says nothing. Silence; the wind; the others wait.
Beat 3 [3.0s-6.0s]: A phone buzzes in Anna's cardigan pocket. She takes it out, glances at the screen, rolls her eyes and speaks, disgusted.
Beat 4 [6.0s-8.0s]: As she lowers the phone to put it away, Klaus reaches over and takes it out of her hand, and looks down at the screen.
Audio:
Beat 1: Anna says, "Then what?"
Beat 3: a phone vibrating, then Anna says, "Unbelievable. They haven't even taken me off the calendar."
{{V_ANNA}}
Ambience: wind, gulls, distant harbour traffic.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 7P · still insert · 16:9 · keyframe KF-7P (pushed in and the reminder drawn in the edit)

**KF-7P · 16:9 · image 1 = K-02**

`Run: python3 flux.py --draft draft-3 --scene scene-6 image KF-7P --aspect 16:9 --resolution fhd --images cast/characters/K-02.jpg`

```
Image 1 is Klaus, a man who is a living Old Master oil painting. A close-up from over his shoulder of Klaus's big weathered right hand, painted like him with thick brushstrokes and amber varnish, in his oxblood wool sleeve, holding a smartphone upright in the middle of the frame. The phone is a real photographic phone; its screen is plain, bright and completely blank white, facing the camera squarely, with no icons and no text. Behind it, out of focus: a grey windy morning on the Hamburg harbour front, the water and the cranes. Shallow depth of field. No text anywhere.
```

### 7K · image-to-video · 21:9 · 5 s · keyframes KF-7K at start, KF-7K-END at end

**KF-7K · 21:9 · image 1 = K-02**

`Run: python3 flux.py --draft draft-3 --scene scene-6 image KF-7K --aspect 21:9 --resolution fhd --images cast/characters/K-02.jpg`

```
Image 1 is Klaus, a man who is a living Old Master oil painting. A close-up of Klaus from image 1 outdoors on a grey windy morning on the Hamburg harbour front, looking down slightly at a phone in his hand just below the frame, reading, his face serious. Wind moves loose strands of his hair. Behind him, out of focus, the cranes and the grey water. Only Klaus is painted, with thick brushstrokes, amber varnish and fine craquelure on his face; the background is a real photograph. No text.
```

**KF-7K-END · edit of KF-7K** (7K take 1 from KF-7K alone only read the phone: no smile, no line)

`Run: python3 flux.py --draft draft-3 --scene scene-6 image KF-7K-END --images draft-3/out/scene-6/keyframes/KF-7K.jpg`

```
Image 1 is a close-up of a painted man reading a phone. Change only his face: he has lifted his eyes from the phone and looks straight ahead past the camera, and a slow, knowing, slightly dangerous smile has spread across his face, his lips parted as if about to speak. Keep his Old Master oil-painting rendering, his hair, his coat, the background, the light and the framing exactly as in image 1.
```

`Run: python3 flux.py --draft draft-3 --scene scene-6 video 7K --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-6/keyframes/KF-7K.jpg draft-3/out/scene-6/keyframes/KF-7K-END.jpg`

```
Core summary: A painted pirate captain reads something on a phone in his hand, smiles slowly for the first time, and announces the plan.
Scene: Outdoors on the Hamburg harbour front, grey windy morning. One single unbroken close-up: no cuts, a very slow push in.
Subjects: {{KLAUS}}
Beat 1 [0.0s-2.0s]: Klaus reads, eyes moving across a small screen just below the frame. Nothing moves but his eyes and the wind in his hair.
Beat 2 [2.0s-3.0s]: A slow smile spreads across his face.
Beat 3 [3.0s-5.0s]: He lifts his eyes and speaks quietly, certain.
Audio:
Beat 3: Klaus says, "Friday. We sail."
{{V_KLAUS}}
Ambience: wind, gulls.
{{NO_MUSIC}}
Style: Klaus is a living Old Master oil painting, thick brushstrokes and amber varnish, in front of a photographic grey Hamburg harbour.
{{NO_SUBS}}

### 7S · image-to-video · 21:9 · 6 s · keyframe KF-7S (the flashback: "We sail.")

Instead of black after the smile: a match dissolve on his face from 7K's last frame into 1400, and a pull back to his cog under full sail. "Friday." plays on the smile in 7K, "We sail." on the ship.

**KF-7S · edit of GRAB-7K-end (7K take 2 at 4.95 s)**

`Run: python3 flux.py --draft draft-3 --scene scene-6 image KF-7S --images draft-3/out/scene-6/keyframes/GRAB-7K-end.jpg`

```
Image 1 is a close-up of a painted man on a harbour front. Keep the man exactly as he is: the same face, the same smile, the same size and the same position in the frame, the same hair blowing in the wind, his oxblood coat. Change everything else into the year 1400: he now stands at the bow of a medieval wooden cog at sea, at dawn, the patched square sail and rigging behind him, the sea and the sky golden and wind-swept; no cranes, no city, no modern objects, no phone. The whole frame is a moving Old Master oil painting: thick visible brushstrokes, warm amber varnish, fine craquelure.
```

`Run: python3 flux.py --draft draft-3 --scene scene-6 video 7S --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-6/keyframes/KF-7S.jpg`

```
Core summary: A smiling pirate captain at the bow of his medieval cog at dawn; the camera pulls back to reveal the ship under full sail, his crew at the ropes, heading out to sea.
Scene: The open North Sea at dawn, 1400. One single unbroken shot: the camera starts close on his face and pulls back and up smoothly, away from the ship, until the whole cog is seen under full sail. No cuts.
Subjects: {{KLAUS}} Behind him on deck: {{ELEVEN_1400}}
Beat 1 [0.0s-1.5s]: Close on Klaus at the bow, smiling into the wind, looking ahead.
Beat 2 [1.5s-6.0s]: The camera pulls back and rises: the bow, the deck, the crew hauling ropes, the square sail filling with wind, and finally the whole cog cutting through golden waves towards the horizon.
Audio:
Beat 1-2: no speech. Wind, the sail cracking full, waves against the hull, creaking timber.
{{NO_MUSIC}}
Style: {{LOOK_1400}} Dawn light.
{{NO_SUBS}}
```

## Scene 8 — The boarding · 21:9 (`draft-3/scene-7.md`)

Renders are filed in `draft-3/out/scene-7/`. Reused from draft 2: 8B (the sun deck, Voss raises his glass, Felix on the sofa), 8F take 4 (from above, the water turns to paint and the cog comes alongside) and 8G (Voss lowers his glass, "Wait. This is piracy.").

Continuity rules for this scene:
- The yacht is draft 2's SYNERGY (P-SUNDECK): white, teak deck, chrome rail, grey Elbe, cranes and red-brick warehouses behind. Everything on it is photographic.
- The cog and everything on it is oil paint. The eleven are photographic, even on the cog: office clothes, lanyards. Klaus is painted, in his oxblood coat (no steward's jacket: nobody is in catering whites).
- Anna wears her mustard cardigan and is always nearest Klaus.
- Voices: read in the ElevenLabs voices by `tools/voice.py`; FLUX's own speech is only a guide for the mouths.

### 8N · image-to-video · 21:9 · 6 s · keyframe KF-8N

**KF-8N · 21:9 · image 1 = K-02, image 2 = E-2026, image 3 = P-DECK**

`Run: python3 flux.py --draft draft-3 --scene scene-7 image KF-8N --aspect 21:9 --resolution fhd --images cast/characters/K-02.jpg cast/characters/E-2026.jpg cast/plates/P-DECK.jpg`

```
Image 1 is Klaus, a man who is a living Old Master oil painting. Image 2 is eleven office workers. Image 3 is the deck of a medieval wooden cog. On the deck of the cog from image 3, now in flat grey daylight on a wide grey river, not in a storm: Klaus from image 1 stands at the ship's rail on the right in his long oxblood coat, looking ahead off-frame. Beside him the woman in the mustard cardigan from image 2 grips the wooden rail with both hands and looks up at the patched sail, uneasy. Behind them on the deck the other ten office workers from image 2 stand among tarred ropes in their modern office clothes and lanyards, holding on, out of place. The ship, its sail, ropes and timber and Klaus are an oil painting with thick brushstrokes and amber varnish; the eleven office workers are real photographic people. Beyond the rail, across a strip of grey water, the white side of a modern motor yacht. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8N --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-7/keyframes/KF-8N.jpg`

```
Core summary: On the deck of a painted medieval ship, a nervous accountant in a mustard cardigan asks the painted pirate captain how old he is; he answers by handing her a grappling hook.
Scene: The deck of a medieval cog on a grey river in daylight, drawing alongside a modern yacht. One single unbroken shot, steady: no cuts.
Subjects: {{KLAUS}} Beside him: {{ANNA_2026}} Behind them: {{ELEVEN_2026}}
Beat 1 [0.0s-1.5s]: Anna grips the rail, looks up at the sail, down at the deck, then at Klaus.
Beat 2 [1.5s-4.0s]: She speaks to him, deadpan. He keeps looking ahead and does not answer.
Beat 3 [4.0s-6.0s]: Without a word, Klaus picks up an iron grappling hook on a coil of rope and holds it out to her. She takes it and stares at it.
Audio:
Beat 2: Anna says, "Klaus… how old are you, exactly?"
{{V_ANNA}}
Ambience: creaking timber, wind in a canvas sail, water against the hull.
{{NO_MUSIC}}
Style: The ship and Klaus are a living Old Master oil painting, thick brushstrokes and amber varnish; the office workers are photorealistic. Grey daylight.
{{NO_SUBS}}
```

### 8K · image-to-video · 21:9 · 5 s · keyframe KF-8K

**KF-8K · 21:9 · image 1 = P-SUNDECK**

`Run: python3 flux.py --draft draft-3 --scene scene-7 image KF-8K --aspect 21:9 --resolution fhd --images cast/plates/P-SUNDECK.jpg`

```
Image 1 is the sun deck of a white motor yacht. A low close-up along the polished chrome side rail of the yacht in image 1, the teak deck in the foreground, grey water beyond. Just beyond the rail, very close alongside, rises the dark tarred wooden hull of a medieval sailing ship, painted like an Old Master oil painting with thick brushstrokes, a patched canvas sail above it. The yacht is a real photograph. The rail is empty: no hooks yet, no people. Grey daylight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8K --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-7/keyframes/KF-8K.jpg`

```
Core summary: Iron grappling hooks fly over the chrome rail of a modern yacht from a medieval ship alongside, bite into the rail one after another, and their ropes pull taut.
Scene: A low close-up along a yacht's chrome rail, a painted wooden ship close alongside. One single unbroken shot from a fixed camera: no cuts.
Subjects: Three iron grappling hooks on thick hemp ropes.
Beat 1 [0.0s-1.0s]: The empty rail. The wooden hull looms beside it.
Beat 2 [1.0s-3.5s]: One after another, three iron grappling hooks arc over from the wooden ship, clang down onto the teak deck, drag back and bite into the chrome rail.
Beat 3 [3.5s-5.0s]: The three ropes pull taut and creak. A hand in a modern cardigan sleeve grabs the rail from outside.
Audio:
Beat 2: three heavy iron clangs on metal, scraping.
Beat 3: ropes creaking taut.
Ambience: wind, water between two hulls.
{{NO_MUSIC}}
Style: Photorealistic yacht in grey daylight; the wooden ship beside it is a moving Old Master oil painting.
{{NO_SUBS}}
```

### 8S · image-to-video · 21:9 · 6 s · keyframe KF-8S

**KF-8S · 21:9 · image 1 = P-SUNDECK, image 2 = E-2026**

`Run: python3 flux.py --draft draft-3 --scene scene-7 image KF-8S --aspect 21:9 --resolution fhd --images cast/plates/P-SUNDECK.jpg cast/characters/E-2026.jpg`

```
Image 1 is the sun deck of a white motor yacht. Image 2 is eleven office workers. A wide shot across the sun deck of the yacht in image 1. Along the far chrome rail, iron grappling hooks on ropes are hooked over the rail, and the office workers from image 2, in their office clothes and lanyards, are climbing over the rail onto the deck: two already on deck, three astride the rail, more hands and heads coming up behind. Beyond the rail, close alongside, the dark painted hull and patched sail of a medieval ship, an oil painting. In the foreground, a white catering trolley laden with canapés and champagne glasses. The yacht and the people are a real photograph. Grey daylight, harbour cranes in the distance. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8S --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-7/keyframes/KF-8S.jpg`

```
Core summary: Eleven ordinary office workers clamber awkwardly over the rail of a luxury yacht from a medieval ship alongside, and knock over a catering trolley.
Scene: The sun deck of a white motor yacht on a grey river. One single unbroken wide shot, handheld: no cuts.
Subjects: {{ELEVEN_2026}} Anna, in a mustard cardigan, among the first.
Beat 1 [0.0s-3.5s]: The office workers swing their legs over the chrome rail and drop onto the deck one after another, lanyards flying, clumsy but determined, helping each other over.
Beat 2 [3.5s-6.0s]: One of them stumbles into the catering trolley. It tips over: canapés and champagne glasses slide and scatter across the teak deck.
Audio:
Beat 1: shoes landing on a wooden deck, grunts of effort, ropes creaking.
Beat 2: a trolley crashing over, glasses smashing.
Ambience: wind, water.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} On a yacht deck in grey daylight; the wooden ship alongside is an oil painting.
{{NO_SUBS}}
```

### 8T · image-to-video · 21:9 · 5 s · keyframe KF-8T

**KF-8T · 21:9 · image 1 = F-2026, image 2 = P-SUNDECK**

`Run: python3 flux.py --draft draft-3 --scene scene-7 image KF-8T --aspect 21:9 --resolution fhd --images cast/characters/F-2026.jpg cast/plates/P-SUNDECK.jpg`

```
Image 1 is Felix. Image 2 is the sun deck of a white motor yacht. A medium shot of Felix from image 1 on the white sofa of the sun deck in image 2, in his slim grey suit and white sneakers, half standing up, holding his phone up in landscape to film something off-frame to the left, with a huge delighted grin. Behind him the chrome rail and the grey river. Photorealistic, grey daylight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8T --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-7/keyframes/KF-8T.jpg`

```
Core summary: A delighted young executive films a pirate boarding on his phone and asks if it is the team-building.
Scene: The sun deck of a white motor yacht. One single unbroken shot: no cuts.
Subjects: {{FELIX_2026}}
Beat 1 [0.0s-2.0s]: Felix films with his phone held up, grinning, following something moving off-frame.
Beat 2 [2.0s-5.0s]: Still filming, he turns his head towards the camera and speaks, thrilled.
Audio:
Beat 2: Felix says, "Is this the team-building?"
Felix's voice: a bright, eager young tenor.
Ambience: wind, shouts and clattering off-frame.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} On a yacht deck in grey daylight.
{{NO_SUBS}}
```

### 8L · image-to-video · 21:9 · 5 s · keyframe KF-8L

**KF-8L · 21:9 · image 1 = K-02, image 2 = P-SUNDECK**

`Run: python3 flux.py --draft draft-3 --scene scene-7 image KF-8L --aspect 21:9 --resolution fhd --images cast/characters/K-02.jpg cast/plates/P-SUNDECK.jpg`

```
Image 1 is Klaus, a man who is a living Old Master oil painting. Image 2 is the sun deck of a white motor yacht. A medium shot on the sun deck of the yacht in image 2: Klaus from image 1 has one boot on the teak deck and one leg still over the chrome rail, stepping aboard, his long oxblood coat blowing, his eyes on someone off-frame to the right. Behind him, close alongside, the patched canvas sail and rigging of a medieval ship, an oil painting. Only Klaus and the ship behind him are painted, with thick brushstrokes and amber varnish; the yacht is a real photograph. Grey daylight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8L --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-7/keyframes/KF-8L.jpg`

```
Core summary: A painted pirate captain steps over the rail of a luxury yacht, straightens up and answers the man who called it piracy, with a smile.
Scene: The sun deck of a white motor yacht, a painted medieval ship alongside. One single unbroken shot: no cuts.
Subjects: {{KLAUS}}
Beat 1 [0.0s-2.0s]: Klaus swings his other leg over the rail and stands tall on the deck, coat blowing.
Beat 2 [2.0s-5.0s]: He looks at someone off-frame, smiles, and speaks calmly.
Audio:
Beat 2: Klaus says, "Finally. Something we agree on."
{{V_KLAUS}}
Ambience: wind, a sail cracking, water.
{{NO_MUSIC}}
Style: Klaus and the ship behind him are a living Old Master oil painting; the yacht is photorealistic, grey daylight.
{{NO_SUBS}}
```

### 8R · image-to-video · 21:9 · 6 s · keyframe KF-8R (take 2 is used: in take 1 the accountant talked and gestured through the silence)

**KF-8R · 21:9 · image 1 = P-SUNDECK, image 2 = E-2026** (take 1 hung a framed painting of a ship on the yacht; take 2 puts the cog in the water behind them)

`Run: python3 flux.py --draft draft-3 --scene scene-7 image KF-8R --aspect 21:9 --resolution fhd --images cast/plates/P-SUNDECK.jpg cast/characters/E-2026.jpg`

```
Image 1 is the sun deck of a white motor yacht. Image 2 is eleven office workers. A wide frontal shot on the sun deck of the yacht in image 1: the eleven office workers from image 2 stand in a loose row facing the camera in their office clothes and lanyards, a little out of breath, not sure what to do. One holds an office stapler up like a weapon; one holds a clipboard. The woman in the mustard cardigan stands at the front on the left. The older man with the grey moustache stands in the middle. They stand with their backs to the yacht's side rail: behind them, the chrome rail with iron grappling hooks and ropes hooked over it, and beyond the rail, floating on the water close alongside, a real full-size medieval wooden sailing ship with a patched canvas sail, rendered like an oil painting. There is no picture, screen or artwork anywhere on the yacht. The people and the yacht are a real photograph. Grey daylight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8R --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-7/keyframes/KF-8R.2.jpg`

```
Core summary: Eleven office workers who have just boarded a yacht like pirates stand in an awkward silent row; one older man hopefully tries "Arr?" and the woman in the mustard cardigan shuts him down.
Scene: The sun deck of a white motor yacht. One single unbroken frontal shot from a fixed camera: no cuts.
Subjects: {{ELEVEN_2026}} Anna, in a mustard cardigan, at the front. An older accountant with a grey moustache in the middle.
Beat 1 [0.0s-3.0s]: Complete stillness and silence. All eleven stand frozen with their mouths firmly closed, arms at their sides, looking straight ahead. Nobody speaks, nobody gestures; only their hair and lanyards move in the wind. One or two eyes flick sideways.
Beat 2 [3.0s-4.2s]: Only the older man with the grey moustache moves: he clears his throat and says one short word, quietly, hopefully. Everyone else stays still with mouths closed.
Beat 3 [4.2s-6.0s]: Only Anna moves her lips: without turning round, she says one flat word. The older man looks down at his shoes. Everyone else stays frozen.
Audio:
Beat 2: the older man says, "…Arr?"
Beat 3: Anna says, "Don't."
{{V_ANNA}} The older man's voice: a mild, dry bass.
Ambience: wind, two hulls creaking against each other.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} On a yacht deck in grey daylight; the sail behind them is an oil painting.
{{NO_SUBS}}
```

### 8C · image-to-video · 21:9 · 8 s · keyframe GRAB-8F-end (the chase, continued from draft 2's 8F take 4)

Added 10 Dec to make the chase longer (it carries a music track) and to show the two ships side by side once.

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8C --mode i2v --aspect 21:9 --duration 8 --keyframes draft-3/out/scene-7/keyframes/GRAB-8F-end.jpg`

```
Core summary: Seen from above, a medieval sailing ship chases a white motor yacht down a harbour channel, gains on it, and draws level alongside, hull to hull.
Scene: A harbour channel between red-brick warehouses, seen from a drone high above and ahead, flying backwards to keep both ships in frame. One single unbroken aerial shot: no cuts.
Subjects: A white modern motor yacht leaving a white wake. Behind it, a medieval single-mast wooden cog with a full patched square sail, painted like an Old Master oil painting; the water around the cog is oil paint, and the paint spreads in its wake.
Beat 1 [0.0s-3.0s]: The cog surges forward under full sail, faster than the yacht, closing the gap, spray flying from its bow.
Beat 2 [3.0s-6.0s]: The cog pulls out to the yacht's side and draws level with it, the two hulls side by side, a few metres apart.
Beat 3 [6.0s-8.0s]: The cog closes in until the two ships run hull to hull. Tiny figures crowd the cog's rail.
Audio:
Beat 1-3: no speech. A yacht engine, rushing water, a canvas sail cracking in the wind.
{{NO_MUSIC}}
Style: Photorealistic aerial footage of the yacht and the harbour in grey daylight; the cog and the water around it are a moving Old Master oil painting, thick brushstrokes and amber varnish.
{{NO_SUBS}}
```

### 8V · image-to-video · 21:9 · 10 s · keyframe draft 2's KF-8G (replaces 8G, "Wait. This is piracy.")

Voss's new line (10 Dec), answering Felix's "Is this the team-building?": he explains the boarding to his son as a personnel matter, and hears himself get to the word.

`Run: python3 flux.py --draft draft-3 --scene scene-7 video 8V --mode i2v --aspect 21:9 --duration 10 --keyframes draft-2/out/keyframes/KF-8G.jpg`

```
Core summary: On the deck of his yacht, a smooth CEO with a champagne glass patiently corrects his son, explaining that the people boarding are only aggrieved former employees, then watches them and realises they are pirates.
Scene: The stern of a white motor yacht on a grey river, its wake behind. One single unbroken medium shot, steady: no cuts, no zoom.
Subjects: {{VOSS_2026}} He wears a navy quarter-zip jumper over an open-necked shirt and holds a champagne flute.
Beat 1 [0.0s-1.5s]: Voss turns his head to someone off-frame on the left and speaks, patient and a little weary.
Beat 2 [1.5s-6.5s]: He goes on explaining, calm and reasonable, with a small gesture of his glass, as if settling a personnel matter.
Beat 3 [6.5s-8.0s]: He stops. His eyes follow something moving off-frame on the left. His smile fades. He slowly lowers his glass.
Beat 4 [8.0s-10.0s]: He says two words, quietly, astonished.
Audio:
Beat 1: Voss says, "No, Felix."
Beat 2: Voss says, "These are aggrieved former employees. We are paying them to go away."
Beat 4: Voss says, "They're pirates."
{{V_VOSS}}
Ambience: a yacht engine, wind, shouts and clattering off-frame.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} On a yacht deck in grey daylight.
{{NO_SUBS}}
```

## Scene 9 — The plank · 21:9 (`draft-3/scene-8.md`)

Renders are filed in `draft-3/out/scene-8/`. All new. Straight on from the boarding: the same grey daylight, the white yacht (photographic) and the cog (oil paint) side by side.

Continuity rules for this scene:
- The plank is a rough wooden boarding plank from the yacht's side deck across the gap to the cog's rail. Voss is on the middle of it, in his navy quarter-zip, a champagne flute in his hand.
- Klaus (painted, oxblood coat) stands on the yacht's deck at the plank's end; Anna (mustard cardigan) at his shoulder; the rest of the eleven behind, in office clothes and lanyards.
- Klaus's three lines are parts 1 to 3 of the read "raid" (`tools/voice.py`), the same read as "Finally. Something we agree on."

### 9P-1 · image-to-video · 21:9 · 5 s · keyframe KF-9P-1

**KF-9P-1 · 21:9 · image 1 = K-02, image 2 = V-QZIP, image 3 = E-2026**

`Run: python3 flux.py --draft draft-3 --scene scene-8 image KF-9P-1 --aspect 21:9 --resolution fhd --images cast/characters/K-02.jpg cast/characters/V-QZIP.jpg cast/characters/E-2026.jpg`

```
Image 1 is Klaus, a man who is a living Old Master oil painting. Image 2 is Voss. Image 3 is eleven office workers. A wide side-on shot across grey river water of two ships side by side a few metres apart. On the left, the white side deck and chrome rail of a modern motor yacht; on the right, the dark tarred wooden hull and patched sail of a medieval ship, rendered as an oil painting. A rough wooden boarding plank bridges the gap between them, over the water. Voss from image 2, in his navy quarter-zip jumper, stands alone in the middle of the plank, facing left towards the yacht, a champagne flute in one hand, arms slightly out for balance. On the yacht's deck at the plank's left end stands Klaus from image 1 in his long oxblood coat, facing Voss, and beside and behind him the office workers from image 3 in office clothes and lanyards, the woman in the mustard cardigan at his shoulder. Only Klaus and the wooden ship are painted, with thick brushstrokes and amber varnish; the yacht, the water, Voss and the office workers are a real photograph. Grey daylight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-8 video 9P-1 --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-8/keyframes/KF-9P-1.jpg`

```
Core summary: A CEO with a champagne glass stands stranded on a plank between a luxury yacht and a medieval ship, facing a painted pirate captain and a crowd of office workers on the yacht's deck.
Scene: Two ships side by side on a grey river, a wooden plank between them. One single unbroken wide shot from a fixed camera: no cuts.
Subjects: {{VOSS_2026}} in a navy quarter-zip, on the plank. On the yacht: {{KLAUS}} and {{ELEVEN_2026}}
Beat 1 [0.0s-5.0s]: Voss shuffles half a step backwards along the plank, glancing down at the water, the plank flexing under him. Klaus stands perfectly still, watching him. The office workers behind Klaus watch in silence. Wind moves their hair and Klaus's coat; the two hulls rise and fall gently.
Audio:
Beat 1: no speech. A plank creaking, water slapping between two hulls, wind.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} On a river in grey daylight; Klaus and the wooden ship are a moving Old Master oil painting.
{{NO_SUBS}}
```

### 9P-3 · image-to-video · 21:9 · 8 s · keyframe KF-9P-3

**KF-9P-3 · 21:9 · image 1 = K-02, image 2 = E-2026, image 3 = P-SUNDECK**

`Run: python3 flux.py --draft draft-3 --scene scene-8 image KF-9P-3 --aspect 21:9 --resolution fhd --images cast/characters/K-02.jpg cast/characters/E-2026.jpg cast/plates/P-SUNDECK.jpg`

```
Image 1 is Klaus, a man who is a living Old Master oil painting. Image 2 is eleven office workers. Image 3 is the deck of a white motor yacht. A medium close shot on the side deck of the yacht in image 3: Klaus from image 1 stands in the centre in his long oxblood coat, calm, looking at someone off-frame to the right, slightly below his eye line. At his left shoulder stands the woman in the mustard cardigan from image 2, arms folded, looking the same way. Behind them, out of focus, several of the other office workers from image 2 in office clothes and lanyards. Only Klaus is painted, with thick brushstrokes and amber varnish; the yacht and the office workers are a real photograph. Grey daylight, grey water behind. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-8 video 9P-3 --mode i2v --aspect 21:9 --duration 8 --keyframes draft-3/out/scene-8/keyframes/KF-9P-3.jpg`

```
Core summary: A painted pirate captain calmly gives a man off-frame the corporate brush-off, in two flat sentences.
Scene: The side deck of a white motor yacht. One single unbroken medium close shot, steady: no cuts.
Subjects: {{KLAUS}} At his shoulder: {{ANNA_2026}} Behind them, out of focus: {{ELEVEN_2026}}
Beat 1 [0.0s-2.5s]: Klaus looks steadily at the man off-frame and speaks, calm and flat.
Beat 2 [2.5s-4.0s]: A pause. Nobody moves.
Beat 3 [4.0s-8.0s]: He speaks again, slowly, with the hint of a smile. Anna does not react.
Audio:
Beat 1: Klaus says, "Nobody is being cut."
Beat 3: Klaus says, "You're being invited to explore other opportunities."
{{V_KLAUS}}
Ambience: wind, water between two hulls.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 9P-3B · image-to-video · 21:9 · 6 s · keyframe KF-9P-3

`Run: python3 flux.py --draft draft-3 --scene scene-8 video 9P-3B --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-8/keyframes/KF-9P-3.jpg`

```
Core summary: A painted pirate captain thanks a man off-frame, almost kindly, then gives the woman beside him a small nod.
Scene: The side deck of a white motor yacht. One single unbroken medium close shot, steady: no cuts.
Subjects: {{KLAUS}} At his shoulder: {{ANNA_2026}}
Beat 1 [0.0s-3.5s]: Klaus speaks to the man off-frame, calm, almost kind.
Beat 2 [3.5s-5.0s]: He turns his head slightly to Anna and gives her one small nod.
Beat 3 [5.0s-6.0s]: Anna unfolds her arms and steps forward, out of frame to the right.
Audio:
Beat 1: Klaus says, "Thank you, Voss. I love your passion."
{{V_KLAUS}}
Ambience: wind, water between two hulls.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} {{PAINT_IN_OFFICE}}
{{NO_SUBS}}
```

### 9P-2 · image-to-video · 21:9 · 6 s · keyframe KF-9P-2

**KF-9P-2 · 21:9 · image 1 = V-QZIP, image 2 = KF-9P-1** (take 1, from V-QZIP alone, put him on a jetty with the ship far off; take 2 uses the wide as a reference)

`Run: python3 flux.py --draft draft-3 --scene scene-8 image KF-9P-2 --aspect 21:9 --resolution fhd --images cast/characters/V-QZIP.jpg draft-3/out/scene-8/keyframes/KF-9P-1.jpg`

```
Image 1 is Voss. Image 2 is a wide shot of a man standing on a plank between a white yacht and a wooden ship. The same moment as image 2, from a closer camera on the yacht's side: a medium shot of Voss from image 1, the man on the plank, seen from the waist up, in his navy quarter-zip jumper, a champagne flute in one hand, his other arm slightly out for balance, looking at someone off-frame to the left with a thin, desperate smile. He stands on the same narrow wooden plank as in image 2, with grey water below it on both sides. Directly behind him, close, where the plank ends, the same dark wooden medieval ship with its patched sail as in image 2, rendered as an oil painting with thick brushstrokes. Voss, the plank and the water are a real photograph. Grey daylight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-8 video 9P-2 --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-8/keyframes/KF-9P-2.2.jpg`

```
Core summary: A CEO balancing on a plank over the water looks down, looks back up with a desperate smile, and asks to take this offline.
Scene: A wooden plank over a grey river, a painted medieval hull behind. One single unbroken medium shot, steady: no cuts.
Subjects: {{VOSS_2026}} in a navy quarter-zip, holding a champagne flute.
Beat 1 [0.0s-2.0s]: Voss looks down at the water below him, swaying slightly.
Beat 2 [2.0s-3.0s]: He looks back up at the man off-frame and puts on a thin, desperate smile.
Beat 3 [3.0s-6.0s]: He speaks, smooth and pleading.
Audio:
Beat 3: Voss says, "Klaus. Can we take this offline?"
{{V_VOSS}}
Ambience: a plank creaking, water, wind.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} The ship behind him is a moving Old Master oil painting.
{{NO_SUBS}}
```

### 9P-4 · image-to-video · 21:9 · 6 s · keyframe KF-9P-4 (take 2 is used)

Take 1 was filmed from 9P-1's last frame, where Klaus stands on the plank's end: when Anna kicked the plank away, he fell in with Voss. KF-9P-4 moves him back onto the deck and puts Anna at the plank.

**KF-9P-4 · edit of GRAB-9P-1-end** (take 1 put Anna on the far end of the plank, by the cog; take 2 spells out left and right)

`Run: python3 flux.py --draft draft-3 --scene scene-8 image KF-9P-4 --images draft-3/out/scene-8/keyframes/GRAB-9P-1-end.jpg`

```
Image 1 is a wide shot: on the left a white yacht with a crowd on its deck, on the right a wooden sailing ship, and a plank between them with a man in a navy jumper standing on it. Make exactly two changes, both on the LEFT side, on the white yacht. First: the painted man in the long red coat, who stands at the left end of the plank, steps back so that he stands fully on the white yacht's deck, two steps in from its edge, among the office workers, arms at his sides. Second: the woman in the mustard cardigan comes forward out of the crowd and stands on the white yacht's deck at its very edge, exactly where the plank's left end rests on the yacht, with one foot placed on that end of the plank; she looks to the right at the man in the navy jumper. Both of them are on the white yacht. Nobody stands near the wooden ship on the right. The man in the navy jumper is the only person on the plank, in the middle of it, unchanged. Keep the plank, both ships, the water, the framing and the light exactly as in image 1. The painted man stays an oil painting; everything else stays photographic.
```

`Run: python3 flux.py --draft draft-3 --scene scene-8 video 9P-4 --mode i2v --aspect 21:9 --duration 6 --keyframes draft-3/out/scene-8/keyframes/KF-9P-4.2.jpg`

```
Core summary: A woman in a mustard cardigan, standing on the deck of a yacht, kicks the end of a plank off the deck; the CEO standing alone on the plank drops into the river with a great splash.
Scene: Two ships side by side on a grey river, a wooden plank between them. One single unbroken wide shot from a fixed camera: no cuts.
Subjects: {{VOSS_2026}} alone on the plank. {{ANNA_2026}} at the plank's end, on the yacht's deck. Behind her on the deck, well back from the edge: {{KLAUS}}
Beat 1 [0.0s-1.5s]: The woman in the mustard cardigan looks straight at Voss, then takes one step backwards so that both her feet are on the white deck of the yacht. Nobody else moves.
Beat 2 [1.5s-3.0s]: She shoves the end of the plank off the deck with her foot and steps back. The plank drops away. She stays on the deck. Klaus stays on the deck, perfectly still.
Beat 3 [3.0s-6.0s]: Voss alone falls straight down, champagne glass and all, and hits the water between the ships with a huge splash. Everybody on the yacht stays on the yacht; the office workers lean over the rail to look.
Audio:
Beat 2: wood scraping, a plank falling.
Beat 3: a short yelp and a huge splash.
Ambience: wind, water.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} On a river in grey daylight; Klaus and the wooden ship are a moving Old Master oil painting.
{{NO_SUBS}}
```

### 9P-5 · image-to-video · 21:9 · 5 s · keyframe KF-9P-5

**KF-9P-5 · 21:9 · image 1 = E-2026, image 2 = P-SUNDECK**

`Run: python3 flux.py --draft draft-3 --scene scene-8 image KF-9P-5 --aspect 21:9 --resolution fhd --images cast/characters/E-2026.jpg cast/plates/P-SUNDECK.jpg`

```
Image 1 is eleven office workers. Image 2 is the deck of a white motor yacht. On the side deck of the yacht in image 2: in the foreground on the left, the woman in the mustard cardigan from image 1 stands facing the camera, deadpan, holding a full champagne flute at chest height. Behind her, the other office workers from image 1, in office clothes and lanyards, lean over the chrome rail with their backs to the camera, looking down at the water. Photorealistic, grey daylight. No text.
```

`Run: python3 flux.py --draft draft-3 --scene scene-8 video 9P-5 --mode i2v --aspect 21:9 --duration 5 --keyframes draft-3/out/scene-8/keyframes/KF-9P-5.jpg`

```
Core summary: While her colleagues lean over the rail to look at the water, a deadpan accountant takes a calm sip of champagne.
Scene: The side deck of a white motor yacht. One single unbroken shot, steady: no cuts.
Subjects: {{ANNA_2026}} Behind her: {{ELEVEN_2026}} leaning over the rail.
Beat 1 [0.0s-2.0s]: Anna stands still, expressionless, the champagne flute in her hand. Behind her the others lean over the rail, looking down.
Beat 2 [2.0s-5.0s]: She raises the flute and takes one slow, unhurried sip, eyes straight ahead.
Audio:
Beat 1-2: no speech. Water settling, a gull, wind.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} On a yacht deck in grey daylight.
{{NO_SUBS}}
```

## Scene 10 — The founders · 21:9 on the quay, 16:9 on the call (`draft-3/scene-9.md`)

Renders are filed in `draft-3/out/scene-9/`. All new. The nine founders are FLUX stills, one Old Master portrait in a gilded frame each (KF-10-HINRICH, -GERHARD, -BERTRAM, -JOHANN, -WULF, -DIETRICH, -ALBRECHT, -KATHARINA, -KONRAD; their prompts are in the log, one sentence of description each). Only Hinrich and Gerhard are filmed moving; the other seven are stills with a candle flicker added in the edit. The call grid, name labels, speaker outline and mute icon are drawn in the edit (`tools/cut_scene9.py`) with the opening's call UI. KF-10L is the candlelit room with the laptop, its screen blank for the grid to be set into.

### 10Q · image-to-video · 21:9 · 8 s · keyframe KF-10Q

`Run: python3 flux.py --draft draft-3 --scene scene-9 video 10Q --mode i2v --aspect 21:9 --duration 8 --keyframes draft-3/out/scene-9/keyframes/KF-10Q.jpg`

```
Core summary: A soaked, humiliated CEO sits on a harbour quay with a wet phone to his ear and makes a grim call in three short sentences.
Scene: The stone edge of a harbour quay on a grey, windy day. One single unbroken medium shot, handheld but steady: no cuts.
Subjects: {{VOSS_2026}} He is soaked to the skin, hair plastered flat, his navy quarter-zip dripping.
Beat 1 [0.0s-1.5s]: Voss, phone to his ear, stares ahead. Water drips from his hair. He speaks two flat words.
Beat 2 [1.5s-4.0s]: A pause. He wipes water from his face with his free hand, then speaks again, low.
Beat 3 [4.0s-8.0s]: Another pause. His jaw sets. He speaks a third time, slowly, and lowers the phone.
Audio:
Beat 1: Voss says, "It's me."
Beat 2: Voss says, "He's back."
Beat 3: Voss says, "Get me the founders."
{{V_VOSS}} Here he is quiet and grim, with no smile in his voice.
Ambience: wind, water slapping stone, dripping.
{{NO_MUSIC}}
Style: {{LOOK_OFFICE}} Outdoors on a quay in grey daylight.
{{NO_SUBS}}
```

### 10H-1 · image-to-video · 16:9 · 10 s · keyframe KF-10-HINRICH

`Run: python3 flux.py --draft draft-3 --scene scene-9 video 10H-1 --mode i2v --aspect 16:9 --duration 10 --keyframes draft-3/out/scene-9/keyframes/KF-10-HINRICH.jpg`

```
Core summary: An Old Master portrait of a heavy medieval merchant in a fur hat comes alive inside its gilded frame and speaks three slow, dry sentences straight at the viewer.
Scene: A painted portrait in a gilded frame. One single unbroken shot from a fixed camera: the frame never moves, and the framing never changes.
Subjects: A heavy old Hanseatic merchant with a grey beard, small hard eyes, a tall fur hat, a fur collar and a gold chain, an oil painting with thick brushstrokes and craquelure. Only he moves; he stays a painting.
Beat 1 [0.0s-2.0s]: He looks straight out, unblinking, and says one word, slowly.
Beat 2 [2.0s-6.0s]: A pause. The candle beside him flickers. He speaks again, dry and unhurried.
Beat 3 [6.0s-10.0s]: Another pause. He leans forward very slightly and speaks a third time, quieter.
Audio:
Beat 1: he says, "Störtebeker."
Beat 2: he says, "We took care of him in 1401."
Beat 3: he says, "We'll take care of him again."
His voice: a deep, dry, very old bass, unhurried.
Ambience: a candle guttering, silence.
{{NO_MUSIC}}
Style: A living Old Master oil painting inside a gilded frame: thick brushstrokes, amber varnish, craquelure, candlelight.
{{NO_SUBS}}
```

### 10H-2 · image-to-video · 16:9 · 5 s · keyframe KF-10-HINRICH

`Run: python3 flux.py --draft draft-3 --scene scene-9 video 10H-2 --mode i2v --aspect 16:9 --duration 5 --keyframes draft-3/out/scene-9/keyframes/KF-10-HINRICH.jpg`

```
Core summary: A painted medieval merchant in a gilded frame waits in weary silence, glances sideways, and tells a colleague flatly that he is on mute.
Scene: A painted portrait in a gilded frame. One single unbroken shot from a fixed camera: the frame never moves, and the framing never changes.
Subjects: A heavy old Hanseatic merchant with a grey beard, a tall fur hat, a fur collar and a gold chain, an oil painting. Only he moves; he stays a painting.
Beat 1 [0.0s-2.0s]: He stares straight out in silence, then his eyes slide down and to one side, weary. He sighs through his nose.
Beat 2 [2.0s-5.0s]: Still looking to the side, he speaks, flat and tired.
Audio:
Beat 2: he says, "Gerhard, you're on mute."
His voice: a deep, dry, very old bass, unhurried.
Ambience: a candle guttering, silence.
{{NO_MUSIC}}
Style: A living Old Master oil painting inside a gilded frame: thick brushstrokes, amber varnish, craquelure, candlelight.
{{NO_SUBS}}
```

### 10G · image-to-video · 16:9 · 8 s · keyframe KF-10-GERHARD

`Run: python3 flux.py --draft draft-3 --scene scene-9 video 10G --mode i2v --aspect 16:9 --duration 8 --keyframes draft-3/out/scene-9/keyframes/KF-10-GERHARD.jpg`

```
Core summary: An Old Master portrait of a gaunt, agitated medieval merchant comes alive inside its gilded frame and talks furiously and without stopping, gesturing, like a man who does not know nobody can hear him.
Scene: A painted portrait in a gilded frame. One single unbroken shot from a fixed camera: the frame never moves, and the framing never changes.
Subjects: A gaunt, hollow-cheeked Hanseatic merchant with a pointed grey beard, a black cap and a black gown, an oil painting. Only he moves; he stays a painting.
Beat 1 [0.0s-8.0s]: He talks rapidly and continuously the whole time, indignant, his mouth moving fast, eyebrows working, shaking a bony finger, leaning towards the viewer and back, never pausing for breath.
Audio:
Beat 1: he rants quickly and continuously in an angry mutter.
Ambience: a candle guttering.
{{NO_MUSIC}}
Style: A living Old Master oil painting inside a gilded frame: thick brushstrokes, amber varnish, craquelure, candlelight.
{{NO_SUBS}}
```

### 10P-1 · image-to-video · 21:9 · 10 s · keyframe KF-10P (the new ending, 10 Dec, late: Hinrich on the phone)

The laptop, the nine-tile call and "Gerhard, you're on mute" are cut: the hand-over from the quay fell flat. Instead a match cut, phone to phone: KF-10P is Hinrich painted in Voss's pose from 10Q's last frame (`GRAB-10Q-end.jpg`), at the same size and place in the frame, with one candle on the table. He says his three lines, then "Last time, we let him walk.", and blows the candle out.

**KF-10P · 21:9 · image 1 = KF-10-HINRICH, image 2 = GRAB-10Q-end** (prompt in the log)

`Run: python3 flux.py --draft draft-3 --scene scene-9 video 10P-1 --mode i2v --aspect 21:9 --duration 10 --keyframes draft-3/out/scene-9/keyframes/KF-10P.jpg`

```
Core summary: A heavy medieval merchant in a fur hat, an oil painting come alive, sits by one candle with a smartphone to his ear and makes a slow, dry threat in three sentences.
Scene: A dark wood-panelled medieval council chamber at night, lit by one candle on the table. One single unbroken shot from a fixed camera: no cuts, no zoom, the framing never changes.
Subjects: A heavy old Hanseatic merchant with a grey beard, small hard eyes, a tall fur hat, a fur collar and a gold chain, holding a modern black smartphone to his ear. He and the whole room are an Old Master oil painting.
Beat 1 [0.0s-2.0s]: He listens, unblinking. Then he says one word, slowly.
Beat 2 [2.0s-6.0s]: A pause. The candle flickers. He speaks again, dry and unhurried.
Beat 3 [6.0s-10.0s]: Another pause. He speaks a third time, quieter. The phone stays at his ear.
Audio:
Beat 1: he says, "Störtebeker."
Beat 2: he says, "We took care of him in 1401."
Beat 3: he says, "We'll take care of him again."
His voice: a deep, dry, very old bass, unhurried.
Ambience: a candle guttering, silence.
{{NO_MUSIC}}
Style: {{LOOK_1400}} Candlelight only.
{{NO_SUBS}}
```

### 10P-2 · image-to-video · 21:9 · 8 s · keyframe GRAB-10P-1-end (10P-1's last frame)

`Run: python3 flux.py --draft draft-3 --scene scene-9 video 10P-2 --mode i2v --aspect 21:9 --duration 8 --keyframes draft-3/out/scene-9/keyframes/GRAB-10P-1-end.jpg`

```
Core summary: A painted medieval merchant says one last cold sentence into a smartphone, lowers it, leans to the candle on the table and blows it out, and the room goes black.
Scene: A dark wood-panelled medieval council chamber at night, lit by one candle on the table. One single unbroken shot from a fixed camera: no cuts, no zoom, the framing never changes.
Subjects: A heavy old Hanseatic merchant with a grey beard, a tall fur hat, a fur collar and a gold chain, holding a modern black smartphone to his ear. He and the whole room are an Old Master oil painting.
Beat 1 [0.0s-3.5s]: After a silence he speaks once more, very quietly, with cold regret, his eyes fixed ahead.
Beat 2 [3.5s-5.5s]: He slowly lowers the phone from his ear and lays it on the table.
Beat 3 [5.5s-7.0s]: He leans towards the candle at the lower left and blows it out with one short breath.
Beat 4 [7.0s-8.0s]: The flame dies and the whole frame goes completely black, with only a thin thread of smoke.
Audio:
Beat 1: he says, "Last time, we let him walk."
Beat 3: one short breath.
His voice: a deep, dry, very old bass, unhurried.
Ambience: a candle guttering, then silence.
{{NO_MUSIC}}
Style: {{LOOK_1400}} Candlelight only, then darkness.
{{NO_SUBS}}
```
