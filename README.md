# Max Pain AI Character

Locked assets and context for Max Pain, the AI trading character behind Instagram @maxpaintrading. Unbranded: no client logos, signs or brand colours.

Board: https://gabmiren.github.io/gabmiren-Max-Pain/ (only if GitHub Pages is turned on)

Pivot note (2 Dec 2026): this repo used to hold the Cyan character project. All Cyan-era files were removed on 2 Dec 2026 and the repo now belongs to Max Pain. The old files are still in git history (last Cyan commit: 15b381b). The repo was renamed from gabmiren-Cyan-AI-Character to gabmiren-Max-Pain on 2 Dec 2026.

## Who is Max Pain

A washed-up small-time broker, about 40, stocky and short with a round belly. Bleached yellow spiky hair, bright yellow chin-strap goatee with no moustache, flushed red nose. Oversized black double-breasted pinstripe suit worn open over a white ribbed tank top, red suspenders, white socks, black loafers. Always carries a gold-cased phone with a shattered screen. Every shot should read as an unretouched phone photo, never a polished render.

The full written lock is `cast/max-pain/max_pain_character_lock.json`. Paste its `video_identity_block` into every video prompt and send `char_max_master_v2.jpg` as @image1.

## Anime style test (Dec 2026)

On 9 Dec 2026 the account started testing a flat 2D manhwa style modelled on @ashanissick (study: `research/ashanissick_style_study_2026-12-09.md` in the Claude Project). In this style Chad is the protagonist and Max is the fat, scruffy loser learning from him. The anime sheets are `cast/anime/char_chad_anime_sheet_v5.jpg` and `cast/anime/char_max_anime_sheet_v2.png`. Keep them apart from the realistic masters: anime scenes use only the anime sheets.

## Folders

- `cast/max-pain/` Max master reference and the character lock JSON
- `cast/chad/` Chad master reference (second character, Ep 1 Gas Station)
- `cast/anime/` anime (manhwa) character sheets for the anime style test: Chad v5 and Max v2
- `props/cars/` Max's car and Chad's car
- `research/` trend pulls and account research
- `edited/README.md` log of every finished and posted video
- `claude-project/` copy of the Claude Project instructions
- `scripts/`, `stills/`, `edit/` are added when the first episode built here needs them

## Sources outside this repo

- Drive folder "Max Pain Assets": https://drive.google.com/drive/folders/1cGrb9QuO0hF1BqDvn-LVrXY7567T7dzd
- Asset index (Google Doc): https://docs.google.com/document/d/1T5bIWQRjqGNajT_1A3E8eBgB3GAUsyTfCkY8Oe8zF68/edit
- Character Bible (team shared drive, single source of truth): https://docs.google.com/document/d/1FiIaZH-uUeaku8X0ci3trM8RA98pgnV-MoYLknAcp4U/edit
- Final 1080p videos and scene stills live in the Higgsfield library; links are in `edited/README.md`

## How the videos are made

1. Stills: Gemini 3 Pro Image through Treg, 9:16 at 2K, Max master image as the reference.
2. Clips: Seedance 2.5 through Treg at 480p, each still as the first frame, audio generated, seed 20261120. Tests always run at 480p.
3. Edit: clips stitched with on-screen labels in Montserrat ExtraBold, white with a black outline, near the top. The title shows on the first scene only; later scenes show the time only.
4. 1080p: the approved 480p cut is upscaled with Higgsfield (ByteDance upscaler), then labels and the original audio are put back so picture, sound and text match the test.
5. Posting: scheduled through Postiz (https://platform.postiz.com) with the AI label on. The first three reels went out through Metricool.

## Rules

- Files named `*_master_*` are the approved versions. Always build new images from a master, never from a drifted output.
- Send models the raw GitHub link, not an attachment.
- Add every newly locked asset to `assets.json` so it shows on the board.
- Log every finished video in `edited/README.md`.
