# GENERATION PROMPTS — БИБЛИОТЕКА ПРОМПТОВ ДЛЯ GOOGLE FLOW И NANO BANANA

**Назначение:** Готовые к запуску промпты (Copy-Paste Ready) для оператора или браузерного агента в Google Flow (`https://flow.google.com/`), с точными привязками к референсам и ограничениями.  
**Правило:** Всегда загружайте указанные файлы референсов в слот *Ingredients / Reference Images* или *Start Frame* (Frames-to-Video). Никогда не генерируйте видео персонажей «голым текстом» (pure Text-to-Video) — только от утверждённого ключевого кадра или Character Sheet!

---

## ЧАСТЬ 1. CHARACTER SHEETS (NANO BANANA PRO) — ВСЕ 5 ГЕРОЕВ

### 1.1. `SHURIK` (Приоритет №1 — для PoC Сцены 4)
- **Обязательные референсы:** `references/photo5_SHURIK.jpeg` + `references/photo6_POSTER.jpeg`
- **Промпт A — Turnaround Sheet (Анфас / 3/4 / Профиль / Полный рост):**
  ```text
  Use photo5_SHURIK.jpeg as the exact facial identity reference and photo6_POSTER.jpeg (bottom-right woman) as the exact costume and visual style reference. Create a clean 16:9 photorealistic film production character turnaround sheet on a neutral warm cream-grey studio backdrop with soft 1960s cinema lighting. Preserve the exact Kazakh/Central Asian woman's face, apparent age (early 40s), facial structure, dark eyebrows, warm hazel-brown eyes, small earrings, and tousled golden-brown short wavy hair from photo5_SHURIK.jpeg. Never turn her into a man or alter her facial identity. Costume continuity: large vintage brown horn-rimmed round eyeglasses, cream-red-green tartan plaid collared flannel shirt, warm brown textured wool-tweed vintage jacket, dark 1960s tailored trousers, classic thin black leather-strap wristwatch on right wrist, brown leather shoulder bag strap across left shoulder, vintage brown leather shoes. Four evenly spaced full-clarity panels side by side: (1) Frontal head-and-shoulders portrait, (2) Three-quarter head-and-shoulders portrait, (3) True side profile head-and-shoulders view, (4) Full-body standing reference holding a dark navy hardcover folder. Photorealistic 35mm Kodak 1960s live-action film aesthetic, natural skin texture, subtle analog film grain. No text labels, no watermarks, no cartoons.
  ```
- **Промпт B — Expressions Sheet (5 эмоций: нейтральная, радостная, удивлённая, тревожная, решительная):**
  ```text
  Use photo5_SHURIK.jpeg and SHURIK_turnaround_sheet.png to keep 100% identical facial identity, tousled golden-brown short wavy hair, large brown horn-rimmed eyeglasses, plaid collared shirt, and warm brown wool-tweed jacket. Create a clean 16:9 horizontal 5-panel photorealistic cinematic expression sheet on a neutral warm cream-grey studio backdrop, chest-up framing, matching eye height across all 5 panels left to right: (1) Neutral calm composed expression, (2) Warm happy smiling expression, (3) Surprised expression with raised eyebrows and parted lips, (4) Worried tense expression glancing slightly aside, (5) Fiercely determined intense deadpan expression with her right hand slowly lowering her brown eyeglasses below her eyes. Photorealistic 1960s 35mm live-action film quality, natural skin pores, subtle film grain. No text labels, no frames, no cartoons.
  ```

### 1.2. `NINA` (После утверждения PoC)
- **Обязательные референсы:** `references/photo4_NINA.jpeg` + `references/photo6_POSTER.jpeg`
- **Промпт A — Turnaround Sheet:**
  ```text
  Use photo4_NINA.jpeg as the exact facial identity reference and photo6_POSTER.jpeg (bottom-left woman) as the exact costume and style reference. Create a clean 16:9 photorealistic 4-panel character turnaround sheet on a neutral warm studio backdrop with soft 1960s cinema key lighting. Preserve the exact Kazakh woman's face, warm chestnut-brown short hair with bangs, expressive dark brown eyes with delicate eyeliner, and friendly intelligent expression from photo4_NINA.jpeg. Costume: vibrant terracotta-red headscarf with white polka dots tied neatly under the chin, sleeveless blue-and-white gingham checkered 1960s vintage summer dress, classic 1960s low-heel white/navy shoes. Four evenly spaced panels: (1) Frontal portrait, (2) Three-quarter view, (3) Side profile, (4) Full-body standing view hugging a thick kraft cardboard office folder with black metal binder clip. Photorealistic 35mm 1960s live-action cinema aesthetic, natural skin texture, subtle film grain. No text labels, no cartoons.
  ```
