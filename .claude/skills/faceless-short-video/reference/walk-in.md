# Walk-in open (type E): the presenter walks in and sits, then talks

**REJECTED by the user (15 Dec 2026): "Character look off, let's just stick to him sitting."** The image_to_video walk drifts from the talking avatar's look, and the user saw it. Don't offer the walk-in again unless the user asks. The shipped Grandpa video is seated only, built with `reference/stop-teaching-saving/build_saving_seated.py`. Notes below are kept only for reference.

The user asked for this on 15 Dec 2026 ("Can there stand up and walk"). It was first used on Grandpa's "Stop Teaching Saving First". It costs about 6 credits in total and needs no new talking render.

## Make it (ask before spending credits)
1. **Standing look** (1 credit): `create_prompt_avatar` with `avatarId` = the seated look. Use the same scene, camera and framing; the armchair is empty and he stands a few steps behind it, mid-stride. Check it at full resolution against the seated look: face, glasses, clothes, watch, shoes, empty chair. Example: Grandpa look 5b.
2. **Walk clip** (5 credits for 6 s at 1080p): `image_to_video` with model `heygen-video-1`, `duration 6`, `image` = the standing look and `endImage` = the seated look (the talking render's own start pose). Prompt: "walks calmly and naturally toward the … armchair, turns, and sits down in it, then crosses his legs and rests his hands on his knee, smiling… Natural gait, natural weight shift when sitting, realistic hands and feet. Background, chair, side table … stay fixed and unchanged. No talking, no extra people, no text." Poll with `get_model_video`.
   - **Output:** 1080×1890, 24 fps, 6.6 s, with matching foley (footsteps, a leather creak).
   - **Last row is black:** the clip's bottom row of pixels is black.

## Line it up with the talking render
- **Alignment:** SIFT plus `cv2.estimateAffinePartial2D` (`pip install opencv-python-headless`) between the walk's last frame and render frame 0 gave the same scale with a +14.5 px vertical shift. Fix it with `pad=1080:1920:0:15,fillborders=top=15:bottom=16:mode=smear`.
  - Use **bottom=16, not 15**: the clip's black bottom row otherwise smears into a black strip along the bottom edge.
- **Conform 24 to 25 fps** with `trim=start_frame=..,setpts=N/25/TB,fps=25`, and the audio with `atempo=1.04167`.
- **Pose convergence:** the mean absolute difference to render frame 0 was 37 at 3.5 s, 21 at 4.5 s, 13 at 5.6 s and about 12 (the floor) from 5.75 s. Cut at about 5.7 s.

## Edit it for retention (what was shipped, v2)
- **The voice starts on frame 0** (user, 15 Dec 2026: "Grandpa talking is delayed"). v1 had 1.5 s of silence before the voice and only came on camera at 4 s, and it read as a delay.
- **The whole spoken hook plays over the walk and the sit.**
  - Audio: render `[0.08, 2.42] + [2.62, 4.56]` (the 0.5 s pause between the hook sentences cut to about 0.3 s), 4.28 s.
  - Video: walk frames 30–137.
  - He comes on camera at the next line ("Now… saving matters"), so the hook's lip sync never shows.
- **Hook text on screen from frame 0** to the cut.
- **Crossfade to camera:** the last 0.25 s crossfades (`xfade`; both inputs need `settb=1/25`) into render frames 4.67–4.92, inside the silence before "Now". The body is the render trimmed at 4.92 s, about 70 ms before speech, so build.py's first segment starts at about 0.
- **Body build:** shift words.json by −4.92 s, drop the hook's words, and give build.py a script that starts at "Now" (drop the hook's caption chunk).
- **Levels:**
  - Foley at about −14 dB under the voice.
  - Gain-match the intro voice to the body: body LUFS over its first 3 s, minus the same render span run through the build's highpass+compressor chain (it was +8.7 dB).
  - Finish with `alimiter=limit=0.75:level=false`.
- **Checks:**
  - Audio lag at the seam: 8 ms.
  - Lip lag in the body is the same as in the raw render, where the mouth leads the sound by about 80 ms.
  - The transcript matches the script 176/176.

Full intro command: `reference/stop-teaching-saving/walkin_intro.sh` (hook text: `hook2.ass`); body build: `reference/stop-teaching-saving/build_saving.py`.
