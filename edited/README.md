# Max Pain video log

Every finished video, where the final file lives and where it was posted. Add a row for each new video.

## Posted on Instagram @maxpaintrading

| # | Video | Posted | Caption | Reel | Final 1080p file |
|---|---|---|---|---|---|
| 1 | Day in the Life of a full-time day trader | 20 Nov 2026 | i've been cooking lately and wanted to show you guys my day 🤑🥷 | https://www.instagram.com/reel/Df-bbLrpRFC/ | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/fa451eb6-8148-4b6d-9a66-92b5bd56a1df.mp4 (33.3 MB) |
| 2 | New Whip | 21 Nov 2026 | new whip 🤑🥷🥶 | https://www.instagram.com/reel/DgAbPjihTso/ | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/d5c94d6d-8d8e-4fac-b8d5-650678e420ce.mp4 (21.8 MB) |
| 3 | Ep 1 Gas Station | 23 Nov 2026 | POV: your friend from college who told you not to day trade | https://www.instagram.com/reel/DgFtpZqsvEd/ | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/e7a610ac-6e5c-4d26-b65f-06094ecb11ff.mp4 (25.0 MB) |

All three went out through Metricool as Reels, shown on the feed, with the AI label on. From 2 Dec 2026 Max Pain is scheduled through Postiz.

The 1080p files are in the Higgsfield library and have not been copied into this repo or the Drive "videos" folder yet.

## Ep 2 Just relax (built 2 Dec 2026)

Max goes all in, Chad tells him to relax, one giant red candle wipes him out, the room floods red and Chad says "Ooof." Built from the Unc Trader "Just relax" handover, recast with Max as the trader and Chad as the mentor, in Max's phone-photo look.

- Stills: made by Gabriel in Gemini, in episodes/02-just-relax/stills/ (still 4 is the blank monitor for the code chart; end card and cover built in code).
- Clips: MAGI-2 on Higgsfield, 1080p, sound on, seed 20261120. 4 + 4 + 5 + 5 s = 45 credits, all four first take.
  - c1 Max sweating: hf job 68f9430d
  - c2 Chad "All right, just relax.": hf job e65dc78c
  - c3 Max "Okay." then the stare: hf job 392505c7
  - c4 red snap and Chad "Ooof." (start still 1, end still 5): hf job 2b8d74ba