- **Промпт B — Expressions Sheet (5 эмоций):**
  ```text
  Use photo4_NINA.jpeg and NINA_turnaround_sheet.png with 100% locked facial identity, red white-polka-dot headscarf, and blue-and-white gingham dress. Create a 16:9 5-panel chest-up photorealistic expression sheet on neutral warm studio backdrop left to right: (1) Neutral focused professional expression, (2) Joyful radiant smiling expression, (3) Surprised skeptical raised-eyebrow expression, (4) Worried tired sighing expression, (5) Determined proud indignant leader expression. 35mm 1960s cinema quality, natural skin, no text labels.
  ```

### 1.3. `BYVALY` (После утверждения PoC)
- **Обязательные референсы:** `references/photo3_BYVALY.jpeg` + `references/photo6_POSTER.jpeg` (верх центр)
- **Промпт A — Turnaround Sheet:**
  ```text
  Use photo3_BYVALY.jpeg as the exact facial identity reference and photo6_POSTER.jpeg (top-center man) as the exact costume and style reference. Create a clean 16:9 photorealistic 4-panel character turnaround sheet on a neutral warm studio backdrop with soft 1960s cinema lighting. Preserve the exact Kazakh man's face, sturdy broad-shouldered build, thick dark eyebrows, strong jawline with light stubble, and apparent age (mid 30s) from photo3_BYVALY.jpeg. Costume: cylindrical curly brown-grey astrakhan fur papakha hat, vintage beige-olive-brown vertically striped button-up collared shirt, dark retro trousers with leather belt, vintage leather shoes. Four evenly spaced panels: (1) Frontal portrait, (2) Three-quarter view, (3) Side profile, (4) Full-body standing reference with confident hands-on-hips posture. Photorealistic 35mm 1960s Soviet comedy film texture, natural skin, no text labels.
  ```
- **Промпт B — Expressions Sheet (5 эмоций):**
  ```text
  Use photo3_BYVALY.jpeg and BYVALY_turnaround_sheet.png with 100% locked facial identity, brown astrakhan papakha hat, and vertical striped shirt. Create a 16:9 5-panel chest-up expression sheet left to right: (1) Neutral pompous boss expression, (2) Sly triumphant laughing smile, (3) Startled surprised wide-eyed expression, (4) Awkward worried caught-red-handed expression, (5) Determined scheming squinting expression. 35mm 1960s film texture, no text labels.
  ```

### 1.4. `BALBES` (После утверждения PoC — строго женщина из Photo 1!)
- **Обязательные референсы:** `references/photo1_BALBES.jpeg` + `references/photo6_POSTER.jpeg` (верх слева)
- **Промпт A — Turnaround Sheet:**
  ```text
  Use photo1_BALBES.jpeg as the exact facial identity reference and photo6_POSTER.jpeg (top-left woman) as the exact costume and style reference. Create a clean 16:9 photorealistic 4-panel character turnaround sheet on a neutral warm studio backdrop with soft 1960s cinema lighting. Preserve the exact Kazakh woman's face, apparent age (early-mid 40s), round expressive face, warm brown eyes, short dark bobbed hair tucked neatly under beret, and small gold hoop earrings from photo1_BALBES.jpeg. Never turn her into a man. Costume: dark charcoal-black knitted beret, classic black-and-white horizontal striped long-sleeve telnyashka shirt, loose dark vintage 1960s trousers, retro flat shoes. Four evenly spaced panels: (1) Frontal portrait, (2) Three-quarter view, (3) Side profile, (4) Full-body standing view with playful mischievous posture. Photorealistic 35mm 1960s Soviet comedy aesthetic, natural skin texture, no text labels.
  ```
- **Промпт B — Expressions Sheet (5 эмоций):**
  ```text
  Use photo1_BALBES.jpeg and BALBES_turnaround_sheet.png with 100% locked female facial identity, black knitted beret, black-and-white telnyashka, and small gold earrings. Create a 16:9 5-panel chest-up expression sheet left to right: (1) Neutral curious expression, (2) Playful happy mischievous grin, (3) Comic wide-eyed surprised expression, (4) Worried panicked expression, (5) Determined sly scheming expression. 35mm 1960s cinema texture, no text labels.
  ```

### 1.5. `TRUS` (После утверждения PoC)
- **Обязательные референсы:** `references/photo2_TRUS.jpeg` + `references/photo6_POSTER.jpeg` (верх справа)
- **Промпт A — Turnaround Sheet:**
  ```text
  Use photo2_TRUS.jpeg as the exact facial identity reference and photo6_POSTER.jpeg (top-right man) as the exact costume and style reference. Create a clean 16:9 photorealistic 4-panel character turnaround sheet on a neutral warm studio backdrop with soft 1960s cinema lighting. Preserve the exact young Kazakh man's face, apparent age (mid-late 20s), youthful oval face, dark almond eyes, short black hair with faded sides from photo2_TRUS.jpeg. Costume: light beige-grey vintage tweed flat cap, charcoal-grey 1960s suit jacket, light collared dress shirt, dark narrow necktie, matching grey vintage trousers, retro leather shoes. Four evenly spaced panels: (1) Frontal portrait, (2) Three-quarter view, (3) Side profile, (4) Full-body standing reference with slightly hunched nervous posture holding an office folder. Photorealistic 35mm 1960s Soviet comedy texture, natural skin, no text labels.
  ```
