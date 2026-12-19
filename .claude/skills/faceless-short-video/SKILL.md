---
name: faceless-short-video
description: Make a vertical short-form video (TikTok/Reels/Shorts) end to end without CapCut — AI presenter from HeyGen (one render), B-roll from the user's Google Drive and free Pexels clips, yellow word-by-word captions, jump cuts that never clip words, SFX and loudness — edited with ffmpeg/Python. Use when the user gives a script (Kid Wealth Wizards / money-education content or similar) and wants a finished video "like the reference", or asks to re-edit, re-cut, add B-roll, fix captions/audio, or find clips.
---

# Faceless short-video pipeline (HeyGen presenter + ffmpeg edit)

Built and proven on the KWW "Ultimate Counting Money Workbook" video (v3, 59 s). Worked example: `reference/`.

## Ground rules from the user (keep these)
- **This job is video only (user, 14 Dec 2026).** Don't write or pitch scripts. Scripts come from the user. Take the script as given and run the compliance check on it before rendering, then build the video, cover and post notes.
- **Minimize HeyGen spend.** No test renders. Build and dry-run everything else first, then render the presenter **once**. Re-edits must never need a re-render (only a new voice/script does). Ask before any render that costs credits unless the user said "you do it".
- Presenter is **not the user**; male preferred. Current presenter: **"The Money Grandpa"** (fictional), HeyGen look/avatar id `55c29941b9e1ab28d54bf4f45a55b2c9` (photo avatar, ivy brick wall, coin jar = brand signature). Look 3 `e6a7d5284664b6deb7125c4d4e8e2387` puts him in front of a mansion with a classic red car (full body, `CAPY=1350`). All looks, prompts and framing: `reference/money-grandpa-looks.md`.
- Second presenter (Dec 2026): **"The Money Auntie"** (fictional), a polished Black woman in her early 50s in a cream blazer at a walnut desk in a sunlit estate office. HeyGen avatar group `2d9e0855984ea95f1c4e55b994e2f0d4`; look 1 has the same id. Her on-screen text is **white** (`CAPCOL=white` for build.py, `--white` for make_cover.py); the Grandpa stays yellow. Approved voice: designed voice `230763d27bc9480ea6d0a56fb6560ad8` (heygen_voice, speed 0.9). Talking-head captions at `CAPY=1420` (over the desk, not the cream blazer). Alternate looks script by script; look 3 `f83b69ccfef0d1b552432fc60a9c7c00` (penthouse, emerald suit, `CAPY=1440`) was added 14 Dec. Prompts, settings and the first finished video ("Someone who decided", built for both presenters from one script) are in `reference/money-auntie.md`.
- **One script for both presenters:** build the same cards and open into two folders and change only CAPCOL, CAPY, WHIP and the cover colour. Post on different days with different captions and questions.
- **HeyGen moderation blocks brand names in avatar prompts.** "Chanel stud earrings" and a "Hermes Kelly bag" gave `moderation_failed`, with no credits charged. The same prompt with "classic gold-and-pearl studs" and a "structured cognac leather top-handle handbag with gold hardware" went through. A prompt avatar look costs about 1 credit. To restyle a presenter while keeping the face, pass `avatarId` of an existing look.
- **HeyGen's voice preview clips use HeyGen's own engine**, and the user hears them as robotic. The video uses ElevenLabs (`eleven_v4`, or the more expressive `eleven_v3`), which sounds different. `create_speech` can't make ElevenLabs samples. To audition a voice for real, render a short hook clip with the avatar, after the user approves the few credits it costs.
- Voice the user approved: **Hershel** `08dd93144fd74effb732d209d030078c` on engine **ElevenLabs `eleven_v4`**, stability 0.5, speed 1. (HeyGen's own engine sounded "AI" to the user.)
- **Run the `kww-tiktok-compliance-check` skill on every script BEFORE rendering.** TikTok issued a hate speech warning on "Poor parents never teach kids to count money" (Dec 8, 2026). Never use "poor parents/families/kids" or any rich-vs-poor contrast. Aspirational framing ("Wealthy families teach this…") is fine. Other rules: hook ≤ 12 words with no numbers, 45–75 s, verified stats only, exact book titles and verified features only, the CTA type differs from the last post's, and in December say "a smart Christmas gift".
- Be skeptical and verify: transcribe the render and diff it against the script; check frames at every cut; measure loudness. Report what was checked.
- Never use other creators' footage (e.g. `snaptik_*` files in Drive). Never invent statistics; put the source on screen.

## Network hosts the environment needs
`files.heygen.ai files2.heygen.ai resource2.heygen.ai` (HeyGen media), `drive.usercontent.google.com` (Drive files >10 MB), `www.pexels.com videos.pexels.com` (stock), `huggingface.co us.aws.cdn.hf.co` (Whisper models; set `HF_HUB_DISABLE_XET=1`). Add via update_environment only on a real block.
**ffmpeg does not go through the proxy** — download with `curl -L` first, then process locally.

## Pipeline
1. **Script → beat sheet.** Split into lines; for each: caption chunks (tier T1/T2/T3), B-roll idea, SFX. Fact-check any number (primary source) and plan an on-screen source line.
2. **Presenter render (once).** HeyGen `create_video_from_avatar`: avatarId above, exact script verbatim, `aspectRatio 9:16`, `resolution 1080p`, default engine (Avatar 6 Turbo ≈ 20 credits/min), `voiceSettings.engine_settings {engine_type: elevenlabs, model: eleven_v4, stability: 0.5}`, motionPrompt "Calm, warm grandfather… stays seated… occasional open-hand gesture". Poll `get_video` every ~30 s+ (never recreate to poll). Download `video_url` with curl.
3. **Transcribe + verify words.** Re-check every mismatch on a short isolated span (about 2 s) with small.en and medium.en: in context the models carry over errors. Where one Whisper token covers two script words (e.g. `$2` for "two dollars"), check the audio energy, and split the token in a fixed words.json if the next word got its time. `python3 scripts/transcribe.py avatar.mp4 words.json` (faster-whisper base.en, word timestamps). Diff against the script; for any mismatch re-check that span with `scripts/verify_words.py avatar.mp4 <start> <dur> small.en` — base.en mishears (e.g. "Shoes"→"choose"); the larger model settles it.
4. **Find footage.**
   - *User's Drive first.* `search_files` with `mimeType contains 'video/'`. Files >10 MB can't come through the connector: check `get_file_permissions`; if `anyoneWithLink`, `curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`. Preview cheaply by grabbing 1 frame per file into a numbered contact sheet before downloading big files. Small pink-pen page clips (A-series) are only 576 px wide — fine on a card, slightly soft.
   - *Free stock: Pexels* (free, commercial OK, no attribution; don't imply endorsement; don't show identifiable people in a negative/"bad parent" light → prefer hands-only shots or crop faces out). Search page: scrape `https://www.pexels.com/search/videos/<query>/?orientation=portrait` with Firecrawl `formats:["links"]`, take `/download/video/<id>/` links, `curl -L -A Mozilla/5.0` → redirects to a 1080×1920 mp4. Pixabay (commercial OK) and Mixkit **Free License** only (its "Restricted" clips are non-commercial) are backups.
   - Show the user a numbered contact sheet of what was picked and why.
   - **Rotate B-roll; story first, book last.** Read `reference/broll-usage.md` before picking cards: no clip from the last ~5 posts, none shared between two versions of one script. Story lines get story footage (Pexels kids, hands, cash); the user's workbook clips only in the last one or two cards. Log every clip used there after each build.
5. **Cards.** `scripts/make_card.sh <src> cards/<name>.mp4 <start> <dur> [crop]` → 4:5 rounded card (875×1094, r=30) on black with slow push-in. Use crop `scale=1080:-2,crop=1080:1350:0:570` to keep a child's face out of frame. Stat card: `scripts/stat_card.py` then make_card (`--big "47%"` shows the exact number when the stat isn't a clean "1 in N"). Make each card ≥ its on-screen time (+0.3 s).
6. **Edit.** Fonts once: `scripts/setup_fonts.sh fonts/ttf`. SFX from HeyGen `search_audio_sounds` (type sound_effects): `sfx/beep.mp3` (card tap), `sfx/clink.mp3` (coins). Edit `scripts/build.py` sections 3 (caption chunks), 4 (B-roll plan) and the SFX list for the new script, then:
   `WORK=$PWD SCRIPT=script.txt FONTS=fonts/ttf SFX=sfx python3 scripts/build.py avatar.mp4 words.json out.mp4`
   Dry-run first on a stand-in (still image + fake word timings) to catch bugs before the real render exists.
