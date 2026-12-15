# The First Sale (Money Grandpa, look 3) — built 14 Dec 2026

Script: `../script-first-sale.txt`, written by the user; the hook was trimmed to 12 words with their approval. It passed the KWW compliance check: fictional "Imagine…" kid, no stats, exact book title, a "Grab…" CTA plus the gift line. Render `766e3bee33f4cd16d6b51aa1259f28b5`, 62.76 s.

## Verify
- The transcript diff is 147 to 147 words. The only differences are tokenization:
  - Whisper writes "two dollars" as one token, `$2`. NUM maps "2" to "two" and the alignment fills in "dollars".
  - "ten-year-old" comes out as `10 -year -old`; "35" needs `"35": "thirtyfive"` in NUM.
- small.en confirmed "Hands over $2." and "holding those two dollars like a trophy".
- Re-transcribing the final master gives the same result.

## Build
`WORK=$PWD SCRIPT=script.txt FONTS=fonts/ttf SFX=sfx CAPY=1350 WHIP=0.17,0.20,1.40,200 python3 build_firstsale.py avatar_raw.mp4 words.json body.mp4`. The output is 62.8 s cut to 55.3 s in 27 segments.

| Card | Source | On |
|---|---|---|
| bracelets | Pexels 7102423 (kids' hands) | "Homemade bracelets. A cardboard sign" |
| handover | Pexels 6624829 (one-dollar bills handed over in a blue spotlight), `make_card.sh … 2.2 2.0 "crop=1620:2025:270:720,scale=1080:1350"` | "Hands over two dollars" |
| counted | Pexels 7735913 | "Counts them. Then counts them again" |
| money | Pexels 6624835 (hand holding fanned dollars, same series as the handover), `… 2.0 2.6 "crop=1620:2025:270:520,scale=1080:1350"` | "But I can make money" |
| ladder | `ladder_card.py --left AGE --right "SHOWS UP AS" --rows "AT\|SIXTEEN\|A FIRST\|SIDE HUSTLE" …`, 9.18 s | "It shows up at sixteen … of their own" |
| future | ent_12 (workbook page) | "Give your kid their first table" |
| cover | ent_11 | "Grab The Ultimate Kids Entrepreneur Workbook" |

- **Don't reuse the `decide/cards/money.mp4` card here.** It is a workbook page, and the future and cover cards that follow are workbook shots too. Keep to one product shot per idea.
- **Don't use the Counting Money workbook clips (`clips/c07…`, `flip_coins`, `c19…`, `coins_equal`) in a Kids Entrepreneur Workbook ad.** They show the wrong product.

SFX:
- register on "two"; clink on both "counts"; beep on "Grab";
- the whoosh at the whip.

## Open, QA and delivery
- **Open:** A (shutter clicks + whip) using `click_intro.py intro.mp4 --sfx sfx/shutter_one.wav --shots ../decide/pex/7102423.mp4@3 pex/6624835.mp4@4 ../clips/ent_12.mov@14`. The intro is trimmed to 0.90 s and joined with crf 17.
  - The Dec 14 Grandpa post was whip-only, so this one uses the shutter.
- **Result:** 56.4 s, −14.9 LUFS, true peak −4.2 dB, widest caption 812 px.
- **Cover (video style, 14 Dec):** `make_cover_video.py` on the whip medium-shot frame at 14.6 s (`crop=771:1371:154:140`), with the lines `"b:NOBODY CLAPS" "i:for a kid's" "b:FIRST SALE…" "s:but it changes" "b:THEM FOREVER"`. The first cover (big headline over a gradient) was replaced at the user's request.
- **Posting:** Drive "01 Posting Queue / 2026-12-15 Tue - 1 Post".

## Money Auntie version (14 Dec 2026)
- **Look 3, "Penthouse Emerald (realistic)"**, id `f83b69ccfef0d1b552432fc60a9c7c00`, made with `avatarId` = her look 1. She wears a deep emerald suit and gold-and-pearl jewelry in a cream boucle chair, in a bright penthouse with the skyline softly out of focus. The crystal coin bowl and an orchid sit on a travertine table. The emerald gives white captions a dark ground. I chose it because the user said "you should decide". Full-resolution check: same face as looks 1 and 2, natural hands, no garbled details.
  - Prompt (same editorial-photo recipe as Grandpa look 3): "The same woman, same face, same short sculpted natural hair, same gold-and-pearl earrings. Now in a tailored deep emerald-green suit over a matching silk top, a fine gold necklace and a slim gold bracelet. She sits relaxed in a cream boucle lounge chair, hands resting together on her lap, looking into the camera with a warm, knowing smile, visible from head to knees. A bright modern penthouse living room high above a city: floor-to-ceiling windows with the skyline softly out of focus, pale oak floor, a low travertine coffee table beside her with a small crystal bowl of gold coins and a white orchid. A real editorial photograph on a full-frame camera, 50mm lens at f/2.8: soft natural daylight, true-to-life colors, no HDR, no glow, no oversaturation, real textures, natural shadows, background softly out of focus the way a real lens renders it. Photorealistic, vertical."
- **Script.** The user's **original hook**, "…but it changes one thing forever." It is 13 words, one over the rule; the user asked for it. That makes 148 tokens: the hook chunk is `(3,"ONE THING FOREVER",2)`. Files: `auntie/script.txt`, `auntie/build_fsa.py`.
- **Render.** `4b9e99f678ad50619221fdbd991efa3c`, 68.3 s, voice 230763d2… on heygen_voice at speed 0.9.
- **TTS slips.** She says "with **the** raise" and "with **the** business" where the script has "a". All three models (base.en, small.en, medium.en) agree when each phrase is transcribed in isolation, so the captions show what she says. This was not re-rendered because the meaning is unchanged; the user was told.
  - base.en and small.en also heard "asked" in context. Isolated, both small.en and medium.en heard "ask", so it is correct. **Always re-check a mismatch on a short isolated span (about 2 s) with more than one model.**
- **Whisper "$2" fix.** Whisper wrote "two dollars" as one `$2` token and gave "dollars" to the next word: "That" got 26.26–27.46 s, but the audio energy showed "dollars" ending at 26.7 and "That" starting at 27.35. This made the handover card 0.85 s long and showed the next caption early.
  - Fix: `words_fixed.json` splits each `$2` into two and dollars at the energy boundaries and moves the next word's start.
  - **Check the energy wherever one Whisper token covers two script words.**
- **Settings.** `CAPCOL=white CAPY=1440 WHIP=0.15,0.20,1.40,260`. Her face is about row 600 and her hands about 1300.
  - Ladder cue times: 0.75, 1.99, 3.37, 4.72, 7.04, 8.40, 10.24.
  - Same cards as Grandpa.
- **Open B** (whip only; Grandpa Dec 15 is A). The build output is re-muxed at 48 kHz. Result: 59.1 s, −14.2 LUFS, true peak −1.1 dB, widest caption 812 px. The frame strip is clean, and the final re-transcribe matches except the two "the" slips.
- **Cover.** `make_cover_video.py --white` on the frame at 0.04 s (closed-mouth smile), `crop=771:1371:154:190`, with the lines "NOBODY CLAPS / for a kid's / FIRST SALE… / but it changes / ONE THING FOREVER". Eyes at about row 540.
- **Posting.** Drive "01 Posting Queue / 2026-12-17 Thu - 1 Post", spaced from the Grandpa post on Dec 15 because the script is the same.

## B-roll v2 → v3 (14 Dec 2026)
- v2 rotated in the user's Drive workbook clips, but the user said there were too many book shots: "keep the story video and pictures and aim for the book toward end like prior video". v3 uses story footage for every story card and the workbook only for the future + cover cards. See `../broll-usage.md` for the exact clips.
- Both v3s were built with `CARDY=330`: captions sit above every card.
- Posted versions: `KWW_First-Sale_Money-Grandpa_v3_shutter-open_story-broll.mp4` (56.4 s, -14.9 LUFS) and `KWW_First-Sale_Money-Auntie_v3_whip-open_story-broll.mp4` (59.1 s, -14.2 LUFS). Widest caption 812 px for both.