- **Промпт B — Expressions Sheet (5 эмоций):**
  ```text
  Use photo2_TRUS.jpeg and TRUS_turnaround_sheet.png with 100% locked facial identity, beige tweed flat cap, grey retro jacket, white shirt and dark tie. Create a 16:9 5-panel chest-up expression sheet left to right: (1) Neutral timid expression, (2) Relieved happy awkward smile, (3) Wide-eyed shocked surprised expression, (4) Comic terrified worried expression, (5) Sneaky determined whispering expression. 35mm 1960s cinema look, no text labels.
  ```

---

## ЧАСТЬ 2. ПРОМПТЫ ДЛЯ ПЕРВОГО РУБЕЖА (PoC СЦЕНЫ 4 — GOOGLE FLOW / VEO 3.1 LITE) — ОБНОВЛЕНО: ЖИВАЯ ОЗВУЧКА И ЮМОР

**Режим в Google Flow:** `Кадры` (Frames to Video — загружаем 16:9 ключевой кадр в слот `Первый`), модель **`Veo 3.1 - Lite`** (`720p`, `8 сек.`, `16:9`, `x1`, **10 кредитов/клип**).  
**Творческая установка заказчика:** Живая, естественная, эмоциональная русская речь с актёрскими интонациями и лёгким гайдаевским комедийным юмором (никакой сухой драмы и роботизированного чтения!).

### PoC Клип 0 (Бесплатный фикс continuity в Flow) — `S04_03_fixed` (`🍌 Nano Banana Pro`, 0 кр)
- **Референсы (`Ингредиенты`):** `photo5_SHURIK.jpeg` + `S04_02_keyframe.png`
- **Промпт:**
  ```text
  Exact visual continuity from S04_02_keyframe.png in the same sunlit modern Bank CenterCredit office with golden afternoon window light from camera-left, blurred shelves, and warm holiday bokeh lights. Tighter cinematic 16:9 close-up of the exact same Kazakh woman SHURIK from photo5_SHURIK.jpeg (tousled golden-brown short wavy hair, large brown horn-rimmed round eyeglasses, cream-red-green plaid collared shirt under warm brown wool-tweed jacket, black-strap wristwatch on right wrist). She is still holding the EXACT same dark corded telephone handset at her RIGHT ear with her right hand (5 natural fingers), leaning back slightly in hilarious wide-eyed Soviet-comedy shock — eyebrows shot high above her glasses, mouth comically parted in stunned humorous disbelief as she hears outrageous news over the line. Authentic 1960s 35mm Kodak film grain, natural skin texture, no text, no cartoon.
  ```

### PoC Клип 1 — `S04_01` (Шурик работает в БЦК, с юмором мечтает о перерыве, смотрит на часы, тянется к телефону)
- **Start Frame (`Первый`):** `S04_01_keyframe.png`
- **Model:** `Veo 3.1 - Lite` (`720p`, `8 сек.`, `16:9`, `x1` — 10 кр)
- **Video Prompt:**
  ```text
  Warm 1960s Soviet comedy live-action cinema aesthetic (inspired by classic Leonid Gaidai comedies) in a sunlit modern Bank CenterCredit office. Smooth gentle dolly-in on the woman SHURIK from the start frame (exact face, tousled golden-brown short hair, brown horn-rimmed glasses, plaid shirt, brown wool jacket). She types briskly on the keyboard finishing a year-end task, lets out a playful, slightly dramatic tired office sigh with a humorous little eye-roll at her thick ledger, then glances eagerly down at her wristwatch; her face brightens with a cheeky, relieved smile ("finally break time!") and she reaches cheerfully over to grab the classic corded desk telephone handset. Natural lively body language, authentic 5-finger hand motion, warm afternoon sunbeams, 35mm analog film grain. Realistic keyboard clicks, playful sigh, office ambience, crisp click of picking up the phone handset. No spoken words, no music.
  ```

