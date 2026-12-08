# Worked example 2 — KWW "Ultimate Kids Entrepreneur Workbook" (v1, 8 Dec 2026)

Result: 72.3 s, 1080×1920, 25 fps, -14.7 LUFS / -1.3 dBTP, 11 B-roll cards. One HeyGen render, 81.0 s raw (video `8cf5012f776339e371cee29146c39e88`), with the same avatar, voice and settings as the Counting Money video.
Status: queued for 2026-12-09 (Wed) as Post 01, ready for the user's review.

## Script
- The user's script, with two compliance fixes the user approved:
  - CTA "Get The Ultimate…" became "This is why we made The Ultimate Kids Entrepreneur Workbook…", so the CTA type differs from the previous post's "Get…".
  - "A smart gift" became "A smart Christmas gift" (December rule).
- The hook "Wealthy families raise kids who see opportunities everywhere." is aspirational with no group put down, so it passes.
- 200 tokens. The Whisper transcript of the render matched the script word for word, and the final edit still holds all 200 words (re-transcribed and diffed).
- File: `script-kids-entrepreneur.txt`. Build file: `kids-entrepreneur/build_kids-entrepreneur.py`, a copy of scripts/build.py with this video's CH, BROLL and SFX.

## B-roll (card, words, source; make_card start/dur)
| words | card | source | start/dur |
|---|---|---|---|
| spot problems around them. The messy garage | garage | Pexels 4553203 (person buried under boxes), crop `scale=1080:-2,crop=1080:1350:0:349` | 1.0 / 3.9 |
| the neighbor with no time to walk the dog | dog | Pexels 5740421 (legs and leash only) | 1.0 / 3.2 |
| can I help with that? | door | Pexels 8517381 (hand at wooden door, 720p) | 0.3 / 2.5 |
| for a fair price? | cash | Pexels 6700654 (hand holding out a $10 bill) | 2.0 / 1.8 |
| to do the job all the way | wipe | Pexels 8469682 (hands wiping a windshield) | 20.0 / 2.4 |
| so the customer comes back | shake | Pexels 12893607 (handshake close-up) | 2.0 / 2.3 |
| a kid who notices… grows into an adult (×3) | ladder | `scripts/ladder_card.py`, rows lighting on each "a kid who" / "grows into" | 0 / 12.4 |
| people want to hire, and buy from | hire | Pexels 8061760 (business handshake, adults) | 3.5 / 3.5 |
| that someone might pay to fix? | leaves | Pexels 14471303 (leaf-covered sidewalk) | 1.0 / 2.7 |
| this is why we made The Ultimate Kids Entrepreneur Workbook | cover | Drive 11.mov: cover 0–2 s, then opens to the title page; crop `…:0:570` | 0.0 / 4.3 |
| business ideas, fair prices, customers, every dollar tracked | pages | Drive 12.mov: page flips ending on "How People Earn Money" | 30.5 / 5.3 |

Rejected:
- 4482358, 6565096, 8774182 and 7781748: they show a child's face.
- 8523224: lemonade with July 4th flags, wrong season.
- 6406024: black-gloved knock that reads as a burglar.
- 5921203: cocktail glass, not cash.

SFX: HeyGen "Three Wood Knocks" `b387170d41e87d5c` 0.1 s before "can" (vol 0.5); register.mp3 on "price" (vol 0.45).

## Drive 11.mov / 12.mov (Kids Entrepreneur product clips, 4K iPhone, rotation -90)
- 11.mov (16.8 s): cover held 0–2.0 s, then opens to the title page (2.5–4 s); cover sliding 6–8 s; cover held 11.8–13.0 s.
- 12.mov (36.6 s): cover 1.5 s, title page about 4.6 s, "This book belongs to" about 7.6 s, table of contents about 10.7 s, "Hey There, Future Entrepreneur" about 13.7 s, "How People Earn Money" about 35 s.
- The cover says "200+ business challenges". Don't say it as a feature unless it has been verified.

## Thumbnail
- Frame: avatar_raw at 21.6 s (smile, eyes open).
- `make_cover.py … "b:175:WEALTHY FAMILIES" "i:132:raise kids who see" "b:150:OPPORTUNITIES" "b:150:EVERYWHERE"`. The italic line was raised from 104 to 132 so that what crosses the play-icon box is a large line.

## Drive
- Day folder `2026-12-09 Wed - 1 Post` `1SmjYPsobHtchfEmvaYGe5cKJwCvC593H` holds:
  - the thumbnail, `1CCjXCYadWHKMN5Wrnaajjrwd-OSpiiMr`;
  - POST NOTES, `1bDyhWP8TbEs_PpArvWjKRUUglFZT_rMzLFDTSg7qDWc`.
- The user uploads the 48 MB master.
- KWW Finished Videos holds:
  - the HEVC reference copy, `1MkSUO0LSP0Bs7NjHq_BCGtilZUxqd8R0` (670 kbps, 7.2 MB, SSIM 0.979; 860 kbps gave 8.2 MB, over the upload cap);
  - the 720p backup, `1Q0iWEzjYNyCmHBoohYBkuHebll70Rj0p`;
  - a thumbnail copy, `1ujSiNBxVRLBFNM4uPsvgZ5fE9IInbEPv`.
