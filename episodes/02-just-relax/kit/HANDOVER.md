# "Just relax" skit: handover for a new character

This is the full recipe for the "Just relax" skit as it was made with Unc (Unc Trader ep7, final v12). Use it to build the same storyline with a different character. Everything needed is in this folder: sounds, music, fonts, the edit tool, the chart generator, the finished Unc version as a reference and the config that built it.

## The story in one line

A young trader has gone all in on a trade. His calm mentor tells him "All right, just relax." The trader says "Okay." They watch the chart in silence, one giant red candle wipes him out, the room floods red and the mentor says "Ooh."

Based on a forex.funny reel. The original ends with a silent stare. Ours ends with a red flood of light.

## Roles

| Role | In the Unc version | What to swap |
|---|---|---|
| MENTOR | Unc: silver slicked-back hair, grey curled handlebar mustache, charcoal three-piece suit, black bow tie, white pocket square | Replace with the new character. Every `[MENTOR]` below |
| TRADER | Young blond man, about 20, white t-shirt, black gaming chair, drenched in sweat | Can stay as he is, or change |
| ROOM | Messy beginner trader's bedroom at night: purple LED strip, warm lamp, unmade bed, red supercar poster (no badges), faceless basketball player poster (no name or number), rising chart poster, "RICH BY 25" poster, cork board with blank sticky notes, old beige CRT monitor | Keep, or restyle to suit the new character |

Visual style for the Unc series: retro PS2-era 3D game cutscene (soft low-poly, slightly pixelated textures, soft shadows, not flat, not cel-shaded, no outlines). No teal or cyan anywhere. Use the new character's own style if it has one.

## Final timeline (as posted, 17.0s)

The cut is built at normal speed (18.7s), then sped up 1.1x. The music is added after the speed-up so it stays at normal speed. Times below are in the final video.

| # | Final time | Shot | Source | Dialogue / text |
|---|---|---|---|---|
| 1 | 0.00 to 1.45 | Trader sweating, slow push in | Clip 1 (from Still 2), 0.3 to 1.9s | Hook on screen |
| 2 | 1.45 to 3.91 | Monitor straight on, trade hovering just above the BUY line, slow push in | Chart A (code, on Still 4) | Hook stays until 3.86 |
| 3 | 3.91 to 5.82 | MENTOR, hands raised, calm | Clip 2 (from Still 3), 1.25 to 3.35s | "All right, just relax." |
| 4 | 5.82 to 6.82 | Both at the desk | Clip 3 (from Still 1), 0.4 to 1.5s | Trader: "Okay." |
| 5 | 6.82 to 8.55 | Monitor, red candles press down onto the BUY line | Chart B (code) | Heartbeat starts |
| 6 | 8.55 to 10.45 | Both staring in silence, slow push in | Clip 3, 2.4 to 4.5s | |
| 7 | 10.45 to 11.55 | Monitor, one giant red candle falls off the screen, screen floods red, hard shake | Chart C (code) | Vine boom on the impact |
| 8 | 11.55 to 15.18 | Both at the desk, light snaps from cool to deep red, then a quick dip to black | Clip 4 (Still 1 to Still 5), 0 to 4.0s | MENTOR: "Ooh." Fah sfx |
| 9 | 15.18 to 17.00 | End card fades in from black | End card still | Title baked into the still |

Hook (Nunito Black, 52 px on a 720x1280 frame, yellow 255,221,51, black stroke 5, top 170 px, two lines 64 px apart):

```
pov: you went all in
on a trade
```

Captions: Press Start 2P, 34 px, white with black stroke 4, centred, bottom edge at 930 px, shown one word at a time, timed to the measured speech, never guessed.

End card: a still of the scene with a short line baked in. For Unc it read "trader unc tried to help...". The new version could read "[mentor name] tried to help...".

Cover: the end-card still with the yellow hook on it.

## Sound (files in `sfx/` and `music/`)

Times are in the normal-speed (pre-1.1x) cut, as written in the config. The final times are in brackets.

| File | Starts | Gain | What it does |
|---|---|---|---|
| `sfx/01_drone.wav` | 0.0s (0.0) | -13 dB | Low beating drone under the opening, swells slightly, ends around 7.5s (6.8) |
| `sfx/02_heartbeat.wav` | 7.5s (6.8) | +4 dB | Heartbeat through the second chart and the silent stare. It's pre-boosted so it reads on phone speakers |
| `sfx/03_vine_boom.wav` | 11.86s (10.78) | -7 dB | The giant red candle hitting |
| `sfx/04_fah.wav` | 12.85s (11.68) | -3 dB | Right as the room turns red |
| `music/bgm_track.mp4` | from 7.0s into the track | -7 dB | Under the whole video, ducked under dialogue and sfx, 1.5s fade out. Added after the speed-up so it plays at normal speed |