### PoC Клип 2 — `S04_02` («Нина? Пойдём в курилку?» — живая, тёплая, игривая интонация)
- **Start Frame (`Первый`):** `S04_02_keyframe.png`
- **Model:** `Veo 3.1 - Lite` (`720p`, `8 сек.`, `16:9`, `x1` — 10 кр)
- **Video Prompt:**
  ```text
  Lively 1960s Soviet comedy medium close-up, warm 35mm film aesthetic. The woman SHURIK from the start frame holds the dark corded telephone handset comfortably to her right ear with a cheerful, conspiratorial friendly smile and speaks in a warm, natural, expressive, lively Russian female voice with playful everyday intonation: "Нина? Пойдём в курилку?" Then she leans back waiting cheerfully, hears only awkward silence on the line, blinks twice in funny confusion, gives the handset a light comedic double-take glance, and tilts her head with a puzzled raised eyebrow. Crisp natural Russian lip synchronization, expressive believable comedic acting, warm golden sunlit office bokeh. Clean lively Russian dialogue and quiet phone-line hum only, no background music.
  ```

### PoC Клип 3 — `S04_03` (Комедийный шок от злодейского голоса Бывалого из трубки!)
- **Start Frame (`Первый`):** `S04_03_fixed_keyframe.png` *(трубка у правого уха — 100% continuity с S04_02!)*
- **Model:** `Veo 3.1 - Lite` (`720p`, `8 сек.`, `16:9`, `x1` — 10 кр)
- **Video Prompt:**
  ```text
  Tight 1960s Soviet comedy close-up with a slow playful push-in, warm 35mm film grain. The woman SHURIK from the start frame holds the dark corded telephone handset at her right ear while a loud, booming, hilariously theatrical smug Russian male villain voice crackles brightly out of the telephone earpiece with distinct tinny telephone sound: "Нина теперь у нас! В другом банке! А вы год не закроете!" As she listens, SHURIK flinches slightly from the loud voice, pulls the receiver half an inch away from her ear in hilarious wide-eyed comedic disbelief, her eyebrows shooting up high behind her brown glasses and jaw dropping slightly with funny indignation. Expressive lively Gaidai-style comedic facial acting, natural blinking, golden afternoon rim light. Clean telephone-filtered Russian male speech from the handset and subtle comedic gasp from Shurik, no background music.
  ```

### PoC Клип 4 — `S04_04` (Шурик с ироничным пафосом медленно снимает очки: «Так… Год не закроем? И в курилку теперь не с кем?»)
- **Start Frame (`Первый`):** `S04_04_keyframe.png`
- **Model:** `Veo 3.1 - Lite` (`720p`, `8 сек.`, `16:9`, `x1` — 10 кр)
- **Video Prompt:**
  ```text
  Playful 1960s Soviet adventure-comedy parody close-up with a smooth dramatic dolly-in, warm 35mm Kodak film look. Starting with SHURIK holding her rigid brown horn-rimmed eyeglasses cleanly lowered in her right hand (keeping the glasses rigid and intact, 5 natural fingers), she gives a wry, mock-serious ironic arch of her eyebrow and speaks in the exact same warm, lively, expressive Russian female voice as before — with witty deadpan comedic timing, playful disbelief, and a humorous incredulous upward inflection on the word "курилку": "Так… Год не закроем? И в курилку теперь не с кем?" Natural expressive Russian lip synchronization, charming witty comedic delivery (playful parody, NOT gloomy thriller), warm sunlit office bokeh with twinkling holiday lights. Clean lively Russian dialogue only, no music.
  ```

### PoC Клип 5 — `S04_05` (Комедийно-драматическая пауза 2 сек → «Это уже личное!»)
- **Start Frame (`Первый`):** `S04_05_keyframe.png`
- **Model:** `Veo 3.1 - Lite` (`720p`, `8 сек.`, `16:9`, `x1` — 10 кр)
- **Video Prompt:**
  ```text
  Iconic 1960s Soviet comedy parody of a heroic cinema close-up, slow dramatic push-in, warm 35mm film grain. The woman SHURIK from the start frame (without glasses on her face, sunlit tousled golden-brown short hair, plaid shirt collar, brown tweed jacket) holds a funny, mock-dramatic 2-second silent pause — her eyes narrowing slightly with a tiny witty determined twitch of her eyebrow and a purposeful comedic breath — then delivers the line in a crisp, lively, playfully heroic Russian female voice with charming deadpan punch: "Это уже личное!" Followed by a split-second heroic chin lift and sparkling comedic determination in her eyes. Accurate Russian lip-sync, lively human warmth and humor, golden sunlight catchlights. Clean dialogue audio only, no background music (heroic brass fanfare added in post-production).
  ```

---

## ЧАСТЬ 3. ПОЛНЫЙ ФИЛЬМ (СЦЕНЫ 1–7)

Полный комплект промптов для всех 45 видеоклипов и 9 детерминированных графических кадров полностью синхронизирован в файле [STORYBOARD.md](STORYBOARD.md) и в машиночитаемой таблице [SHOT_LIST.csv](SHOT_LIST.csv).
