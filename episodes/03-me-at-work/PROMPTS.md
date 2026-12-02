# Ep 3 "Me at work" (Genjutsu Lite recreation)

Reference: a heavy-set man in an office chair, leaning back and lazily scrolling his phone, with the text "This job is driving me crazy" / "Me at work:". One continuous 13.9 s handheld shot from desk level; around 9 s the camera pans left to reveal the desks. Max is a close body match for the man in the reference.

Plan: Gabriel makes one reference still in Gemini, then runs Genjutsu Lite (motion transfer) by hand on the Higgsfield site with the clean driving video. The text gets added back in the edit.

## Files
- reference/reference_original.mp4: the reel as downloaded
- reference/driving_video_clean.mp4: same video with the burned-in text removed (use this as the Genjutsu driving video)
- reference/pose_frame_clean.jpg: a clean frame at 2 s, for the camera angle and pose

## Step 1: reference still (Gemini)

Attach in this order:
1. cast/max-pain/char_max_master_v2.jpg
2. episodes/03-me-at-work/reference/pose_frame_clean.jpg
3. episodes/02-just-relax/stills/still1_both_desk.jpg
4. episodes/02-just-relax/stills/still4_blank_monitor.jpg

```
Vertical 9:16 image. A real, unretouched smartphone photo taken from desk level: slightly soft, a little grainy, ungraded colours, mixed light. Never a render, never retouched.

Copy the camera angle, framing and body pose of the second attached image exactly: a low camera at the edge of a desk, tilted up, a man leaning far back in a black office chair in the centre-right of the frame, his right hand holding a phone up in front of his chest with the back of the phone facing the camera, his left arm resting on the armrest, the desk edge across the bottom of the frame. Use only the camera, framing and pose from the second image, never its person, clothes or room.

The man is the man in the first attached image: same face, bleached yellow-blond spiky hair with darker sides, bright yellow chin-strap goatee with no moustache and a clean upper lip, flushed red nose, pale blue eyes, stocky with a round belly. Oversized black double-breasted pinstripe suit jacket worn open over a white ribbed tank top, red suspenders with thin navy stripes and brass clips. No tie, no glasses, no watch. He looks relaxed and smug, half-lidded eyes on the phone, completely chilled out. The phone is a gold-cased smartphone with a shattered back glass.

The room is the apartment from the third attached image: cream plaster walls with scuffs, the black poster reading exactly RICH BY 40, the cork board with blank sticky notes, the dim warm ceiling light, night outside the window. On the cheap wooden desk on the left side of the frame stand two flat computer monitors like the one in the fourth attached image, both screens on and showing dark trading charts with green and red candlesticks, their glow lighting the left side of his face and the desk. The desk surface in the foreground holds the black keyboard and a few soda cans with plain labels.

No other people. No readable text except RICH BY 40. No logos, no watermark.
```

Check: no moustache; no glasses, watch or tie copied from the reference; phone in the same hand as the reference; both monitors clearly showing candles on the left; desk edge along the bottom like the reference.

## Step 2: Genjutsu Lite (motion transfer, Higgsfield site)

- Driving video: reference/driving_video_clean.mp4
- Reference images: the Step 1 still first, then char_max_master_v2.jpg
- Resolution: 720p if offered
- Prompt:

```
Real handheld smartphone video, unretouched, slightly soft and grainy. The man with yellow spiky hair and a yellow chin-strap goatee, no moustache, in an open black pinstripe suit over a white tank top with red suspenders, leans back in his office chair in a small apartment at night, lazily scrolling a gold phone with a cracked back, completely relaxed. Two monitors on the desk to his right show green and red candlestick trading charts. Keep his face, hair, goatee, outfit and the room exactly as in the first reference image for the whole clip. No glasses, no watch, no tie, no moustache. No on-screen text, no captions, no watermark.
```

Use the second free generation only if the first drifts (face, moustache, phone or the room).

## Step 3: edit
Add the text back in the reference's spots (quote line near the top, label over the chest), Montserrat ExtraBold white with a black outline. Suggested lines:
- top: "trading is so stressful"
- middle: "me during market hours:"