Dialogue clip gains: trader shot +6 dB, mentor line +9 dB, "Okay." +9 dB, stare +6 dB, red clip -2 dB. Peak limit 0.7 (stays under -1 dB true peak after AAC). No loudness normalisation, which pumped the room noise up in an earlier episode.

There's no riser and no extra sfx on the chart shots. Those were cut on purpose.

## Stills to make (Gemini, by hand)

Make Still 1 first and attach it to every other still, so the room and look stay locked. If the character has a reference sheet, attach that too, as the first image. Expect a few edit passes. The notes under each prompt are the fixes that were needed last time.

**Still 1: both at the desk** (attach the character sheet and a style reference)

```
Vertical 9:16 image. Retro PS2-era 3D video game cutscene render: soft shaded low-poly character models, slightly pixelated textures, soft shadows. Match the render style and level of detail of the attached reference exactly. Not flat, not cel-shaded, no outlines.

Scene: the messy bedroom of a young man who is just learning to trade, in the evening. Warm desk lamp light plus a soft purple LED strip glowing along the top of the wall. On the walls, four posters: a low, sleek, bright red supercar seen from the front three quarters with no badges or logos; a basketball player seen from behind mid slam dunk in a plain purple and gold jersey with no name and no number, face not visible; a candlestick chart rising steeply with green bars and a green arrow; a black poster with bold white capital letters that read exactly: RICH BY 25. A cork board with blank coloured sticky notes. An unmade bed with a rumpled duvet in the background on the left, a pile of clothes on the floor, a stack of books and a few soda cans with plain labels on the desk.

A wooden desk stands on the right. On its right end, an old beige CRT computer monitor seen in clean side profile with its screen facing left toward the two men. The screen surface is not visible from the camera. A cool bluish-white glow from the screen lights their faces and chests.

On the left, a young man around twenty with short blond hair and a white t-shirt sits in a black gaming chair facing the monitor, hunched forward, eyes wide, mouth slightly open, his face, neck and shirt drenched in sweat.

Standing right beside him, [MENTOR: full description, same face and outfit as the attached character sheet]. He leans slightly toward the monitor, calm, looking at the screen.

Both seen full body, with the wooden floor visible beneath the desk and chair. They fill the lower two thirds of the frame, faces about 40 percent down. The top fifth is wall. No other text anywhere. No teal or cyan. No logos, no watermark.
```

Checks: "RICH BY 25" spelled exactly. The monitor in side view with no chart floating in the air. No real people or brand logos on the walls.

**Still 2: the sweating trader** (attach Still 1)

```
Vertical 9:16 image. Same bedroom, same lighting and the same render style as the attached image. Not flat, not cel-shaded, no outlines.

Medium shot from the waist up, frontal, eye level, of the same young blond man from the attached image: same face, short blond hair, white t-shirt, same black gaming chair. The camera is where the monitor would be, looking straight at him.

He stares just below the camera with huge, terrified eyes and a slightly open mouth, gripping the armrests. He is completely drenched in sweat: big drops running down his forehead, cheeks and neck, dark wet patches on his shirt. A cool bluish-white monitor glow lights his face and chest from the front.

Behind him, slightly out of focus: the red supercar poster, the basketball player poster, the purple LED strip and the unmade bed on the left. No monitor or desk behind him. His face sits about 30 percent down the frame. No other people. No readable text. No teal or cyan. No logos, no watermark.
```

Last time this needed an edit pass to remove a blank rectangle floating on the wall, a garbled poster behind his head, a monitor behind him and a brown bar along the bottom.

**Still 3: [MENTOR], calm** (attach Still 1 and the character sheet)

```
Vertical 9:16 image. Same bedroom, same lighting and the same render style as the first attached image. Not flat, not cel-shaded, no outlines.

Medium shot from the waist up, frontal, eye level, of [MENTOR: full description] from the attached images. He stands with both hands raised in front of his chest, palms forward, in a calm, soothing "relax" gesture. He looks slightly down and to the left of camera, toward someone sitting off screen, with a gentle, reassuring expression, mouth closed.

Behind him, slightly out of focus: the cork board with blank coloured sticky notes, the lit lamp and the purple LED strip. No posters with words. No empty chair. His face sits about 30 percent down the frame, with clear space above his head. No other people. No monitor or desk in the shot. No readable text. No teal or cyan. No logos, no watermark.
```

Checks: five fingers on each hand. No empty gaming chair behind him (the trader is sitting in it in every other shot).

