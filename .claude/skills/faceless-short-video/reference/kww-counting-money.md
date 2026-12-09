# Worked example — KWW "Ultimate Counting Money Workbook" (FINAL = v5, 8 Dec 2026)

Result: 58.8 s, 1080×1920, **25 fps**, -14.9 LUFS / -1.2 dBTP, 15 B-roll cards. Presenter rendered once (22 HeyGen credits) plus one 3.5 s hook insert for v5; v2–v4 were edit-only.
Status: approved, queued to post 2026-12-08 (Tue) as Post 01.

## Version history
- v1 → v2: B-roll from Drive + Pexels, captions tuned.
- v3: words no longer clipped — silence cuts from audio energy instead of Whisper end times (49.3 s → 59.3 s).
- v4 (final), from a full review:
  - Fixed two captions left at card height when the card ended: "SAME HABIT" across Grandpa's eyes, and "don't be the parent" over the workbook title. Cards now end at the next caption start.
  - "OR WATCHED MONEY LEAVE" was wider than the frame and is now wrapped on purpose.
  - The payday card is 0.6 → 1.67 s, starting at "At 16".
  - Output is 25 fps to match the render, so no lip judder.
  - The CTA moved from y=250 to y=300, clear of TikTok's top tabs.
  - Confirmed: all caption widths ≤ 735 px when rendered with libass (the earlier PIL estimate gave 8 false alarms), no presenter flashes, loudness on target.
- v5 (final), hook replaced: TikTok issued a **hate speech warning** on the hook "Poor parents never teach kids to count money" (Dec 8, 2026). It disparages a socio-economic group, so it is **banned** with any rich-vs-poor contrast. New hook: **"What happens when your kid never learns to count money?"**
  - Only the opening was re-rendered: HeyGen video `110a75ffaf47b2d8a4d0f70e3ac97ea1`, 3.47 s, same avatar, voice and settings.
  - It was spliced onto the old render at 4.12 s, in the silence before "At seven", with `scripts/splice_hook.sh`. The hook's last frame is held 0.12 s so build.py's silence cut swallows the join. The framing of the two renders matched exactly.
  - Caption chunks: `WHAT|HAPPENS` (32) / `when your kid` / `NEVER LEARNS` (T3) / `TO COUNT MONEY`.
Reference style: @tommoneymays "wealthiest families" TikTok (yellow captions, rounded B-roll cards on black, jump cuts, no music).

## Presenter
- HeyGen photo avatar "The Money Grandpa" `55c29941b9e1ab28d54bf4f45a55b2c9` (create_prompt_avatar: ~62-year-old, silver hair, salt-and-pepper beard, tortoiseshell glasses, charcoal suit, white shirt, pocket square, bar stool, ivy brick wall, coin jar on side table, golden hour, "not resembling any real person").
- Voice Hershel `08dd93144fd74effb732d209d030078c`, ElevenLabs eleven_v4, stability 0.5. Render video id `f597bb86682fc39d9f8a88c2d959534c` (64.4 s raw).

## Fact check
"More than one in four BNPL users paid late" — Federal Reserve: 26% of BNPL users paid late at least once in the prior year (Consumer & Community Context, Aug 2026; consistent with SHED report May 2026). On screen: "Source: Federal Reserve, 2026".

## B-roll plan (line → card: source, in-point)
| Line | Card | Source | In (s) |
|---|---|---|---|
| money is just a card tap | tap | Pexels 8541111 (card tap at market stall, hands) | 1.0 |
| birthday money disappears | bday | Pexels 10440850 ($100 bill close-up) | 1.0 |
| at 16, the first paycheck | payday | Pexels 10440849 (hands counting dollars) | 1.0 |
| is gone by the weekend | weekend | Pexels 5924986 (hand holding SALE bags) | 1.0 |
| everything goes into four easy payments | bnpl | Pexels 6898096 (phone checkout + card) | 1.0 |
| it started with a kid… watched money leave | kid | Pexels 6436522 (child on tablet, cropped y=570 so no face) | 1.0 |
| more than 1 in 4 … paid late | stat | stat_card.py (4 figures, 1 lit, source line) | — |
| here's the fix. real coins | coins2 | Drive KWW_Inside_Coins_Mixed-Coin-Addition_Closeup_08 `1Qww6-cRsGLlqRVHEPhhQCE_7zw_o3V3l` | 3.0 |
| real bills | bills2 | Drive KWW_Bills_Meet-10-20-50-100-Dollar_Pink-Pen_A11 `1VXl2KSOQ6DG624bmQfl7WaPNEm7enVXR` | 1.5 |
| in your kid's hand | hand | Drive KWW_Outside_Flipthrough_Bills-and-Payment_Street_09 `1NSXRDncbBiaSs36Djerub4Mj0wQ9PvbN` | 13.0 |
| let your kid count it | build | Drive KWW_Coins_Build-the-Total_A20 `1FnPWA3g8BXPDCVq7NN2W8ovioToxSonm` | 2.0 |
| pay with it | pay | Drive KWW_Shopping_Exact-Payment_Pink-Pen_A21 `1NlvvvtFyYjxuZZMzk8GCwa9_qUXo1tml` | 2.5 |
| count the change | snack | Drive KWW_Shopping_Snack-Shop_Pink-Pen_A13 `1PrCu3Y2CvC3dLN2YAw1aRipHK29VF_68` | 2.0 |
| touch it. count it. | touch | Drive Mixed-Coin-Addition_Closeup_08 (other page) | 6.0 |
| get the ultimate counting money workbook | cover | Drive KWW_Outside_Cover_Held-Against-Blue-Sky_01 `1vLOB7_9fyWf3LOLj2sxIEIGDuV7zw6Lh` | 12.0 |

