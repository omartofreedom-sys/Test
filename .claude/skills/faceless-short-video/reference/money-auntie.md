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

## Voice (in progress)
- Round 1 previews: Deanne, Janet, Kendall, Rebecca, Jennifer, Noelle. The user first picked Deanne `00e580506bd44675a7432225d76053ac`, then said "needs more emotion".
- Round 2 (expressive): Madelina `9e06058304d140779d59e609d7400133`, Cassandra `13012cc0fee544e9a856df4d4e61ef2b`, Hallie `8f71d16d1fa84544a4db41a18264d613`, Cassidy `95d52e056b7b495dab8f090b44fa2ec4`, Emily `b3c48f2b29874f3ba019cc5ecec3784e`. The user said they "sound like a robot". These are HeyGen-engine previews, not ElevenLabs.
- The user wants "a voice from an actual Black woman". HeyGen's public library has no ethnicity or African American accent labels (searches for "African American", "black" and "southern" returned nothing), so never guess race from a voice's name or preview. Options offered: an ElevenLabs Voice Library voice with accent "African American", where a Professional Voice Clone is verified as the uploader's own voice (the user makes the MP3, then HeyGen lip-syncs it via audioAssetId); an API key saved through request_credential; a consented clone of a real woman; or HeyGen voice design. The user chose "keep it at HeyGen for now".
- HeyGen `design_voice` takes a speaker `image` (the avatar's preview URL) and `previewText` (her hook), so you can hear a voice built for her saying her actual line with no video render. Designed v1 voice: `230763d27bc9480ea6d0a56fb6560ad8`.

## First script — "Someone who decided" (Kids Entrepreneur Workbook)
`script-auntie-someone-decided.txt`, 144 words, hook 11 words.
Compliance: Ready after one fix. "something most adults never did" (an unsourced claim about most adults) became "something a lot of adults never learned" (user approved). The CTA "Be the someone who decides" differs from the previous post's gift ending.
