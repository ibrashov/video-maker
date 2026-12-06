# MILESTONE 1 — 18-POINT VIDEO GENERATION PROMPTS (ENGLISH TECHNICAL PROMPTS)

Все промпты составлены по стандарту **Section 9 (`VIDEO GENERATION STANDARD`)** и **18-пунктовой структуре `ai-video-prompter`** (с привязкой к утверждённым эталонам в `production/05_keyframes/` и `generated/`).

---

## 1. `S01_01` — Command Center Red Alert Establishing (`0:00.0–0:05.0`, 5–8s)
- **Scene / Shot ID:** `SCENE_01` / `S01_01`
- **Target Provider:** Google Flow (`Veo 3.1 - Lite`, `16:9`, `x1`, Start Frame = `LOC_01_command_center_red_alert.png`) или Gemini Web Video
- **Prompt:**
  > Photorealistic IMAX sci-fi blockbuster live-action establishing shot, 16:9 widescreen, 24mm anamorphic cinema lens. Starting from the exact attached keyframe of a sleek dark futuristic corporate Operations Command Center at night, crimson emergency strip lights pulse rhythmically along the ceiling and brushed-steel console edges while abstract red warning waveforms and radar rings animate smoothly across the curved glass wall displays. Smooth, slow, motivated dolly-in camera movement advancing toward the central command console with subtle volumetric red haze and realistic specular floor reflections. Natural dark room acoustics with low server hum and distant muted emergency klaxon pulse. Clean 0.6s head and tail handles. Negative constraints: no people, no readable text or letters, no fast zoom, no camera shake, no cartoon CGI look.

---

## 2. `S01_02` — Holotable Red Data Eruption (`0:05.0–0:10.0`, 5–8s)
- **Scene / Shot ID:** `SCENE_01` / `S01_02`
- **Target Provider:** Google Flow (`Veo 3.1 - Lite`, `16:9`, `x1`, Start Frame = `S01_02_warroom_holotable_keyframe.png`)
- **Prompt:**
  > Photorealistic high-budget sci-fi movie shot, 16:9 widescreen, 35mm anamorphic lens, high-angle lateral tracking camera glide from left to right above the dark smoked-glass holographic war-table from the attached start frame. Translucent crimson-red and amber geometric data cubes, vertical bar charts, and warning rings rise and pulse energetically upward into volumetric red light beams, casting dynamic red reflections across the dark glass Command Center walls. Realistic futuristic glass UI chimes and deep server room ambience. Clean entry and exit handles. Negative constraints: no people, no readable text, no letters or numbers, no abrupt cuts, no jitter.

---

## 3. `S01_03` — Zhasulan (Spider-Man) DND Overwhelm Reaction (`0:10.0–0:15.8`, 6–8s)
- **Scene / Shot ID:** `SCENE_01` / `S01_03`
- **Character ID:** `CHAR_13_SPIDER_MAN` (Жасулан — открытое лицо)
- **References:** `S01_03_spiderman_dnd_chaos_keyframe.png` (+ `REF_zhasulan_orig.png` + `REF_spider_man_master.png` in Ingredients mode)
- **Prompt:**
  > Photorealistic live-action superhero comedy-thriller shot, 16:9 widescreen, 50mm cinema lens at f/2.0. Starting from the exact attached start frame of the young man in the textured crimson and navy-blue Iron-Spider suit with uncovered head, strictly preserving 100% of his exact facial identity, short black faded haircut, brown eyes, and light mustache/stubble without any face morphing. Seated at his futuristic glass workstation bathed in pulsing red emergency light: from 0.5s to 3.2s he reaches hopefully toward the glowing status toggle on the translucent floating glass panel; at 3.2s several new abstract red holographic alert cards pop open in mid-air around him; from 3.3s to 6.5s he freezes, widens his eyes in comedic exasperation, lets out a relatable tired sigh, and lowers his hand slightly while looking at the multiplying red holograms. CHARACTER DOES NOT SPEAK ANY WORDS (purely expressive silent comedic acting). Subtle slow dolly-in camera movement, quiet office server hum and soft holographic pop chimes, natural 5-finger hand anatomy. Negative constraints: no mask, no spoken dialogue, no readable text or numbers, no face drift, no extra fingers.