Lines kept on the presenter: hook ("What happens when your kid never learns to count money?"), "Nothing leaves your kid's hand", "and nobody knows where it went", "Shoes. A phone. Groceries.", "Same habit. Bigger numbers.", "It never started with debt.", "Feel it leave…", "Watch it leave.", final line.

## Drive notes
- Workbook clip folders: Outside `1eiPYuDe9ocgBSmPfYtqPW1lwzK1wsujq`, Inside `1PGjfNU3CgVxL8DmHN4C3WeY6UUfbjHhZ`, pink-pen A-series `1kwHGIc0Xi81OQixLzNH1yMM2KpQza5N8` (1024×576 stored rotated → portrait, low-res).
- 11.mov / 12.mov = a different product (Kids Entrepreneur Workbook). `snaptik_*` = other creators — never use.
- Review folder "02 Needs Review" `16jQpfxnSGTxTxMpCax8uIc7d8BAb6npu`.

## SFX
HeyGen search_audio_sounds: "Click and Beep" `301b0b85c4407fa3` on "tap" (vol 0.55); "Metallic clink" `d90818be6dad0694` on "coins" (vol 0.6).

## Thumbnail / cover
- The user's rule: the thumbnail text is the hook, word for word, including the question mark.
- File: `Post 01 - Counting Money Workbook - THUMBNAIL (hook) 1080x1920.jpg`.
  - Frame: avatar_raw at 22.0 s (smile, eyes open, mouth closed).
  - Text: "b:190:WHAT HAPPENS" / "i:104:when your kid never learns" / "b:150:TO COUNT MONEY?".
  - Text block at rows 957–1335.
  - Drive: `1CDjxKKmPN6qBcQEM6bCUKsWaQGPqxY1u`. The old "Poor parents" thumbnail was trashed.
- On TikTok, set it at posting with "Select cover" → upload.

## Post notes
- Google Doc `Post 01 - Counting Money Workbook - POST NOTES` `1H_PN80FM95jwNvej72oH22n4XBi0N0-hsdHmDYvVVms` (v5; it replaced `1xgpmp…`, which had the flagged hook and was trashed), in today's folder. It holds captions and hashtags for TikTok, IG and Shorts, plus the checklist. (Old long format: from Dec 10 2026, post notes are short captions written to get comments; see SKILL.md and `post-notes-example.txt`.)
- TikTok hashtags: #financialliteracy #kidsandmoney #parentingtips #moneyhabits #homeschool #kidwealthwizards. IG adds #momlife #teachingkids.

## Music
- None in the master file, on purpose: the reference video has none, and it keeps the track swappable.
- The user adds music in TikTok at posting:
  - Commercial Music Library only, because this is a selling brand account; trending songs are for personal use only.
  - Warm piano, acoustic or lo-fi, about 80–100 BPM, no vocals.
  - Added sound at about 10–15%, original sound at 100%.

## Delivery (Google Drive, account owner = brand account)
- Posting system: `01 Posting Queue` `1xs0vaG9XQwPFQxbgGs5lA2Ru_-CTOtIf` → one folder per day, `YYYY-MM-DD Ddd - N Posts`, with each post's status in the folder description (`Post NN • Title • outfit • status`). Also `02 Needs Review` `16jQpfxnSGTxTxMpCax8uIc7d8BAb6npu` and `03 Published` `1MhG14BPqNLrnjMADqEiYqScdVqG0nWgX`.
- Today's folder: `2026-12-08 Tue - 1 Post` `1mBjlmJ1s4_F0dzHDfjiE54r6MjcFjFgA`. It holds the thumbnail; the user uploads the 38 MB v5 master there.
- Reference folder: `KWW Finished Videos` `1PoCmmYdxj4QjsCmeW0lPMaPANCV-g1si`, in My Drive root. It holds:
  - v5 HQ reference copy, `1FRphkxOYVMcG5eXLkbv_6WO0Xcf1ubQV` (1080p HEVC, 860 kbps, 7.4 MB, SSIM 0.983 vs the master);
  - v5 backup copy, `1rUnqoli7_NvrKFJddg_FMmmj8Yv-P3BA` (720p H.264);
  - v5 thumbnail copy, `1STG68hbvqekxpOyxzyNbRtwtlHObCxDx` (also saved in this repo as `reference/kww-counting-money-thumbnail.jpg`);
  - the v4 copies were trashed because they have the flagged hook.
- Connector limits: the Drive connector refuses uploads over about 7.5 MB per call, so the master can't be uploaded by me; the user uploads it. Downloads are capped at 10 MB; anyoneWithLink files can be fetched with curl from drive.usercontent.google.com.

## Open ideas the user may want next
- End card with handle / "link in bio" once the user gives the handle and link.
- Once posted, move the day folder's files to `03 Published` and note the post URL.
