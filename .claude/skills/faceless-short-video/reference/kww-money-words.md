# Worked example 4 — KWW "Money Words" (Counting Money Workbook), for Fri 11 Dec 2026

Result: 60.7 s (0.92 s click intro + 59.5 s body), 1080x1920, 25 fps, -14.9 LUFS, peak -4.1 dBFS, 10 cards.
One HeyGen render: `2fb6b263b2c55c155520db8bb54fda3b` (67.3 s raw, finished in about 3.5 min). Script: `script-money-words.txt` (173 words).
Build file: `money-words/build_words.py` (copied from the Signs build; sections 3 and 4 and the SFX list rewritten).

## Compliance (before the render)
- Hook "Wealthy families teach their kids these money words early." (9 words, no numbers, aspirational): passed.
- The stat was checked against the primary source, the Fed's "Economic Well-Being of U.S. Households in 2025" (May 2026): "Forty-seven percent of adults ages 18 to 29 received help from someone outside their household to pay an expense in the prior 12 months." The script says "almost half of adults under thirty got help paying an expense last year", which is accurate. The previous Counting Money video used the BNPL stat, so the rotation rule holds.
- Fixed before the render: the user's ending "Be the parent who gave your kid the words" repeated the previous post's CTA type ("Be the parent who sees it early") and had a tense error. The user chose the gift ending: "...a smart Christmas gift that gives your kid the words."
- Kept at the user's choice: "Not because they aren't smart. Because nobody gave them the words." (a script-writer template line; the Fed gives no cause).
- The Counting Money workbook's verified features don't include saving or "later", so the B-roll shows only real pages (the "Enough or Not Enough?" store page) plus generic stock.

## Cards (words → card: source, in-point/duration)
| Words | Card | Source |
|---|---|---|
| do we have enough to buy this? | enough | Drive clips/shopping.mp4 (workbook page "Enough or Not Enough? Do you have enough to buy each item?") 0.3/4.9 |
| is this toy worth five dollars of your money? | toy | Pexels 30765045 (toy store aisle) 0/4.95 |
| not today, but we can save for it | hourglass | Pexels 7944932 3/6 |
| grows into an adult who checks before spending | calc | Pexels 7710747 with crop `scale=1080:-2,crop=1080:1350:0:698` (hands and calculator, face out of frame) 8/6 |
| ... doesn't buy everything on sale | sale | Pexels 5926063 (SALE tag on a gift) 3/6 |
| ... saves first | notes | Pexels 6699608 (hands counting bills) 4/6 |
| The Federal Reserve found ... last year | stat | `stat_card.py --big "47%" --label "OF ADULTS UNDER 30\|GOT HELP PAYING AN EXPENSE\|IN THE LAST YEAR" --source "Source: Federal Reserve, SHED 2025 (May 2026)"` |
| Enough. Worth it. Later. Say them every week. | checklist | `checklist_card.py --title "MONEY WORDS" --rows "WORD ONE\|ENOUGH" "WORD TWO\|WORTH IT" "WORD THREE\|LATER" --times 0.05,0.68,1.36,3.9` |
| The Ultimate Counting Money Workbook | cover | Drive clips/cover_sky.mp4 11.3/4.9 (book already in frame) |
| a smart Christmas gift | gift | Pexels 6099389 (hands tying red ribbons) 2/6 |

Click intro: `click_intro.py intro.mp4 --sfx sfx/shutter_one.wav --shots pex/30765045.mp4@2 clips/shopping.mp4@2.5 pex/7944932.mp4@6`.

**v2 (11 Dec 2026): reference-style open.** Same click intro, then `WHIP=0.24,0.20,1.40,200` in the build: wide Grandpa on "WEALTHY" (0.92–1.16 s), a whoosh and zoom-blur push-in to a 1.4x medium shot landing on "FAMILIES" (1.36 s), held to the first jump cut (4.27 s), which zooms back out to the 112% punch. Joined as `[intro v][intro a padded to 0.92][body v][body a] concat`, x264 crf 17 slow.
QA: 60.6 s; -14.9 LUFS; peak -4.2 dBFS. The re-transcript is word-for-word identical to v1 (172/172 Whisper words; v1 matched the script 173/173), so the whoosh covers nothing. Segment 0 holds no card, so the cards are unchanged. The frame sheet shows wide, then blur, then a centred medium shot.
The pattern that worked: each "Word N. X." on Grandpa (caption style 32: `WORD ONE|ENOUGH`), the "As in..." example on a card, then the lesson back on Grandpa.

## Lessons from this build
- **Count BROLL spans in script tokens, not by eye.** "do we have enough to buy this" is 7 tokens. I used +5, so the card ended at "buy", and the 0.4 s rule then trimmed it to 0.61 s. Check the `broll` printout: a card much shorter than its line means a wrong span.
- **Whisper writes "five dollars" as one token, "$5"**, so the diff shows "dollars" missing. Confirm with `verify_words.py ... small.en`. When diffing the final, expand "$N" to "N dollars".
- **Don't start the cover card on a T1 lead-in.** "this is why we made" sat at y 640 across the book cover. Start the cover at the title words; the WORKBOOK caption then sits above the card at y 300.
- **A checklist title must not repeat a caption shown at the same time** ("SAY THEM EVERY WEEK" appeared twice). Use a label instead ("MONEY WORDS").
- Run the two reference encodes from one script file, not as `a && (x) & (y) & wait` on one line: the background split lost the variables.

## Thumbnail
Frame: avatar_raw at 8.45 s. `make_cover.py frame.png out.jpg "b:175:WEALTHY FAMILIES" "i:124:teach their kids these" "b:200:MONEY WORDS" "b:150:EARLY." --fonts fonts/ttf` (text block rows 787-1335; only the large italic line crosses the play-icon box). File: `kww-money-words-thumbnail.jpg`.

## Drive
- 01 Posting Queue / "2026-12-11 Fri - 1 Post" `1u_G5v2SgCTg8B2ARExqzSdaffrRz4awb`: THUMBNAIL `16qwmLgooZvZlOoKGBZLzbrg6OAiFkEA6`, POST NOTES Doc `1BxD39eqFU4d6KywnwTnrBWLOn9UWN8lF2n0IsMpSw40` (short, open questions). The user saves the 37 MB master from chat.
- KWW Finished Videos: `REFERENCE - KWW Money Words - v1 FINAL 1080p HEVC.mp4` (813k, 6.9 MB), `... 720p backup.mp4` (780k, 6.7 MB), `... THUMBNAIL (hook) 1080x1920.jpg`.