---

## 4. `S01_06` (Milestone Step 7) — Yusup as Corporate Thanos Reveal (`0:24.0–0:30.0`, 6–8s)
- **Scene / Shot ID:** `SCENE_01` / `S01_06` *(также связующий мастер-план в `SCENE_02`)*
- **Character ID:** `CHAR_03_THANOS` (Юсуп — Повелитель дедлайнов)
- **References:** `S01_06_thanos_throne_keyframe.png` (+ `REF_yusup_orig.jpeg` + `REF_thanos_master.png`)
- **Prompt:**
  > Photorealistic high-budget Marvel-level live-action cinema shot, 16:9 widescreen, 35mm anamorphic lens, dramatic slight low-angle framing. Starting from the exact attached start frame of the man seated on a dark obsidian sci-fi throne inside a moody violet-and-gold villain lair, strictly preserving 100% of his exact real facial structure, thick dark eyebrows, dark eyes, short spiky black hair, natural smooth chin (NO Josh Brolin face, NO alien chin ridges), and muted lavender-purple skin tone wearing engraved antique-gold and slate-blue armor. From 0.0s to 1.0s dark violet atmospheric smoke drifts past the foreground; from 1.0s to 5.5s he slowly raises and clenches his LEFT hand wearing the ornate golden Infinity Gauntlet as all six colorful gemstones (blue, yellow, red, purple, green, orange) flare brighter with cinematic colored light reflections across his armor and face, while a confident, theatrical villainous smirk forms on his lips as he gazes directly into the camera; 5.5s to 7.5s steady commanding hold. Slow controlled dolly-in camera movement, deep low resonant sci-fi room drone and subtle crystalline gemstone hum, CHARACTER DOES NOT SPEAK in this reveal shot. Negative constraints: no helmet, no face morphing, no switching gauntlet to right hand, no readable text, no cartoon look.

---

## 5. `TEST_GULNARA_IM` / `S03_01` (Milestone Step 8) — Gulnara as Iron Man Face-Stability & Dialogue Test (`6.8–10s`)
- **Scene / Shot ID:** `SCENE_03` / `S03_01` *(Тестовый кадр стабильности человеческого лица главной героини)*
- **Character ID:** `CHAR_01_IRON_MAN` (Гульнара — Руководитель ДОП)
- **References:** `TEST_gulnara_iron_man_keyframe.png` (+ `REF_gulnara_orig.png` + `REF_iron_man_master.png`)
- **Prompt (Pool A Gemini Web / Pool B Google Flow):**
  > Photorealistic high-budget live-action corporate superhero blockbuster shot, 16:9 widescreen, 50mm cinema lens at f/2.0, shallow depth of field. Starting from the exact attached keyframe of the executive woman wearing the futuristic burgundy-red and champagne-gold metallic exosuit with a glowing circular blue-white chest arc reactor, strictly preserving 100% of her exact facial identity, natural skin pores, dark brown eyes, small beauty mark on her right cheek, and dark wavy shoulder-length hair (head completely uncovered, no helmet, zero face morphing). Standing inside a sleek dark futuristic digital command center with soft cyan and gold bokeh geometric holographic panels floating behind her. Time-coded action: 0.0–0.7s calm confident executive gaze into camera with natural blink; 0.7–6.2s she speaks clearly and naturally in Russian with warm, composed, slightly ironic leadership charisma and accurate Russian lip-sync: «Если всё сломалось — это не повод паниковать. Это повод открыть ещё одну таблицу.», subtly gesturing gracefully with one armored hand as a clean translucent cyan holographic grid shimmers beside her; 6.2–7.8s warm confident knowing smile and clean tail handle. Smooth subtle camera push-in, warm cinematic key light with cyan rim light, natural room acoustics and soft servo whisper. Negative constraints: no helmet, no face drift, no Hollywood actress substitution, no readable AI letters, no mid-word cutoff.