- Chart: episodes/02-just-relax/kit/tools/make_chart_max.py (screen box re-measured for the flat monitor).
- Edit: built in the Higgsfield sandbox with kit/tools/build_episode.py at 1080x1920, then 1.1x speed with the music added at normal speed. Night grade on the blue shots, dip to black after the red, end card fade in. Captions in Montserrat ExtraBold, timed from the transcript of the finished cut.
- v2 (first end card, Still 5 with text), 17.3 s: https://d2ol7oe51mr4n9.cloudfront.net/user_3LHWvJJRZifcPv7vxD3eF8SiaxU/45f1cf55-2031-4ab5-85dc-9f968d797821.mp4
- Final: max_pain_just_relax_v3.mp4, 17.75 s. New end card: side-angle still of the giant red candle bursting out of the screen and through the floor (Gabriel, Gemini), held 0.5 s longer. https://d2ol7oe51mr4n9.cloudfront.net/user_3LHWvJJRZifcPv7vxD3eF8SiaxU/d90f4b6f-3466-414d-907b-7e4e28f20422.mp4
- v4 (saxophone bgm, Gabriel's track kit/music/saxophone.mp3, from 0s, +3.3 dB so it sits at the old track's level, same duck and 1.5 s fade): https://d2ol7oe51mr4n9.cloudfront.net/user_3LHWvJJRZifcPv7vxD3eF8SiaxU/37cc706e-56d1-475b-b7ff-d7c5b5438548.mp4
- v5b (audio fix, current): the +9 dB clip gains from the Unc kit were pushing the MAGI-2 dialogue 7 to 9 dB over full scale into the limiter, so "All right, just relax." sounded loud and squashed. Now: Chad's clips EQ'd (cut 550 Hz, +5 dB at 3.2 kHz, +3 dB shelf at 7 kHz) and compressed, Max's "Okay." lightly EQ'd, all three lines levelled to about -14 LUFS under the limiter, final peak kept at -2.1 dBFS. Caption timing for "All right," fixed from the waveform (speech starts 1.80 s into clip 2, Whisper had it 0.6 s early). https://d2ol7oe51mr4n9.cloudfront.net/user_3LHWvJJRZifcPv7vxD3eF8SiaxU/924869a3-a7a8-4af9-8759-a07cab3af1d9.mp4
- Lesson: MAGI-2 audio is much hotter than Gemini Omni Flash at 360p. Don't carry over clip gains from the Unc config; measure each line and level it, and time captions from the waveform rather than Whisper word times.
- v6: realistic trading screen replaces the handover's cartoon chart. Generic dark futures platform (no real brand) drawn by kit/tools/make_chart_real.py: NQ1! 1m candles, OHLC readout, price axis with live tag, volume, blue LONG 12 position line with P&L, account balance (about $5,000 down to $230 on the drop), "Margin call · position closed" alert, panel softness, bloom and phone grain. UI scaled 1.3x so it reads on a phone. Audio fix and sax bgm kept, peak -2.1 dBFS. https://d2ol7oe51mr4n9.cloudfront.net/user_3LHWvJJRZifcPv7vxD3eF8SiaxU/b68486e2-e5b8-46d6-ac93-234e48ab5f1a.mp4
- v7 (current, Gemini rerun): all four clips regenerated with Gemini Omni Flash 1.2 at 360p from the same stills (13.5 Higgsfield credits). Fixes from the v6 review: no blue flicker after the red flood, Chad speaks on his first frame, heartbeat down 4 dB, "Ooof" readable in the red, slow push-in on chart shots and the end card. 17.25 s, peak -2.2 dBFS. Not upscaled yet. https://d2ol7oe51mr4n9.cloudfront.net/user_3LHWvJJRZifcPv7vxD3eF8SiaxU/5d1a3c0c-758a-444b-82f2-5d5d57fad3fb.mp4 Saved to Drive (Max Pain Assets/videos) as 3.mp4. Scheduled on Postiz for Instagram @maxpaintrading at 3 Dec 2026, 7:00 MYT, as a feed Reel with the AI label and cover.jpg as the thumbnail. Caption "chad told me to just relax". Post id cmx62sqjv02rpqe07buqf5llh.
- Status: ready, not scheduled yet.

## Ep 3 Me while trading (built 2 Dec 2026)

