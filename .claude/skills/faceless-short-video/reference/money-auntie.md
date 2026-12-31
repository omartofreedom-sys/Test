# Presenter 2 — "The Money Auntie" (created 11 Dec 2026)

User brief: "A polished Black woman in her early 50s… a successful auntie giving you advice she actually wants you to use. No exaggerated gestures or showing off. The luxury is in the background; her advice earns the trust. Her home should scream rich."
On-screen text: **white** (`CAPCOL=white`, `make_cover.py --white`). The Grandpa stays yellow.

## HeyGen
- Avatar group `2d9e0855984ea95f1c4e55b994e2f0d4`.
  - Look 1, "sunlit home office", id `2d9e0855984ea95f1c4e55b994e2f0d4`: 1536x2752; cream blazer, pearl-and-gold necklace, beaded bracelet, orchid, brass lamp, cognac top-handle bag; floor-to-ceiling windows onto a garden. The bookshelves and coin bowl from the prompt did not appear.
  - Look 2, "grand office", id `eb07b3cd8b1513fe68d3ac73c7b66be6`: made with `avatarId` = look 1 so the face is kept, in a mansion library (shelves, chandelier, marble fireplace).
- The first attempt, `b98f79d25788bb30d636478628ec04ec`, named Chanel and Hermes and was refused with `moderation_failed` (no charge). Keep brand names out of avatar prompts.
- Cost: 1 credit per look.
- Framing: a wide shot from head to waist with the desk filling the bottom 40%. Her face is small, so the whip open (`WHIP`, 1.4x) doubles as her medium shot. Her cream blazer sits behind the usual caption row (y 1130), and white text has less contrast there. Consider talking-head captions over the dark walnut desk (y about 1400–1450, still above TikTok's caption area).

- **Look 2 checked at full resolution**: shelves, ladder, fireplace and painting read as a real room, with no garbled AI details. It shows the crystal bowl of gold coins (her brand signature, like the Grandpa's coin jar), and she is bigger in frame than in look 1.
- **User rule (11 Dec 2026): alternate the looks script by script** (look 2 for "Someone who decided", look 1 next, and so on), and "needs to look like a real background". Check every new look at full resolution for AI tells (garbled book spines, bent geometry, extra fingers) before using it.

## Look 2 prompt (worked, with avatarId = look 1)
The same woman, same face, hair, cream blazer and jewelry, seated at a dark walnut desk looking straight into the camera with a warm, knowing half-smile, hands resting calmly on the desk, visible from head to waist. Now in a grand, opulent home library office of a luxury mansion: double-height ceiling, floor-to-ceiling built-in walnut bookshelves filled with leather-bound books and a rolling brass ladder, a crystal chandelier, a carved white marble fireplace, tall arched windows with sunlight and manicured estate gardens beyond, a large framed oil painting, a white orchid and a brass desk lamp. On the desk, a small crystal bowl of gold coins. A structured cognac leather top-handle handbag with gold hardware sits off to one side, slightly out of focus. Rich, warm, sunlit, quiet luxury. Shallow depth of field, cinematic vertical photo.

## Look 1 prompt (worked)
Photorealistic vertical photo of a polished, elegant Black woman in her early 50s, warm and confident, short sculpted natural hairstyle, soft natural makeup, tailored cream blazer over a silk top, small classic gold-and-pearl stud earrings, fine gold necklace, one slim gold bracelet. She sits behind a dark walnut desk, looking straight into the camera with a kind, knowing half-smile, hands resting calmly on the desk, visible from head to waist with the room around her. A grand, sunlit home office in a luxury estate: floor-to-ceiling windows with soft morning light and manicured gardens beyond, built-in walnut bookshelves with leather-bound books, a white orchid, a brass desk lamp, a small crystal bowl of gold coins on the desk. A structured cognac leather top-handle handbag with gold hardware sits off to one side of the desk, slightly out of focus. Quiet luxury, nothing flashy. Shallow depth of field, cinematic. Fictional person, not resembling any real person.

## Voice (approved 11 Dec 2026: "Voice is perfect")
- Round 1 previews: Deanne, Janet, Kendall, Rebecca, Jennifer, Noelle. The user first picked Deanne `00e580506bd44675a7432225d76053ac`, then said "needs more emotion".
- Round 2 (expressive): Madelina `9e06058304d140779d59e609d7400133`, Cassandra `13012cc0fee544e9a856df4d4e61ef2b`, Hallie `8f71d16d1fa84544a4db41a18264d613`, Cassidy `95d52e056b7b495dab8f090b44fa2ec4`, Emily `b3c48f2b29874f3ba019cc5ecec3784e`. The user said they "sound like a robot". These are HeyGen-engine previews, not ElevenLabs.
- The user wants "a voice from an actual Black woman". HeyGen's public library has no ethnicity or African American accent labels (searches for "African American", "black" and "southern" returned nothing), so never guess race from a voice's name or preview. Options offered: an ElevenLabs Voice Library voice with accent "African American", where a Professional Voice Clone is verified as the uploader's own voice (the user makes the MP3, then HeyGen lip-syncs it via audioAssetId); an API key saved through request_credential; a consented clone of a real woman; or HeyGen voice design. The user chose "keep it at HeyGen for now".
- HeyGen `design_voice` takes a speaker `image` (the avatar's preview URL) and `previewText` (her hook), so you can hear a voice built for her saying her actual line with no video render. Designed v1 voice: `230763d27bc9480ea6d0a56fb6560ad8`, **the approved voice**. Render with `voiceSettings {engine_settings: {engine_type: heygen_voice, model: heygen-voice-1}, speed: 0.9}` and motionPrompt "Calm, polished, warm woman speaking straight to camera, stays seated at the desk, hands resting on the desk, only occasional small open-hand gesture, gentle knowing smile between lines. No exaggerated gestures."

## First script — "Someone who decided" (Kids Entrepreneur Workbook)
`script-auntie-someone-decided.txt`, 144 words, hook 11 words.
Compliance: Ready after one fix. "something most adults never did" (an unsourced claim about most adults) became "something a lot of adults never learned" (user approved). The CTA "Be the someone who decides" differs from the previous post's gift ending.

## Built: "Someone who decided", both presenters (11 Dec 2026)
One script, two videos: the Auntie (look 2, white text) and the Grandpa (yellow), same cards and open. Build script: `someone-decided/build_decide.py` (build_words.py plus CH, BROLL, SFX for this script, a `CAPY` env for the talking-head caption row, and NUM `"10":"ten"`).
- **Renders.** Auntie `225ec0ccccca520755bc7f9f9143026e` (57.6 s). Grandpa `4d08114d12c5b62966432d0c7cb63f71` (53.0 s, Hershel on eleven_v4). Both scored 146/146 words. base.en heard "That's someone" in the Grandpa render, but small.en confirmed "That someone".
- **Auntie settings.** `CAPCOL=white CAPY=1420`. Her captions sit over her hands and the walnut desk rather than the cream blazer. Her face is about row 700 and her hands about 1425. `WHIP=0.40,0.20,1.40,330` goes wide on "EVERY WEALTHY" and lands on "FAMILY".
- **Grandpa settings.** Default yellow, CAPY 1130, `WHIP=0.36,0.20,1.40,200`.
- **Open (rotated, user: "just mix it up").** The Auntie posts **v1** with shutter clicks + whip (intro 0.90 s, `click_intro.py intro.mp4 --sfx sfx/shutter_one.wav --shots pex/6700011.mp4@8 pex/7102423.mp4@6 ../clips/ent_12.mov@14`); 52.9 s, -14.3 LUFS. The Grandpa posts **v2** with the whip only (build.py output re-muxed at 48 kHz); 49.0 s, -14.6 LUFS.
- **Cards** (start/dur in the source; spans in build_decide.py):
  - paycheck: Pexels 6700011, adult hands counting dollars, 4/3.2.
  - bracelets: Pexels 7102423, kids' hands only, 3/4.2.
  - price: Pexels 36108516, market price signs, 2/2.6.
  - customer: Pexels 12893607, handshake, 1.5/2.4.
  - counted: Pexels 7735913, counting bills, 4/2.6, crop `scale=1080:-2,crop=1080:1350:0:0`.
  - money: ent_12.mov, the "How People Earn Money" page, 31.0/4.4, crop y 500.
  - future: ent_12.mov, the "Hey There, Future Entrepreneur" page, 12.3/6.2.
  - cover: ent_11.mov, 0/4.3, crop y 570.
- **SFX.** Register on "price" (0.4), beep on "talking" (0.3), clink on "counting" (0.45).
- **Results.**
  - Auntie: 52.9 s, -14.3 LUFS, peak -4.5 dBFS.
  - Grandpa: 49.9 s, -14.7 LUFS, peak -4.4 dBFS.
  - Both: widest caption 817 px, no WARNs. Frame strips at the open and every card edge were clean.
  - Re-transcribing the finals, base.en heard "pipe" for "price" under the register SFX; small.en confirmed "price" in both.
- **Lessons.**
  - Pick the money card from the *Entrepreneur* workbook pages. A Counting Money page was used first, which was the wrong book.
  - Start the paycheck card exactly at the "ENOUGH" chunk, or the caption flips position mid-word.
- **Covers.** `"b:150:EVERY WEALTHY FAMILY" "s:76:started with someone who decided" "b:165:ENOUGH WAS ENOUGH"`, with the text block in rows 1039-1335.
  - Auntie frame 57.4 s (`--white`); Grandpa frame 31.0 s.
  - See `kww-someone-decided-*-thumbnail.jpg`.
- **Posting.** Auntie Sat 12 Dec, Grandpa Mon 14 Dec, spaced apart because the script is the same. The captions and the open questions differ, so the posts don't read as duplicates.

## Look 3 — Mediterranean villa terrace (15 Dec 2026, "Three Signs")
Id `56686e336a0fb3ba21b194ec59ae53e6` ("Auntie - Villa Terrace (realistic)"), made with `avatarId` = look 1. Cobalt-blue tailored blazer, black silk blouse, black wide-leg trousers, gold-and-pearl earrings; cream linen armchair on a clifftop villa terrace (limestone, balustrade, olive trees, bougainvillea, cypresses and the sea), with a crystal bowl of gold coins on a marble side table. Checked at full resolution.
- Framing: full body seated, face about rows 520–740, black trousers from about 1250. `CAPCOL=white CAPY=1300 CARDY=290` (white captions read well over the black trousers).
- Render: `24e8cfaa7f53e40bc5a5d8978f3216b5`, 76.6 s, heygen_voice speed 1.0. The edit came out at 68.3 s, plus a 0.9 s open.
- Cover frame: the very end of the render (76.3 s), after she stops talking: mouth closed, slight smile.
- Prompt: "The same woman, same face and short sculpted natural hair. New outfit: tailored cobalt-blue blazer over a black silk blouse, black wide-leg trousers, gold-and-pearl earrings, fine gold necklace, slim gold bracelet. She sits relaxed in a cream linen armchair, legs crossed, hands on her lap, warm knowing half-smile at the camera, visible head to knees. On the shaded stone terrace of a wealthy Mediterranean clifftop villa: honey limestone walls, stone balustrade, olive trees in terracotta pots, bougainvillea, a marble side table beside her with a crystal bowl of gold coins and a white orchid. Beyond, cypress trees and the calm sea in the distance. Real editorial photo, full-frame camera, 50mm at f/2.8: soft late-morning light, true-to-life colors, no HDR, no glow, no oversaturation, real textures, natural shadows, small imperfections. Background softly out of focus like a real lens. Photorealistic, vertical."

## Look 4 — alpine chalet fireplace (19 Dec 2026, "Stop Saving Their Birthday Money")
Id `32d555d3824a2e528f3637b448bae8fb` ("Auntie - Alpine Chalet Fireplace (realistic)"), made with `avatarId` = look 3. Ivory turtleneck, chocolate-brown blazer and trousers, gold hoops; cream boucle armchair with sheepskin, stone fireplace with fire, snowy mountains through the windows, crystal bowl of gold coins and an orchid. Checked at full resolution (hands, coins, face).
- Framing: face about rows 520–850, hands on her knee around 1250–1350. `CAPCOL=white CAPY=1300 CARDY=290`; white captions with the black outline stay readable over the ivory sweater. Whip top 300: `WHIP=0.24,0.20,1.40,300`. Cover: `crop=771:1371:154:200,scale=1080:1920`.
- Render `849b9913a66b859b485349fab23a272b`, 57.6 s for 141 words at heygen_voice speed 1.0 (2.45 words/s). Edit 50.5 s + 0.9 s shutter open. Natural gestures; she was not stiff.
- Whisper writes "twenty dollars" as "$20" (one token) and "thirty-five"/"twelve" as "$35"/"$12"; split and rename those in words.json before building (small.en confirmed the audio).
- Prompt: "The same woman, same face and short sculpted natural hair. New outfit: ivory cashmere turtleneck under a tailored chocolate-brown wool blazer, chocolate-brown wide-leg trousers, gold hoop earrings, slim gold bracelet. She sits relaxed in a cream boucle armchair with a sheepskin throw, legs crossed, hands on her lap, warm knowing half-smile at the camera, visible head to knees. Inside the great room of a wealthy alpine chalet: a tall natural-stone fireplace with a real wood fire, warm timber beams, floor-to-ceiling windows onto snowy pine forest and mountains, a walnut side table beside her with a crystal bowl of gold coins and a white orchid. Real editorial photo, full-frame camera, 50mm at f/2.8: soft natural winter daylight mixed with warm firelight, true-to-life colors, no HDR, no glow, no oversaturation, real textures, natural shadows, small imperfections. Background softly out of focus like a real lens. Photorealistic, vertical."

## Look 5 — luxury car rear seat with the double-R headrest monogram (20 Dec 2026, "Three Things Before Twelve")
User: "put auntie in a roll Royce . Must show logo on it" and "I would like the double R logo" (accepted the trademark risk). HeyGen moderation accepted the monogram when it was described without the brand name ("interlocking double-R monogram embroidered on the headrest").
- Id `4135327880601432f10380c5a0c48d4b` ("Auntie - Luxury Car Rear Seat RR monogram (realistic)"), made with `avatarId` = `32d555d3824a2e528f3637b448bae8fb` (chalet look). Emerald silk blouse, black trousers, camel coat over the shoulders, pearl drop earrings; cream leather, walnut, starlit headliner, city lights at dusk.
- Checked: face matches the chalet look side by side, hands clean; on the render (`fff5e07090f275db71e589d99ba68b1f`, 71.7 s) the RR monogram stays sharp and unchanged in every sampled frame, blinks are 1–2 frames, lips close/open within 0–40 ms of /b/ /p/ bursts.
- Framing: face about rows 450–700. `CAPY=1300 CARDY=290 CAPCOL=white`, whip `WHIP=0.24,0.20,1.40,300` (the logo stays in frame after the push-in). Cover: `crop=772:1372:154:240,scale=1080:1920`.
- Prompt (893 chars): "The same woman, same face and short sculpted natural hair. New outfit: emerald-green silk blouse, black trousers, a camel cashmere coat over her shoulders, gold-and-pearl earrings. She rides as a passenger in the rear seat of a stately ultra-luxury saloon car at dusk, upright and relaxed, knees together, hands on her lap, warm knowing half-smile into the camera, framed head to knees. No seatbelt visible. Three-quarter angle from the far end of the rear bench. Cream leather with piping, lambswool rugs, burr-walnut trim, a starlit headliner with tiny lights. The empty headrest beside her has an interlocking double-R monogram embroidered in silver, clearly visible. No other logos or text. Soft blurred city lights through the window. Real editorial photo, 50mm at f/2.8, natural proportions, true-to-life colors, no HDR, no glow, real textures, natural shadows. Photorealistic, vertical."

## Look 6 — estate kitchen island (23 Dec 2026, "Three Money Phrases" and "Make Them a Deal")
- Id `2707470cd54abf3c302e5d473209e00c` ("Auntie - Estate Kitchen Island v2 (realistic)"). Plum silk blouse buttoned up, gold hoops and bracelet; marble island, cookies left, lemons right, garden window. The first try (`1d2c5770c26a777c93cedf827ec0748d`) had a neckline too low for a parenting page: ask for "buttoned up to the collar" in the prompt.
- Renders `71b1f4561b193c07b66274063dab10ec` (67.7 s) and `0051e42dff6833ec63d9a80c5c1cf868` (60.4 s).
- Framing: face about rows 400–900. `CAPCOL=white CAPY=1300 CARDY=290`, whip `WHIP=0.24,0.20,1.40,250`. Without a whip, lift the static hook (y 1055/1190/1325/1460) so the last line stays off the white marble. Cover: plain full frame, `--white --bottom 1350`.
- The first frames of a render can be a blink; a shutter or whip open hides it.

## Looks 7-9 (31 Dec 2026 batch; no coins, rich setting, seated)
- Look 7, formal dining room, champagne silk blouse: `7ddc0435a76ac0a20345308f743a92b7` ("Three Money Habits"), no whip. Needs the dark caption glow.
- Look 8, modern living room at dusk, burgundy blazer: `2fdcbc402ca21c3f93d0ab92dc860447` ("Three Lies"), `WHIP=0.24,0.20,1.40,270`.
- Look 9, garden bay window, pink tweed jacket: `c841725170a900a95247ee512f0b0ef1` ("Money Habits by 7"), `WHIP=0.24,0.20,1.40,60`. Needs the dark caption glow.
- All: `CAPCOL=white CAPY=1300 CARDY=290`.