**Still 4: the blank monitor** (attach Still 1). This can be reused from the Unc version (`reference/still4_blank_monitor_example.jpg`) if the room stays the same.

```
Vertical 9:16 image. Same bedroom, same lighting and the same render style as the attached image. Not flat, not cel-shaded, no outlines.

Close-up, perfectly straight on, of the same old beige CRT computer monitor from the attached image, sitting on its beige computer case on the same wooden desk, with the beige keyboard in front of it and two soda cans with plain labels beside it. The camera is where the seated man's eyes would be. The monitor is not tilted or angled.

The screen is completely blank: one flat, solid, very dark grey rectangle with no reflections, no glow, no icons and no text. The monitor fills about 65 percent of the frame width and sits in the middle, with the screen in the upper middle of the image.

Behind it, out of focus: plain wall with the purple LED glow along the top. No posters and no people. No readable text. No teal or cyan. No logos, no watermark.
```

The screen must be flat, dark and straight, because the chart is drawn onto it in code.

**Still 5: red glow** (attach Still 1, written as an edit)

```
Edit the attached image. Keep the same bedroom, camera angle and framing, the same furniture, posters, desk, books, cans and monitor, and the same render style. Keep both men in the same places with the same faces and clothes. Not flat, not cel-shaded, no outlines. Nothing is broken or damaged. Change only the lighting and the two men's reactions:

1. Lighting: the monitor screen is now blasting an intense, saturated, deep red light. The cool bluish glow is completely gone. Strong red light floods the two men's faces, chests and hands, the desk and everything on it, and spills across the wall, the posters and the ceiling. The red is clearly the brightest light in the room. The purple LED strip and the warm lamp are still on but look weak next to it. Long dark shadows fall away from the monitor.

2. The young blond man: frozen in his gaming chair, leaning back slightly, eyes huge, mouth hanging open, still drenched in sweat, his face lit bright red.

3. [MENTOR]: standing where he was, eyebrows raised high, mouth open in a small "o", staring at the screen, his face lit bright red.

The monitor stays in side view. No fire, no smoke, no sparks, no blood. No readable text added. No teal or cyan. No logos, no watermark.
```

Don't try to make a red candle physically burst out of the monitor. It failed twice because the screen faces away from the camera in this angle. The red flood of light works first time.

**Still 6: end card.** The final frame of the scene (or Still 5 calmed down) with the line "[mentor name] tried to help..." baked in. Gabriel made this one by hand last time.

## Video clips (Higgsfield, Gemini Omni Flash 1.2, 360p, image-to-video)

Four clips, 18s in total, 0.75 credits/s, 13.5 credits (about 20 with a 50% buffer). All four worked on the first take. One camera angle per clip, never several cuts in one prompt. Every prompt ends with the no music / no text line.

Clip 1, trader, 4s, start = Still 2:

```
Retro PS2-era video game cutscene, low-poly 3D, slightly pixelated textures, exactly the look, lighting and colours of the first frame for the whole clip. One continuous medium shot, camera completely static, background stays the same. The young blond man sits frozen in his gaming chair staring just below the camera in terror, breathing fast and shallow, trembling slightly, eyes darting left and right as if following a price chart, sweat dripping down his face. He gulps once. He does not speak. Only quiet, shaky breathing and a faint computer hum. No music. No on-screen text, no subtitles, no captions, no watermark.
```

Clip 2, mentor line, 4s, start = Still 3:

```
Retro PS2-era video game cutscene, low-poly 3D, slightly pixelated textures, exactly the look, lighting and colours of the first frame for the whole clip. One continuous medium shot of [MENTOR short description], camera completely static, background stays the same. Only he is visible and only he speaks. Voice: [MENTOR VOICE]. 0-0.5s he looks down toward someone sitting off camera to the left, hands raised. 0.5-2.5s he gently pats the air with both palms and says soothingly: "All right, just relax." 2.5-4s he holds the calm gesture with a reassuring little nod. Natural lip sync. Quiet room, faint computer hum. No music. No on-screen text, no subtitles, no captions, no watermark.
```

Unc's voice line, for comparison: "a charming, warm American man in his sixties with dry wit and a hint of a smile in his voice, like a movie leading man. Expressive, playful intonation with real rhythm, not monotone." Write a fixed voice line for the new character and reuse it word for word in every clip.

Clip 3, "Okay." then silence, 5s, start = Still 1:

```
Retro PS2-era video game cutscene, low-poly 3D, slightly pixelated textures, exactly the look, lighting and colours of the first frame for the whole clip. One continuous shot of two men at a desk in a bedroom, camera completely static, the room never changes. Both men keep staring at the computer monitor on the right the whole time. [MENTOR short description] stays completely silent with his mouth closed. Only the young blond man in the white t-shirt speaks, once. Voice: a nervous young man in his early twenties, weak and shaky. 0-1.5s without looking away from the screen, the young man swallows and says in a small, strained voice: "Okay." 1.5-5s nobody speaks. The young man trembles, sweat dripping, leaning closer to the screen. [MENTOR] watches the screen calmly, slowly leaning in. Natural lip sync. Quiet room, faint computer hum, nervous breathing. No music. No on-screen text, no subtitles, no captions, no watermark.
```

Clip 4, red snap and "Ooh.", 5s, start = Still 1, end = Still 5:

```
Retro PS2-era video game cutscene, low-poly 3D, slightly pixelated textures, exactly the look of the first frame. One continuous shot of two men at a desk in a bedroom, camera completely static, the room never changes. 0-1s both men stare at the monitor on the right, lit by its cool bluish glow. At 1s the monitor light suddenly snaps to an intense deep red, instantly, like a flash, flooding their faces and the room with red light. Both men jolt: the young blond man jerks back in his chair with his mouth hanging open, frozen. 2-3s [MENTOR] raises his eyebrows and says a short, startled: "Ooh." Voice: [MENTOR VOICE]. 3-5s both stay frozen, staring at the screen, bathed in red light. The young man never speaks. Natural lip sync. A deep bass thud when the light turns red, then silence. No music. No on-screen text, no subtitles, no captions, no watermark.
```

After generating, transcribe every clip and check the mouths. In a two-shot the model can give a line to the wrong person. Clip 1 had an unwanted voice sound at about 2.6s that was cut around.

## The chart (code, free)

`tools/make_chart.py` draws the three monitor shots onto Still 4's blank screen (720x1280, 24 fps):

- **Chart A (2.8s):** green history, last candle wobbling just above a dashed yellow "BUY 0.56" entry line, P&L green around +$40.
- **Chart B (2.0s):** three red candles press down onto the entry line, P&L turns yellow, then negative.
- **Chart C (1.3s):** at 0.2s one giant red candle falls off the bottom of the screen in 0.22s, the screen floods red, the frame shakes hard and the P&L drops to about -$4,770.

The screen rectangle coordinates at the top of the script (`CX0..CY1`, the 268/806/1169/1490 numbers) are for Unc's Still 4. A new Still 4 needs them re-measured: find the dark screen's bounds in pixels.

## How it was built

1. `tools/build_episode.py config.json` cuts the segments with eased zoom, builds one continuous audio track, burns in the hook and captions with Pillow, and mixes the sfx. `reference/episode_config_unc_version.json` is the exact config used (paths are relative to the episode folder, fonts relative to the repo root, so adjust paths).
2. Build the cut **without** the `music` key.
3. `SPD=1.1 sh tools/speed_then_music.sh nomusic.mp4 music/bgm_track.mp4 out.mp4` speeds picture, dialogue and sfx 1.1x with pitch kept, then adds the bgm from 7s at normal speed, -7 dB, ducked, with a 1.5s fade out and a limiter.

Never feed a cut that already has bgm into the speed script. The track then plays twice at two speeds and sounds warbly. This happened once and had to be rebuilt.

The end-card transition is a fast dip to black at the end of the red clip, then the end card fades in.

## Lessons from the Unc version

- Open on the sweating trader, not the chart. Gabriel preferred the tension of a face first.
- The reference's long silent stare before the drop is the joke. Keep it.
- Measure word times from the audio (word-level transcription) before placing captions. Last time "relax" was cut off and the captions were early until they were measured.
- Check each new still against Still 1 side by side before generating video, so the look stays consistent.
- No real people or branded cars on the walls. Use stand-ins, as above.
- Caption used on Instagram: "Unc said just relax 😭 Send this to the friend who trades without a stop loss". Rewrite it for the new character.

## Files in this folder

| Path | What |
|---|---|
| `sfx/01_drone.wav` to `04_fah.wav` | The four sound effects, already shaped and in order |
| `music/bgm_track.mp4` | Background music (start 7s in) |
| `tools/build_episode.py` | Config-driven editor (ffmpeg + Pillow) |
| `tools/make_chart.py` | Chart A/B/C generator |
| `tools/speed_then_music.sh` | 1.1x speed-up with the music added at normal speed |
| `tools/fonts/` | Nunito Black (hook), Press Start 2P (captions) |
| `reference/unc_version_final.mp4` | The posted Unc version, to match pacing and sound |
| `reference/episode_config_unc_version.json` | The exact edit config |
| `reference/still4_blank_monitor_example.jpg` | Unc's blank monitor still |
