# Worked example 3 — KWW "Signs your kid is a future entrepreneur" (v1, 9 Dec 2026, posts Thu 10 Dec)

Script: `script-kids-entrepreneur-signs.txt` (161 words). The user's draft CTA "This is why we made…" repeated the previous post's CTA, so the compliance check changed it to "That's exactly what The Ultimate Kids Entrepreneur Workbook is for." (approved).
Render: 60.4 s raw → 54.8 s edited + 0.9 s click intro = 55.9 s. All 161 words verified twice (raw render and final).

## Click-click-click cold open (user request)
- The user wanted the hook to "start with a click click click… sound like a keyboard or shutter" (reference TikTok by @tommoneymays, "They don't raise kids to chase money…", 65 s, 3.3M views).
- `scripts/click_intro.py`: 3 full-screen snapshot stills × 0.3 s, each with a white flash (fade from white 0.12 s), a slight push-in and one shutter click. Then concat it before build.py's output (see the script's usage; pad the intro audio with `apad=whole_dur=<video dur>`, because AAC ends it about 0.1 s short).
- Shots: Pexels 36108516@14 (price signs), 7159516@7 (hands colouring), 13929657@8 (phone on tripod). They tease the signs without repeating the card frames.
- SFX: HeyGen "Camera Burst" 618e3c54f29b2c13 has three click groups at about 0.1, 0.43 and 0.96 s. Cut one with `atrim=0.40:0.60,asetpts=PTS-STARTPTS,afade=t=out:st=0.15:d=0.05`.
  - Bug hit: `-ss` after `-i` plus afade `st=` used the original timestamps, so the whole cut came out silent. Always reset PTS before you fade.
- Bug hit: `amix … ,apad,atrim` hung ffmpeg. Use `amix=…:duration=longest,apad=pad_dur=1,atrim=end=<dur>`.

## B-roll (card, words; make_card start/dur)
| card | words | source |
|---|---|---|
| price | always asking how much things cost | Pexels 36108516, 2/4 |
| snacks | selling snacks (0.6 s, rhythmic) | 5976671 (hands tying gingerbread, 720p), 1/3 |
| draw | or drawings to friends | 7159516 (child's hands only), 3/3.5 |
| deal | trying to make a deal for everything | 12893607 handshake, 1.5/4 |
| tube | saying they want to be a YouTuber… or their own boss | 13929657 phone on tripod, 0.5/5 |
| grow | because that curiosity can grow into a real skill | 8522207 seedlings (landscape: `scale=-2:1350,crop=1080:1350:(iw-1080)/2:0`), 1/5 |
| pages | step by step, kids ages eight to twelve | Drive ent_12.mov 12.3/5 (table of contents → "Future Entrepreneur") |
| checklist | learn how to … every dollar they make (7.95 s) | `scripts/checklist_card.py`, rows tick at "a business idea / how to set / how to talk / how to track" |
| cover | that's exactly what The Ultimate Kids Entrepreneur Workbook | ent/cards/cover.mp4 (4.3 s max). The window was 4.27 s with "is for", so the card ends at "Workbook" |

- SFX: register on "cost", a beep on each checklist tick, clink on "every dollar".
- Checklist lesson: the bottom row was clipped by make_card's 5% push-in. Rows now span y 650–1140 of 1350.

## Thumbnail
- Frame: avatar_raw at 16.39 s (closed-mouth smile).
- `make_cover.py … "i:120:Your kid might be a" "b:180:FUTURE" "b:180:ENTREPRENEUR" "s:120:HERE ARE THE SIGNS"`

## HeyGen outage (9 Dec 2026)
- The render sat at "processing" for 1 h 50 min during a HeyGen incident ("All workflows are impaired", status.heygen.com).
- Credits were taken at submit. A re-render (approved by the user) was submitted, and the original finished about 90 s later.
- Lessons:
  - check status.heygen.com before assuming a job is lost;
  - after an outage, give stuck jobs about 30 min once the status page is green before re-rendering;
  - check the old job again right after re-submitting.

## Drive
- 01 Posting Queue / "2026-12-10 Thu - 1 Post": THUMBNAIL and POST NOTES Doc `16mVQmQbKudnbfHMtKICXeMQCoPEREWCmsg8953XbepE`. This is the short comment-focused version (text in `post-notes-example.txt`); it replaced the long version, which was trashed. Compressed stand-in `... - VIDEO preview 6.8 MB (do not post - post the 36 MB master).mp4` `1LKZ8cZJq2nvdc0OoMiw4ZgzCODZ8gmXt`: H.264 870k two-pass, SSIM 0.983 against the master. The user wants the highest quality, so the 36 MB master (4.9 Mbps) is what gets posted; the user saves it from chat.
- KWW Finished Videos (the user's reference folder) gets three files per video, named `REFERENCE - KWW <Video> - v1 FINAL 1080p HEVC.mp4` (two-pass libx265, 900 kbps video / 96 kbps audio, 7.0 MB), `... - v1 FINAL 720p backup.mp4` (two-pass libx264 720x1280, 820 kbps / 96 kbps AAC, 6.4 MB) and `... - THUMBNAIL (hook) 1080x1920.jpg`. Add a line for the video to the folder description.
