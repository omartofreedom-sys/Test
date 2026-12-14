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
