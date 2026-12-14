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
