# The Money Grandpa — looks

Avatar group `55c29941b9e1ab28d54bf4f45a55b2c9`. Voice Hershel `08dd93144fd74effb732d209d030078c`, ElevenLabs `eleven_v4`, stability 0.5, speed 1. Captions are yellow.

## Look 1 — ivy brick wall (original)
Id `55c29941b9e1ab28d54bf4f45a55b2c9`. Charcoal suit, open white shirt, seated on a stool, coin jar. Talking-head captions at CAPY 1130. Whip top row 200.

## Look 2 — mansion driveway, first try (14 Dec 2026, NOT used)
Id `d5441ad069731a4e6cede896cdc6ef8f`. Rejected: it looked AI-made (golden HDR glow, car wrapping around him). The user asked for a background "as realistic as possible", which led to look 3. Made with create_prompt_avatar and `avatarId` = look 1, which keeps the face (about 1 credit).
- User brief: a new outfit, sitting in front of a mansion with a Porsche or Ferrari behind him, "rich and just relaxed".
- Decisions:
  - **No brand names** in prompts, because HeyGen moderation refuses them. The car is described as a "red mid-engine Italian-style sports car with no logos".
  - **No drink.** The user first wanted a glass of wine. TikTok's Community Guidelines (Regulated Goods, 2026 H2) list "In some regions, showing adults having or consuming alcohol" as **FYF INELIGIBLE & AGE-RESTRICTED**. The user then chose no drink at all ("Let's not do a drink"). Never put alcohol in a KWW scene.

Look 2 prompt (too glossy; don't reuse this style):
The same man, same face, same silver hair, same round tortoiseshell glasses and trimmed white beard. Now wearing a tailored camel cashmere overcoat over a cream cable-knit turtleneck, charcoal wool trousers and polished brown leather loafers, a classic gold wristwatch. He sits relaxed in an elegant wrought-iron garden armchair, one leg crossed, hands resting calmly on his lap, looking straight into the camera with a warm, easy smile, visible from head to knees. Behind him, a grand stone mansion with tall windows, white columns and manicured hedges on a sunlit gravel driveway, and a glossy red mid-engine Italian-style sports car with no logos parked behind him, slightly out of focus. Golden late-afternoon light, quiet luxury, calm and relaxed. Photorealistic, shallow depth of field, cinematic vertical photo.

## Look 3 — mansion driveway, realistic, classic car (USE THIS ONE)
Id `e6a7d5284664b6deb7125c4d4e8e2387` ("Mansion Driveway v2 realistic"). Camel coat, cream turtleneck, black wrought-iron chair, limestone country house, classic 1960s-style red GT with wire wheels (no readable badge). The user chose it over a modern car ("Let's keep classic car", 14 Dec 2026).
- **What made it look real:** describe a real editorial photograph and the camera itself ("full-frame camera, 50mm lens at f/2.8"), and ban the AI look outright ("no HDR, no glow, no oversaturation"). Ask for small imperfections (weathered stone, fallen leaves), place the car side-on "a few meters behind him", and say the background should be "softly out of focus the way a real lens renders it".
- **Framing:** full body, seated. The face is about row 540 (head rows 380–680), hands about 1150, trousers 1200–1600. Use `CAPY=1350` (captions over the dark trousers read well) and `WHIP=<tw>,0.20,1.40,200` (lands on a medium shot with the face about row 476). Cover frame: `crop=900:1600:90:60,scale=1080:1920`, which puts the eyes around row 550, inside the 480–1350 band.
- First render: "The First Sale", video `766e3bee33f4cd16d6b51aa1259f28b5`, 62.76 s (about 21 credits).

Prompt:
The same man, same face, silver hair, round tortoiseshell glasses and trimmed white beard. He wears a camel wool overcoat, cream cable-knit turtleneck, charcoal trousers, brown leather loafers and a gold watch. He sits relaxed in a black wrought-iron garden chair on a gravel driveway, one leg crossed, hands resting on his lap, looking into the camera with a warm, natural smile, visible from head to knees. Behind him, a real limestone country house with columns and simple trimmed hedges, and a red two-door sports car with no logos parked side-on on the driveway a few meters behind him. A real editorial photograph shot on a full-frame camera, 50mm lens at f/2.8: soft natural daylight, true-to-life colors, no HDR, no glow, no oversaturation, real textures on stone, gravel and leaves, natural shadows, small imperfections like weathered stone and a few fallen leaves. Background softly out of focus the way a real lens renders it. Photorealistic, vertical.

## Look 4 — same scene, modern car (made, not used yet)
Id `8c694dc02d4b258ef6c44cae6f456c6a`. Same prompt style, with "Keep everything exactly the same … Change only the car: … a modern red mid-engine sports car from the last few years, sharp angular lines, LED headlights, modern alloy wheels, no logos or badges". It is available for a later script.

## Look 5 — estate orangery (15 Dec 2026, "Stop Teaching Saving First")
Id `9e39e81c84fc0ec937a63610dfbba686` ("Grandpa - Estate Orangery (realistic)"), made with `avatarId` = look 3 so the face stays. Navy cashmere shawl-collar cardigan, light-blue oxford shirt, charcoal flannel trousers, brown suede loafers, gold watch; cognac leather armchair in a glass-and-white-iron orangery with lemon trees, a limestone manor beyond and a coin jar on the side table. Checked at full resolution, and no AI tells were found.
- Framing: full body seated, face about rows 360–660, crossed legs and trousers from about 1100. `CAPY=1300` (over the trousers), `CARDY=290`.
- Render: `452106eee4f9ef7b02e315cdbe5e8f1c`, 72.1 s, Hershel eleven_v4, motionPrompt "stays seated in the leather armchair with legs crossed, hands resting on his knee, only an occasional small open-hand gesture".
- Prompt: "The same man, same face, silver hair, tortoiseshell glasses and white beard. New outfit: navy cashmere shawl-collar cardigan over a light-blue oxford shirt, dark charcoal flannel trousers, brown suede loafers, gold watch. He sits relaxed in a cognac leather armchair, one leg crossed, hands on his lap, warm natural smile at the camera, visible head to knees. Inside the grand glass-and-white-iron orangery of a wealthy English country estate: tall arched glass panes, stone-flagged floor, potted lemon trees and palms, an antique side table beside him with a glass jar of coins. Through the glass, manicured lawns and a limestone manor house. Real editorial photo, full-frame camera, 50mm at f/2.8: soft natural daylight, true-to-life colors, no HDR, no glow, no oversaturation, real textures, natural shadows, small imperfections. Background softly out of focus like a real lens. Photorealistic, vertical."

### Look 5b — the same orangery, standing (start frame for the walk-in open)
Id `ccd8bac6a18a98b0ed259d4e1622fdd7` (1 credit). Prompt: "Exactly the same man, outfit and orangery as the reference … Same camera position and framing, same cognac leather armchair and antique side table … The only change: the armchair is empty, and he is standing a few steps behind and to the side of it, mid-stride, walking calmly toward the chair …". Checked: same face, glasses, cardigan, watch and loafers, and the chair is empty. See `reference/walk-in.md`.