7. **QA before sending** (all cheap): frame strip at every B-roll/caption change; `ebur128` → ≈ -14 LUFS, peak ≤ -1 dBTP; confirm no cut removed audio louder than -40 dB vs speech; build.py asserts every card covers its window.

## Style spec (from the reference video)
- 1080×1920, **25 fps** (match the HeyGen render; 25→30 duplicates every 5th frame and makes lips judder). Captions #F7D620 with black outline, built word by word. T1 = Oswald SemiBold 86 (sentence case), T2 = Oswald Bold 118 caps, T3 = Playfair Display Italic 112 caps (accent word, stacked over a T2 line as `"ACCENT|BIG LINE"`, style 32).
- Talking head captions at `CAPY` (default 1130); over a card at `CARDY` (default 640; use 330 = above the card when a card shows a page with printed headings, so captions never cover them); CTA title above the card at y≈300 (clear of TikTok's top tabs), size 84 so it never covers the product.
- Every other talking-head cut punches in to ~112%. Cards 0.6–2.5 s; never < 0.6 s (merge with the previous phrase instead).
- Audio: highpass 70 Hz, gentle compression, faint brown-noise room tone (no dead digital silence), SFX at -5 dB-ish, `loudnorm I=-14 TP=-1.5`.

## Open (intro) — the house style since 11 Dec 2026
**MIX UP THE OPEN, never the same start on back-to-back posts (user rule, 11 Dec 2026: "all the videos should not have the shutter camera start… just mix it up").** Rotate between:
- **A.** Shutter clicks + whip push-in (`click_intro.py` joined before a `WHIP` build).
- **B.** Whip push-in only (wide shot on word 1, whoosh zoom on word 2).
- **C.** Shutter clicks, no whip.
- **D.** A plain cold open straight into the hook.
- ~~E. Walk-in~~: rejected by the user on 15 Dec 2026 ("Character look off, let's just stick to him sitting"). Presenters stay seated; see `reference/walk-in.md`.
- **Hook text on a plain open (D):** give the hook's words a `(n,"",-1)` caption chunk (no word-by-word caption) and inject a static full-hook ASS block from 0 s to the next line's start, as `build_saving_seated.py` does.

Before choosing, check which open the previous post in "01 Posting Queue" uses (it's in each day folder's description), and write the open into the folder description. A no-shutter master is just build.py's output re-muxed (`-c:v copy`, audio `-ar 48000 -b:a 192k`). Don't re-encode the video.
Queue on 11 Dec 2026:
- Dec 10 Signs: C.
- Dec 11 Money Words v3: B.
- Dec 12 Auntie v1: A.
- Dec 14 Grandpa v2: B.
- Dec 15 Grandpa "The First Sale" (look 3, mansion + classic car): A.
- Dec 17 Auntie "The First Sale" (look 3, penthouse, emerald): B.
- Built 15 Dec: Grandpa "Stop Teaching Saving First" (look 5, orangery): D (plain seated cold open, static hook text from 0 s; the walk-in version was rejected). Auntie "Three Signs" (look 3, villa terrace): C (shutter only, with the hook text over the stills). Dates are not set yet, so keep them apart from each other and from the same open on the neighbouring posts.
The whip open comes from two style references: other creators' TikToks, kept in Drive under "KWW Finished Videos" in the subfolder "STYLE REFERENCES - other creators (study only, never post)", id `1o9Dz46cTsf_Hsd2sVcQWlrAKvMiEKSDh`. They are for study only; never cut them into a video.
1. **Click-click-click** (optional, rotate it; see above): `click_intro.py`, 3 × 0.3 s snapshots with shutter clicks, about 0.92 s.
2. **Wide shot** of Grandpa on the first hook word (the plain 1080×1920 HeyGen frame is already a full-body wide shot), with the first caption word on screen.
3. **Whip push-in.** A fast zoom-blur to a medium shot as the second word starts, plus a whoosh. Run `WHIP=0.24,0.20,1.40,200 python3 scripts/build.py ...`: the zoom starts at 0.24 s, lasts 0.20 s, ends at 1.4× with source row 200 at the top, and holds until the first jump cut. The whoosh is HeyGen SFX "Fast Whoosh" `5ae247cc40f79d97` (0.29 s, peak 0.11 s) saved as `sfx/whoosh.mp3` at vol 0.4. Set `tw` so the zoom lands on word 2: `W[1][0]` from `DUMPW` (`tw ≈ W[1][0] - 0.2`).
4. The first jump cut then zooms *out* to the normal 112% punch-in, which reads like the reference's angle change.
- Check with a frame sheet of seconds 0.6–2.4 (wide, blur, landed medium centred). Re-transcribe to confirm the whoosh covers no word. The 1.4× crop of the 1080p render is slightly soft but fine on a phone; don't go past about 1.5×.
- Don't zoom with `scale=w='..t..':eval=frame,crop=1080:1920:x=..in_w..`: crop keeps the first frame's `in_w`, so the zoom drifts off-centre (Grandpa ended up on the right edge). Don't blur with `tmix` at 25 fps either: it gives ghosted double images. `build.py` uses zoompan at 125 fps with `tmix=frames=5`.

## Lessons (bugs already hit — don't repeat)
- **New looks (19 Dec 2026):** HeyGen refuses brand names (a "Rolls-Royce" request became "stately ultra-luxury saloon car… no logos, badges or readable text"). `create_prompt_avatar` caps prompts at 1000 characters. Passenger shots: no visible seatbelt (user: "look weird with seatbelt"), legs not crossed, and a three-quarter angle from inside the cabin. Send the still for approval; each retry is about 1 credit.
- **Whisper money formatting:** "twenty dollars" comes back as one token "$20", and "thirty-five"/"twelve" as "$35"/"$12". Split and rename them in words.json (check the span with small.en first) so alignment hits 100%.
- **Stock clips that end empty:** some handover clips go blank after the action (Pexels 3943967 is blank after 2.6 s). Check a few frames across the whole card window, not just frame 0. Shorten the card window if the action ends early.
- **Audio must be 48 kHz.** `loudnorm` resamples to 192 kHz internally, so without a resample the master came out at 96 kHz (the Dec 18 Grandpa master shipped like that). build.py and every reference build now end the chain with `loudnorm=...,aresample=48000[aout]`. Check with `ffprobe -select_streams a -show_entries stream=sample_rate`.
- **Run builds one at a time.** Two builds in parallel ran out of memory and the kernel killed one ffmpeg (exit -9). Same for anything that decodes 4K Pexels sources.
- **Black first frame is not only a .mov problem.** Some 4K and 1080p Pexels sources also gave a black frame 0 after `-ss`. Check frame 0 of EVERY card (`signalstats` YAVG < 20 on `crop=600:600:240:660`) and trim 0.1 s where needed.
- **Compact Pexels search:** Firecrawl scrape with `formats:["links"]` and `includeTags:["a[href*='/video/']"]` drops the iStock ad links. Big results are saved to a file, so `grep -o 'pexels.com/video/[a-z0-9-]*'` it rather than reading the whole page. `curl` on pexels.com search pages gets 403; downloads still work.
- **Contact sheets:** `scripts/contact_sheet.py <dir> out.jpg id...` (4 frames per clip), `scripts/card_sheet.py <workdir> out.jpg` (first/middle/last frame of every card). Use a unique temp file per process; a shared temp name mixed frames from two sheets.
- **ASR mishears on the Auntie voice:** base, small and medium all heard "a lemonade" as "eliminate". To settle it, re-transcribe from 0.1–0.15 s into the word: here that gave "Lemonade stand", so the word was there and only the "a" was fast. On-screen captions carry the right text. Note it in QA rather than re-rendering.
- **New script, fast build:** `scripts/mkbuild_example.py` shows how to make a per-script build from an existing one by replacing only CH, BROLL, the static-hook events and the SFX list. Get card windows before cutting cards by exec-ing the build up to its card assert (see `reference/most-expensive-free/`).
- **Check the 48 kHz fix is in the template you copy from, not just in past outputs.** On 18 Dec the per-script builds were generated from `saving/build_saving3.py`, which never got `aresample=48000`, so the Auntie master came out at 96 kHz again. Always `ffprobe` the sample rate of every master; fix by re-muxing the audio (`-c:v copy -af aresample=48000 -ar 48000`).
- **Whisper can invent words at the very end of a render** (18 Dec: 13 zero-length words repeating the last line at 57.2 s, in the final 0.36 s). The diff shows them as an insert after the last script word. Check the timings (start = end) and drop them from words.json before building.
- **Long script on the Auntie voice:** she speaks about 10% slower than Grandpa (2.36 vs 2.6 words/s raw). A 203-word script would have run about 75 s edited, so it was rendered at voice speed 1.05 (73.8 s raw, 64.6 s edited). It sounded natural.
- **Cover frames when there are few pauses:** at speed 1.05 the transcript had almost no gaps over 0.12 s, so `gapframes.py` found only 4 frames. Sample the face every 1.5 s across the whole render instead and pick a closed-mouth smile.
- **Card frame 0 should show the subject.** Stock clips often start before the action (an empty pink backdrop before the hands come in, a card reader before the phone taps). Look at the card sheet and move the start to where the action is visible.
- **Caption over the presenter's face.** A card's extra tail ran 0.15 s into the next caption chunk, so the caption kept its card position (y 640), right across Grandpa's eyes once the card ended. build.py now ends any card at the next chunk start if the tail would overlap it by under 0.4 s. It also picks each caption's position from the span it actually covers, splitting at card edges, and prints `WARN` if a piece is under 0.3 s.
- **Measure caption width with libass, not PIL.** libass `\fs` is line height, so text renders at about 0.60× PIL width for Oswald and 0.72× for Playfair. Raw PIL raised 8 false alarms. build.py wraps any line over 840 px into two balanced lines using those factors. After a build, run `python3 scripts/widthcheck.py <WORK>/caps.ass <fonts/ttf> <tmpdir>` for true rendered widths, and keep everything at or under 840 px.
- **Back-to-back card shorter than about 0.7 s:** extend its start into the presenter's lead-in words, e.g. the payday card now starts at "At 16" (0.6 → 1.67 s). A 0.6 s card synced to a rhythmic beat ("Real coins. Real bills.") is acceptable. Never let Grandpa show for under 0.5 s between cards.
- **Fixing only the hook (or any line) without re-rendering everything:** render just the new line with the same avatar, voice and settings (about 1 credit). Then run `scripts/splice_hook.sh new_hook.mp4 avatar_raw.mp4 <cut_s> out.mp4`, with cut_s inside the silence before the first kept word (find it with an energy profile, under -70 dB). The script holds the insert's last frame 0.12 s, so build.py's silence cut lands on the join. Re-transcribe, update the script text and the first CH chunks, then rebuild. Check that the join falls inside a cut and that the framing of both renders matches.
- **Start a card where a caption chunk starts, and end it on the word after its last word.** A card that starts mid-chunk flips that chunk's caption between y 1130 and y 640 partway through, and build.py prints `WARN caption piece … flips position`. Fix it by moving the card start or re-splitting the chunk, e.g. `(3,"they teach kids",1),(7,"TO DO THE JOB ALL THE WAY",2)`. BROLL `last word idx` is inclusive, so count the window's words exactly; an off-by-one there gave the WARN on "HIRE AND BUY FROM".
- **HeyGen job stuck at "processing"?** Check status.heygen.com first. Credits are taken at submit, so ask the user before any re-render, and check the old job again right after one (on 9 Dec 2026 it finished 90 s after the re-render was sent).
- **No presenter stretch over about 10 s.** Fill long explanation runs with a timed graphic card, e.g. `scripts/ladder_card.py` (rows light up in sync). Get its timings by running build.py with `DUMPW=W.json`, which writes the output-time word timings and exits.
- **Re-transcribe the final edit and diff it against the raw transcript.** Every word must survive the cuts.
- **Reference copies must stay under about 7.5 MB.** Pick the HEVC bitrate as (7.2 MB × 8 / duration) − audio rate; a 72 s video needs about 670 kbps.
- **Words cut off** when jump cuts used Whisper word *end* times (they end early). build.py now cuts only inside real silence measured from audio energy (< speech-95th-pct − 38 dB, ≥ 0.25 s, keep 140 ms after / 70 ms before). Don't go back to timestamp-based cutting.
- Zoom scale must start larger than the crop (880 vs 875) or ffmpeg errors; add `setsar=1` before concat.
- A card shorter than its window ends early and exposes the presenter under a B-roll caption — asserted now.
- BROLL spans are script-token indices: count the words of the line ("do we have enough to buy this" = 7, so +6). A card in the `broll` printout that is much shorter than its line means a miscount.
- Whisper writes "five dollars" as one token, "$5", so the diff shows "dollars" missing. Confirm with verify_words.py rather than re-rendering.
- Caption chunk word counts must sum to the script's token count (asserted); "twenty-five" is one token; Whisper writes numbers as digits (mapped in `NUM`).
- Google Drive search returns at most the page size; check `nextPageToken`.
- Drive files owned by another account with `anyoneWithLink: writer` — mention the edit-access risk to the user; don't change sharing yourself.

## Cover / thumbnail (every video — the user wants one with each post)
- Covers don't show in the For You or Reels feeds. They show on the profile grid, in search, and on sound and hashtag pages, so a consistent cover style makes the grid look like a brand.
- **Platform options:**
  - TikTok: set the cover when posting ("Select cover" → upload from gallery, JPG/PNG under 5 MB). Changing it later isn't reliable.
  - Instagram: you can change the cover after posting, though sources disagree.
  - YouTube Shorts: custom uploads only in Studio on desktop, rolling out from July 2026.
- **Design:** 1080×1920.
  - Keep the face and headline inside rows 480–1350, the band all three platforms keep after cropping.
  - Keep small text out of the centre play-icon box (columns 440–640, rows 860–1060).
- **Covers look like a frame from the video, not a designed thumbnail** (user, 14 Dec 2026: "make the thumbnails look less thumbnail like and more like it's from the video"). Use `scripts/make_cover_video.py`. It draws the hook with the same libass caption styles and sizes as the video (T2 Oswald Bold 118, T3 Playfair Italic 112, T1 Oswald SemiBold 86, black outline and shadow), stacked the way the video captions it. It adds no gradient band and no oversized headline.
  - Use the video's own framing for the frame, e.g. the whip medium shot (`crop=iw/1.4:ih/1.4:(iw-iw/1.4)/2:<top>`), lowering `<top>` until the eyes are below row 480.
  - Example: `make_cover_video.py frame.png out.jpg "b:NOBODY CLAPS" "i:for a kid's" "b:FIRST SALE…" "s:but it changes" "b:THEM FOREVER" --fonts fonts/ttf [--white]`.
  - `make_cover.py`, the old big-headline style, is retired unless the user asks for it.
- **Thumbnail text = the hook, word for word** (user rule), split into lines the way the video captions it. Use a clean frame (smile, eyes open, mouth closed), then check `*_qa.png`. Large words over the centre play-icon box are acceptable; small words there are not.
- **Delivery:** upload the cover into the day's folder in Drive "01 Posting Queue" (`YYYY-MM-DD Day - N Posts`, with status in the folder description). The connector refuses uploads over about 7 MB (a 36 MB master was refused on 9 Dec 2026), so the full-quality master can't go through it. **The user wants the highest quality posted** (user rule, 10 Dec 2026). That means the master, at about 5 Mbps: send it in chat with SendUserFile and ask the user to save it into the post folder. Name it `Post NN - <Title> - VIDEO 1080p.mp4` in the folder description. A copy that fits under 7 MB has to drop to about 0.9 Mbps. For Signs that scored SSIM 0.983 in H.264 and 0.984 in HEVC: it looks fine but is not the highest quality. Upload one only as a preview or stand-in, label it "(preview, do not post)", and trash it once the master is in the folder. Settings for that copy: 1080x1920 H.264 High, two-pass `-preset veryslow`, video bitrate = (6.9 MB x 8 / duration) - 96k audio, AAC 96k, `+faststart`. A 1080p HEVC (H.265) copy at about 860 kbps works as a reference copy. The user's reference folder is Drive "KWW Finished Videos": add the 1080p HEVC copy, a 720p H.264 backup and the thumbnail, named `REFERENCE - KWW <Video> - ...` like the files already there.

## Post notes (every video)
- **Grandpa and Auntie posts go out the same day on different accounts** (user, 15 Dec 2026). Put both in one day folder (`YYYY-MM-DD Day - 2 Posts`): Post 01 Grandpa, Post 02 Auntie. Each gets a THUMBNAIL, a POST NOTES Doc and a compressed PREVIEW (HEVC about 650 kbps, under 7 MB, titled "not for posting"). The user saves the full masters there from the chat. First example: `2026-12-18 Fri - 2 Posts`.
- Each post's day folder in "01 Posting Queue" gets three files: first the THUMBNAIL (hook) and a Google Doc named `Post NN - <Title> - POST NOTES`, then the full-quality VIDEO, which the user saves from chat (see Delivery above). The folder description lists them and says whether the master is in yet. Create the Doc with Drive `create_file`, `contentMimeType: text/plain`; it converts to a Doc. **Upload the THUMBNAIL with `disableConversionToGoogleType: true`** (and `contentMimeType: image/jpeg`). Without it, the 14 Dec upload became an empty 1-byte Google Doc. Check that the result shows `mimeType image/jpeg` and the real `fileSize`.
- **Keep the Doc short (about 150-200 words): concise captions written to get comments** (user rule, Dec 9 2026). It contains only:
  - TikTok: the hook word for word as line 1, one or two open questions parents want to answer ("Which one sounds like your kid? What's the best deal they've ever pitched you?"), the book plus "Link in bio", and 5-6 hashtags;
  - Instagram Reels: the hook, one line of beats, one open question, the book plus "Link in bio", and 6-7 hashtags;
  - YouTube Shorts: a title, and a one-line description that ends with a question;
  - a pinned comment the account posts and pins right after publishing (an open question);
  - one line: "Before posting: set the thumbnail as the cover and turn on the AI-generated content label." The label is required for the realistic AI presenter.
- **Questions, not comment bait.** Meta's guidelines treat "comment baiting" (asking people to comment with a specific word, number, phrase or emoji, e.g. "comment 1 or 2") as engagement bait and show those posts less (facebook.com/business/help/259911614709806). Ask real open questions instead. If a caption states a fact, the fact needs its source; avoid facts in captions instead. Leave out checklists, claims notes and refund notes: tell the user those in chat.
- **No emojis in text sent through the Drive connector.** 4-byte characters come out garbled (💵 became "ðµ"); —, • and ━ are fine. Tell the user to add emojis in the app. Always read the Doc back with `read_file_content` to check it.
- Worked example (current format): `reference/post-notes-example.txt` (Signs video, Dec 10 2026).

## Files
- `scripts/build.py` — the editor (alignment, silence-based cuts, ASS captions, cards, SFX, loudness).
- `scripts/transcribe.py`, `scripts/verify_words.py` — faster-whisper (decodes via ffmpeg; PyAV breaks).
- `scripts/make_card.sh`, `scripts/stat_card.py`, `scripts/setup_fonts.sh`.
- `scripts/make_cover.py` — cover/thumbnail in caption style + safe-zone QA overlay.
- `scripts/widthcheck.py` — renders every caption with libass and reports true widths (QA after each build).
- `scripts/ladder_card.py`: if the first `--times` value is above 0, the card opens with every row unlit until that cue, and the clip length equals the end time. Start the card on the lead-in words, e.g. "It shows up". (Before 14 Dec the clip started at the first cue and came out short.)
- **Hook text from frame 0 on every open** (15 Dec 2026): burn the hook (same caption styles, `hook.ass`) over the shutter stills or the walk-in, so the first frame is never textless. click_intro.py no longer flashes white on the first still. A full-white frame 0 hid the white hook text and makes a bad first frame.
- **Rotated .mov sources (the Drive workbook clips) give a black first frame in make_card.sh.** Cut 0.1 s off the card's head (`ffmpeg -ss 0.1 -i card.mp4 ...`, making it 0.1 s longer first), then scan the body for near-black frames (`signalstats` YAVG < 20).
- **Two-line captions over cards use `CARDY=290`** (330 let a stacked line touch the card top). If an italic top line wraps, split the chunk into a T1 line plus a T2 line instead of a three-line stack.
- `scripts/checklist_card.py` — rows tick on in sync with the voice (e.g. the workbook's skills list); `scripts/click_intro.py`: the "click-click-click" shutter cold open. Use it on some videos only, rotating opens so consecutive posts never start the same way.
- `reference/post-notes-example.txt` — current POST NOTES format (short captions written to get comments).
- `reference/kww-money-words.md` — worked example 4 (Counting Money "Money Words": stat card with `--big "47%"`, mantra checklist, token-count and `$5` lessons); build file `reference/money-words/build_words.py`.
- `reference/kww-kids-entrepreneur-signs.md` — worked example 3 (click intro, checklist card, HeyGen-outage handling).
- `scripts/ladder_card.py` — timed "as a kid → as an adult" graphic card; `scripts/splice_hook.sh` — replace one line of a render without re-rendering.
- `reference/kww-counting-money.md` — beat sheet, sources, clip IDs and decisions for the finished example; `reference/script-counting-money.txt`.
- `reference/kww-kids-entrepreneur.md` — second worked example (11 cards, ladder card, Drive 11/12.mov timings); its build file is `reference/kids-entrepreneur/build_kids-entrepreneur.py`.