Recreation of a "This job is driving me crazy / Me at work" reel: Max leaning back in his chair, lazily scrolling his cracked gold phone while the trading monitors run. Genjutsu Lite on the Higgsfield site (Gabriel's free generation), driving video = the reference with its text removed, reference images = locked Ep 3 still + Max master + monitor still (no Chad image). Text: "Bro, trading is so stressful" (top) and "Me while trading:" (over his chest), Montserrat ExtraBold white with black outline, in the reference's positions.

- Final: episodes/03-me-at-work/final/max_pain_me_while_trading_v1.mp4, 13.9 s, 720x1280, cost 0 credits.
- Scheduled: Postiz, Instagram @maxpaintrading, Wed 2 Dec 2026 11:00 PM MYT (15:00 UTC), post id cmx60phjw01utrs07nvt4rq92, AI label on. Caption: "Trading isn't for the weak. Genuinely stressful!" + #trading #daytrading #tradingmemes

## Scene stills, Day in the Life

First frames each clip was animated from, in the order of the final video. Saved in the Higgsfield library.

| Scene | Label on screen | Still |
|---|---|---|
| Hook: glued to volatile charts | Day In The Life of a full-time day trader | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/c1e68c64-035b-4ded-beb7-74466b44f95d.png |
| Getting out of bed | 2:23 PM | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/6e0eed98-42e8-4d74-b349-9760efb49b05.png |
| Phone call at the desk | 2:33 PM | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/a955a282-57ee-48e1-bcb5-7e5d8318dcb8.png |
| At the door | 3:00 PM | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/3fe93033-5d98-41ca-8d22-b4de3f8e5652.png |
| Brushing teeth, phone in the other hand | 3:05 PM | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/509b6bcf-3bc7-4e88-89d6-34a04fba78bd.png |
| Dark room | 2:30 AM | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/f094f42a-1436-42a4-a79d-d9ccd5052156.png |
| Back to bed | 7:30 AM | https://d2ol7oe51mr4n9.cloudfront.net/user_3H5jnA4wWTXYrc1g63cNPUL8kyU/0a669148-5960-42a6-928d-ead1391b7d31.png |

The seven separate 480p scene clips were working files and no longer exist. The final video is the only copy of that footage. Day in the Life follows the storyboard of this reference reel: https://www.instagram.com/reel/DfazYcgJc5N/

## Costs so far

- Day in the Life, including every test and revision: $10.80 on Treg plus 6.74 Higgsfield credits.
- New Whip and Ep 1 Gas Station upscales: Higgsfield credits only. Ep 1 was 5.69 credits.


## Ep 4 "pov: you check bros trading journal" (3 Dec 2026)
- v1: Max reads Chad's "trading journal", every page is a taped-in flex photo (cash fan, Chad on the white supercar, gold watch), then Max grimaces while Chad nods proudly. 8.8 s. Stills in Google Flow (Nano Banana, free), two clips in Flow Omni 1.2 Flash at 720p, 4 s each (24 Flow credits). Pages animated in the edit (episodes/04-trading-journal/kit/build.py). Vine boom, bruh and fah on each page, sax under. Car badge removed from page 2. Not posted yet. File: episodes/04-trading-journal/final/max_pain_trading_journal_v1.mp4
- v2: opening held 0.5 s longer, Max now looks up at Chad between pages (a puzzled look, then a deadpan to camera), and both page turns are real hand flips made in Flow from the page stills as first and last frames. Page-flip sound under each turn. 13.2 s. Extra spend: 4 clips (24 + 18 Flow credits), episode total 66 Flow credits. File: episodes/04-trading-journal/final/max_pain_trading_journal_v2.mp4
- v3: "JOURNAL" label on the notebook cover (opening still edited in Nano Banana, then the four wide clips remade from it in Flow, 48 credits), and white bloom flashes on six cuts, timed from the reference reel (about 12 frames, cut at the brightest frame). 13.6 s. Episode total 114 Flow credits. File: episodes/04-trading-journal/final/max_pain_trading_journal_v3.mp4
- v4: page shots rebuilt so nothing jumps. "day 1/2/3" is now written on the page stills in Flow, both flips remade from them (4 s, 1080p upscale), and every page shot comes from those clips, resumed after each look-up. The day 2 header morphed for a moment after landing, so it was locked to the clean last frame (kit/fixhdr.py). White flash on the cuts and a stronger one on each page landing. Also fixed a 1-2 frame drift per clip that made later cuts land after the flash peak. 13.7 s. Episode total 138 Flow credits. File: episodes/04-trading-journal/final/max_pain_trading_journal_v4.mp4
- v5: removed the white flash on both page landings (kept the four on cuts), sax now starts at 0 s. File: episodes/04-trading-journal/final/max_pain_trading_journal_v5.mp4
- v6: hook text moved down to eye level (centre at about a third of the frame), clear of both faces. File: episodes/04-trading-journal/final/max_pain_trading_journal_v6.mp4
- v6 scheduled on Postiz for Instagram @maxpaintrading at 4 Dec 2026, 11:00 MYT (4 hours after the 7:00 first-post slot), feed Reel, AI label on, cover stills/cover.jpg. Caption "his journal is mostly vibes". Post id cmx7e7mzk02sdmf070627zv9g.

## Anime test 1 "Panic" (9-10 Dec 2026)
- Shot-for-shot remake of a reference reel ("you need to panic, stop sleeping, feel nervous and get rich now" text cards, same audio) with anime Chad v5. Stills: 13 free Nano Banana stills in Google Flow (project "Dec 09 - 15:16", folder flow-mcp-out/PanicChad). Five shots animated in Flow with Omni 1.2 Flash, 3 s at 720p (45 Flow credits); the rest are stills with digital push-ins. Text cards in Montserrat, wide tracking, white on black. 10.3 s.
- v2: matched to the reference frame by frame: darker night grade on the opening shots, faster push-ins that settle before the cut, no movement on shots that are still in the ref, slightly heavier card text. File: episodes/anime-01-panic/final/panic_chad_v2.mp4
- First post after Gabriel cleared every queued Max Pain post on Postiz (10 Dec 2026).
- Scheduled on Postiz for Instagram @maxpaintrading at 10 Dec 2026, 7:00 MYT (6 PM ET on 9 Dec), feed Reel, AI label on, cover frame at 9.4 s (showroom walk). Caption: "chad's trading psychology: panic until it works / me still panicking on my first day trading account". Post id cmxgccjf1041nls077oosjnq6.

## Anime test 2 "How one trade changes everything" (10 Dec 2026)
- Remake of a claymation reference reel with anime Chad v5 (now the account's main character), reference audio, 12.8 s.
- Stills free in Flow; clips Omni 1.2 Flash 720p 3 s: subway, showroom, mall, plus the first punch and coffee (Miren account, 45 credits), then a rebuilt punch and a new "card declined" beat replacing the coffee (0xgabrielyao account, 18 credits).
- Edit: dark Panic-style grade, hook box in the middle until the phone close-up (4.42 s), card close-up then face reaction, medium train shot, anime impact flash and shake on the punch, push-ins on every shot. The card briefly turned red in the clip and was recoloured black in the edit.
- File: episodes/anime-02-one-trade/final/chad_one_trade_v5.mp4
- Scheduled on Postiz for Instagram @maxpaintrading at 10 Dec 2026, 3:00 AM MYT (2:00 PM ET on 9 Dec), feed Reel, AI label on, cover frame at 8.3 s (showroom walk). Caption: "one trade and my day trading life flipped overnight / still not over that card decline though". Post id cmxgfwrb605wrls07qblu838x.

## Anime test 3 "It doesn't matter how much you lose" (10 Dec 2026)
- Chad on a night rooftop drinking water, candle-chart words build down to a WINNING bar. One Flow still (free) animated with Higgsfield Omni Flash 1.2, 9 s at 360p (6.75 credits), very dark grade + blur + grain to hide the resolution. Reference audio.
- Final: episodes/anime-03-chad-refs/final/chad_winning_360p.mp4
- Scheduled on Postiz for 10 Dec 2026 10:00 PM MYT (14:00 UTC), Reel on feed, AI label on. Post cmxhf24l701f5lb07bnulbf12.
- "you got lucky / the luck": time-lapse from 10 Flow stills + a 3 s walk-in clip (720p, 6.75 credits), every change cut on the 120 BPM pulses, caption in the middle with a light darken. Final: episodes/anime-03-chad-refs/final/chad_lucky.mp4. Scheduled 11 Dec 2026 2:00 AM MYT (10 Dec 18:00 UTC), post cmxhh771902adjr07hygf1atp.
- "Pov: From nothing to freedom": Chad + girlfriend story, stills + 2 clips (hug 3 s, old couple 6 s, 720p), CRT balance text fitted to the screen, black title box, plain laptop in the ending. Final: episodes/anime-03-chad-refs/final/chad_freedom.mp4. Scheduled 11 Dec 2026 6:00 AM MYT (10 Dec 22:00 UTC), post cmxhh772202aejr07hkli88xp.

## Anime test 4 "when max calls vs when she calls" (11 Dec 2026)
- Chad declines Max's call, gets "come pick me up" from his girlfriend, launches the red LaFerrari through town, picks her up past a waving Max and leaves him in tyre smoke. 10 Flow stills (free) + 10 Flow clips (Omni 1.2 Flash 720p, 102 Flow credits), BGM from a reference reel at -5 dB, white flashes on hard cuts, Max's Japanese speech muted. 28.6 s, v4.
- Notes for next time: driving shots (about 11 s and 14 s) show no driver, so put Chad visibly behind the wheel; Max's face drifts off-model around 23 s.
- Final: episodes/anime-04-chad-pickup/final/chad_pickup.mp4
- Scheduled on Postiz for Instagram @maxpaintrading at 12 Dec 2026, 2:00 AM MYT (11 Dec 18:00 UTC), 4 hours after the 10:00 PM post, feed Reel, AI label on, cover frame at 2.5 s (lock screen with the hook). Caption: "max called twice and got declined / she texted once and the whole street heard the engine". Post cmxiovg0g004imo07n167mi1o.

## 80s cel / manga comics batch (scheduled 11 Dec 2026)
All six in episodes/anime-04-comics/final/, Reels on feed, AI label on, Instagram @maxpaintrading via Postiz.
- cel_ep1_teach_me_sensei.mp4: Sat 12 Dec 6:00 AM MYT (11 Dec 22:00 UTC), post cmxishe1q015xno0717j9xzla
- manga_car_v4.mp4 (manga panels in colour, akward2 at -8 dB, white flash cuts): Sat 12 Dec 10:00 PM MYT, post cmxishe2x015yno07h6yeq23r
- cel_ep3_3am.mp4: Sun 13 Dec 2:00 AM MYT, post cmxishe3q015zno075y7ax4bm
- manga_lottery_cel80s_v2.mp4: Sun 13 Dec 6:00 AM MYT, post cmxishe4g0160no07sinsi0a9
- cel_ep2_first_stop_loss.mp4: Sun 13 Dec 10:00 PM MYT, post cmxishe550161no07aljfad3j
- cel_ep4_morning_routine.mp4: Mon 14 Dec 2:00 AM MYT, post cmxishe5x0162no07bv7or17o

## I Couldn't Afford Steak (Pixar-style 3D series)
- Ep 1 (Max Pain Pixar Ep1 9x16.mp4, 57.5 s, Happy Wan 720p, hook "pov: you can't afford steak... yet", cover "Episode 1 / I Couldn't Afford Steak"): Tue 15 Dec 12:00 AM MYT. Instagram post cmxndgpde079wmq07zsibqjaa, Facebook (Max Pain Trading) post cmxndgpen079xmq07jq1rndux. Media on branch pixar-skit-media/post.
- Ep 2 "The Margin Call" (Max Pain Pixar Ep2 v5 9x16.mp4, 43.1 s at 1.1x, Happy Wan mix 480p/720p with pre-made voice lines, Ep1 BGM 8 dB under voices, gold Cinzel "previously on / I can't afford steak yet..." recap title and end card, cover "Episode 2 / I Couldn't Afford Steak" on the shot02 still): Tue 15 Dec 11:00 PM MYT (15:00 UTC), the slot of the best Max Pain post so far (4,071 views). Caption (no emoji): "chad got a margin call on his day trading account. guess whose name is on the paper / follow for part 3 / #daytrading #tradingmemes #trader". Instagram post cmxok0bj10032k707gq2woc8h, Facebook (Max Pain Trading) post cmxok0bk50033k707h6bs45q5. Media on branch pixar-skit-media/ep2/post.
- Ep 3 "Performance Review" (Max Pain Pixar Ep3 v4 480p.mp4, 31.9 s at 1.1x, Kling 4.5 480p clips from storyboard stills, voices synced to Kling lip timing phrase by phrase: Hale and Laurent Treg Gemini TTS (Algenib, Gacrux), Maya Treg Gemini TTS Leda, Max Higgsfield clone of the Ep1 voice; middle captions in the @lia reference style; gold "Performance review" hook over scene 1; end scene Maya with "Is Maya next? / Follow for part 4"; cover "Episode 3 / I Couldn't Afford Steak" on the shot04 still): Thu 17 Dec 5:00 AM MYT (16 Dec 21:00 UTC), best character-account slot (4 to 7 AM MYT) from the timing data. Caption (no emoji): "my boss fired me for eating ramen on the trading floor. i had already resigned at nine / follow for part 4 / #daytrading #tradingmemes #trader". Instagram post cmxpzo7zj04n3qu07ibyqjvew, Facebook (Max Pain Trading) post cmxpzo80e04n4qu07sjjltufk. Media on branch pixar-skit-media/ep3/post.
- Ep 4 "The Receipts" (Max Pain Pixar Ep4 The Receipts v1.mp4, 41.5 s at 1.1x, Happy Wan 480p clips from Gemini-chat stills (shot06 redone once for a red-face glitch); clip audio replaced by the Ep2/Ep3 voices time-fitted to the lip timing: Max and Chad Higgsfield seed_audio clones, Hale Algenib, Laurent Gacrux, Maya Leda (Gemini 3.8 Flash TTS in AI Studio); Ep3 middle-caption style and music bed; gold "Who blew up the fund?" hook over scene 1; inserts for the C. HALE ticket, 8.1M-views video, trade log and live comments; end card "Max's first order? / Follow for part 5"; cover "Episode 4 / I Couldn't Afford Steak" on the shot05 still): Fri 18 Dec 5:00 AM MYT (17 Dec 21:00 UTC). Caption (no emoji): "chad cried on camera and said i blew up his dad's fund. his own screen had the receipts / follow for part 5 / #daytrading #tradingmemes #trader". Instagram post cmxrqtgzo02a8o307yaanev7q, Facebook (Max Pain Trading) post cmxrqth0a02a9o307qgwn19wk. Media on branch pixar-skit-media/ep4/post. Cost about 64 Higgsfield credits.
