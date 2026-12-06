# VIDEO PROMPT TEMPLATE — РЕЖИССЁРСКИЕ ШАБЛОНЫ ПРОМПТОВ ПО МОДЕЛЯМ (V2.1)

**Проект:** «Кавказская пленница — Операция: закрытие года» (БЦК — 2026)  
**Навык-владелец:** `.agents/skills/ai-video-prompter/SKILL.md`  
**Главный принцип:** **Никогда не отправлять один и тот же шаблонный промпт во все модели.** Для `Nano Banana Pro`, `Gemini Web`, `Veo 3.1 - Lite` и `Omni 1.2 Flash` формируются специализированные версии, оптимизированные под их длительность, аудиодвижок и работу с референсами.

---

## 1. Обязательная 18-пунктная структура режиссёрского видеопромпта

Каждый боевой видеопромпт обязан включать (в естественном кинематографическом виде, без канцелярских маркеров внутри текста генератору) все **18 элементов**:

1. **Reference Identities** — жёсткая привязка к фото сотрудника + Character Sheet + Start Keyframe.
2. **Cinematic Visual Style** — 1960s Soviet adventure comedy (Mosfilm / Leonid Gaidai), warm Sovcolor / 35mm Kodak aesthetic.
3. **Scene Location** — геометрия комнаты/гор, направление света, глубина фона, отсутствие читаемого AI-текста на экранах.
4. **Narrative Intention** — эмоциональная/комедийная задача плана.
5. **Initial Character Pose** — точный `entry_state` (совпадающий с `exit_state` предыдущего плана).
6. **Actor Blocking** — физическое перемещение, работа рук, точный цвет/материал реквизита и сторона руки.
7. **Camera Framing** — масштаб плана (`Wide / Medium / MCU / CU / ECU`), фокусное ощущение (`28/35/50/85mm`), направление взгляда (`eyeline`).
8. **Motivated Camera Movement** — плавный `dolly-in`, `tracking pan`, `static tripod with micro breathing` (без случайных зумов).
9. **Time-Coded Physical Action** — покадровое/посекундное распределение действий внутри длительности клипа.
10. **Facial Expressions & Emotional Progression** — переход мимики от точки A к точке B.
11. **Exact Russian Dialogue** — дословный русский текст из утверждённой версии сценария; **строго 1 говорящий в кадре**; **НИКОГДА** не писать чужую/телефонную реплику в промпт слушающего!
12. **Natural Dramatic or Comedic Pauses** — заложенные паузы на вдох, моргание, поднятие брови, «двойной взгляд» (double-take).
13. **Action Completion** — основное действие и последняя фраза **завершаются минимум за 0.8–1.0 с до конца клипа**.
14. **Reaction Beat** — живой отыгрыш после реплики (`0.5–1.0 с`), чтобы шутка «села».
15. **Final Character State** — точный `exit_state` для чистой стыковки со следующим кадром.
16. **Clean Editorial Handles** — `0.5–1.0 с` пригодного футажа в начале (head handle) и в конце (tail handle); **без искусственной заморозки кадра и без авто-фэйда в чёрное**.
17. **Model-Compatible Audio Requirements** — естественная акустика помещения, дыхание, реалистичный фоли; **избегать фраз `"total silence"` / `"no background music"` на коротких крупных планах в Veo/Omni** (урок `S04_05`!).
18. **Explicit Quality Constraints** — 5 естественных пальцев, жёсткая геометрия очков/телефона, натуральная текстура кожи, без морфинга лица, без мультяшности, без обрыва фразы на полуслове, без нечитаемой AI-кириллицы.

---

## 2. Шаблон A — `Nano Banana Pro` (Google Flow, `0 кр`, Keyframes & Continuity Prep)

**Входы (`Ингредиенты`):** `[Оригинальное фото сотрудника]` + `[Turnaround/Expressions Sheet]` + `[Предыдущий утверждённый keyframe сцены]` (или `[Постер]` для 1-го кадра сцены).  
**Настройки:** `16:9`, `x1`, проверить стоимость `0 кр`.

```text
Exact visual continuity from [PREVIOUS_APPROVED_KEYFRAME] in the exact same [SCENE_LOCATION] with [LIGHTING_DIRECTION, e.g., warm golden afternoon window light from camera-left], identical background geometry, and matching warm 1960s Sovcolor color temperature.
[SHOT_SCALE, e.g., Medium close-up 16:9] of the exact same [EMPLOYEE_DESCRIPTION] from [PHOTO_REF] (preserve 100% identical facial bone structure, apparent age, hairstyle, natural skin texture, and exact costume: [LOCKED_COSTUME_DETAILS]).
Starting pose and prop lock: [EXACT_ENTRY_POSE, EXACT_PROP_COLOR_AND_HAND, e.g., holding the exact same matte black Bakelite corded telephone handset at her RIGHT ear with her right hand showing 5 natural fingers, wristwatch on right wrist].
Expression: [STARTING_EXPRESSION]. Eyeline directed [LEFT/RIGHT/AT_CAMERA].
Camera: 50mm cinema lens, f/2.2 shallow depth of field, soft warm background bokeh, monitors/documents softly out of focus with zero readable text.
Photorealistic live-action 1960s Soviet comedy 35mm Kodak film aesthetic matching photo6_POSTER.jpeg, natural skin pores, subtle analog grain. No cartoon, no CGI skin, no text labels, no extra fingers, no watermarks.
```

---

## 3. Шаблон B — Pool A: `Gemini Web` (`~10 сек`, диалоги, крупные планы, комедийная игра)

**Вход:** Утверждённый `Start Keyframe` из `Nano Banana Pro` (при поддержке — также `photo_HERO`).  
**Расчёт времени (10 с):** `0.0–0.8 с` чистый вход (handle) → `0.8–7.8 с` основное действие + русская речь + комедийная пауза → `7.8–9.5 с` отыгрыш/реакция + чистый выход (tail handle).

```text
Live-action 1960s Soviet adventure comedy cinema (Mosfilm / Leonid Gaidai tone), warm 35mm Kodak Sovcolor grading, natural skin texture, subtle analog film grain. Preserve 100% exact facial identity, age, hairstyle, costume ([COSTUME_LOCK]), and lighting direction ([LIGHTING_DIRECTION]) from the uploaded reference frame.
Location & Intention: [SCENE_LOCATION]. Narrative beat: [NARRATIVE_PURPOSE].
Framing & Camera: [SHOT_SCALE, e.g., Close-up 50mm f/2.0], [MOTIVATED_CAMERA_MOVE, e.g., gentle subtle dolly-in], eyeline [DIRECTION].
Time-coded performance (~9–10 seconds, unhurried, with clean opening and closing breathing room):
- 0.0–0.8s (Entry handle): Character starts naturally in [ENTRY_STATE], breathing gently, subtle organic eye movement, no abrupt jump.
- 0.8–3.5s (Setup beat): [PHYSICAL_ACTION_1 + FACIAL_PROGRESSION_1].
- 3.5–7.5s (Dialogue & comedic pause): Speaking in a warm, natural, expressive Russian [FEMALE/MALE] voice with lively everyday Gaidai comedic inflection (not robotic, not gloomy): "[EXACT_RUSSIAN_DIALOGUE_PART_1]" — [NATURAL_PAUSE, e.g., a crisp 0.7s ironic pause with a raised eyebrow] — "[EXACT_RUSSIAN_DIALOGUE_PART_2]". Accurate natural Russian lip-sync.
- 7.5–9.5s (Reaction beat & clean exit handle): Dialogue finishes completely by 7.8s; character holds [REACTION_BEAT, e.g., a wry deadpan half-smile and subtle blink] settling cleanly into [EXIT_STATE] while camera continues gently with live natural motion (no freeze-frame, no fade-out).
Audio: Warm natural room ambience, crisp clear Russian dialogue, realistic subtle foley ([FOLEY_DETAILS]).
Quality constraints: Natural 5-finger hands, rigid unaltered props ([PROP_COLOR_LOCK]), zero face morphing, zero plastic skin, zero unreadable AI text, never cut off speech mid-sentence.
```

---

## 4. Шаблон C — Pool B: `Google Flow — Veo 3.1 - Lite` (`720p`, фиксировано `8 сек.`, `10 кр`, `x1`)

**Вход:** `Кадры` → `Первый` = утверждённый `Start Keyframe` из `Nano Banana Pro` (при необходимости + `Последний` = `End Keyframe`).  
**Расчёт времени (8 с):** `0.0–0.6 с` вход → `0.6–6.5 с` действие / речь (макс. **10–14 русских слов**!) → `6.5–7.9 с` завершённая реакция и чистый хвост.  
**Критическое правило:** Если персонаж слушает по телефону — **НИ ОДНОГО слова реплики собеседника в промпте!**

```text
Warm 1960s Soviet adventure comedy live-action 35mm film aesthetic matching the start frame exactly (same face, hair, costume [COSTUME_LOCK], prop [PROP_COLOR_LOCK], room geometry, and [LIGHTING_DIRECTION]).
Camera: [SHOT_SCALE], [MOTIVATED_CAMERA_MOVE, e.g., smooth backward tracking / gentle dolly-in].
Continuous 8-second action (natural unhurried pacing, completing cleanly before the end):
- 0.0–0.6s: Smooth natural start from [ENTRY_STATE] with live breathing and subtle motion.
- 0.6–6.4s: [MAIN_PHYSICAL_ACTION_AND_BLOCKING]. [IF SPEAKING: Speaking in a lively, warm, natural Russian [FEMALE/MALE] voice with playful comedic timing and crisp lip-sync: "[EXACT_SHORT_RUSSIAN_LINE_UNDER_14_WORDS]".] [IF SILENT LISTENER: Character DOES NOT SPEAK ANY WORDS; pure silent expressive Gaidai comedic reaction with widening eyes, raised eyebrows, and startled inhale.]
- 6.4–7.9s: Main action and speech are completely finished; character holds [REACTION_BEAT] and settles naturally into [EXIT_STATE] with live breathing room for editing (no freeze, no fade-out).
Audio: Authentic lively indoor/outdoor ambience ([AMBIENCE_DETAILS]), natural realistic foley ([FOLEY]), [clear expressive Russian dialogue / silent breathy reaction]. Natural room sound throughout.
Constraints: Strictly preserve identity and 5 natural fingers, rigid props, no face flickering, no unmotivated zoom, no garbled Cyrillic text, no mid-sentence cutoff.
```

---

## 5. Шаблон D — Pool B: `Google Flow — Omni 1.2 Flash` (`720p`, `3–15 сек.`, `x1`)

**Когда применять:** (1) Короткий `5 с` (`15 кр`) экстремально крупный план, если `Veo 3.1 - Lite` даёт сбой аудио; (2) Длинный непрерывный план `9–12 с`, который нельзя разрезать.  
**Специальная поправка V2.1 (по итогам аудита `S04_05_v2`):** явно просить **сдержанную естественную экспозицию и приглушённую плёночную насыщенность** (чтобы снизить разброс `YAVG/SATAVG` относительно Veo) и **не заказывать** противоречивые запреты тишины.

```text
Live-action 1960s Soviet comedy 35mm film close-up/shot matching the start frame's exact identity, costume ([COSTUME_LOCK]), moderate balanced warm exposure (avoid overexposed highlights or oversaturated colors), and natural film contrast.
Camera: [SHOT_SCALE], [MOTIVATED_CAMERA_MOVE].
Timed beat across [DURATION, e.g., 5 seconds / 10 seconds]:
- 0.0–[HEAD]s: Character begins cleanly in [ENTRY_STATE], alive natural blinking and subtle tension/anticipation.
- [HEAD]–[ACTION_END]s: [EMOTIONAL_SHIFT + ACTION]. Speaking crisply in a warm, natural, playfully determined Russian [FEMALE/MALE] voice with accurate lip-sync: "[EXACT_RUSSIAN_DIALOGUE]".
- [ACTION_END]–[TOTAL]s: Speech finishes cleanly; character gives [REACTION_BEAT, e.g., a subtle confident nod / comedic eyebrow lift] and holds alive into [EXIT_STATE] (no freeze, no auto-fade).
Audio: Warm natural room tone, crisp natural Russian voice, subtle authentic foley ([FOLEY_OR_STING_NOTE]).
Constraints: Exact facial identity, natural skin pores, 5 natural fingers if visible, balanced midtone exposure, no cartoon look, no cutoff dialogue.
```

---

## 6. Сравнительный пример адаптации одного кадра (Сцена 4, `S04_04` — снятие очков)

| Аспект | Версия для **Pool A: Gemini Web (`~10 с`)** | Версия для **Pool B: Veo 3.1 Lite (`8 с`, `10 кр`)** | Версия для **Pool B: Omni 1.2 Flash (`8 с`, `24 кр`)** |
| :--- | :--- | :--- | :--- |
| **Зачин (`Head Handle`)** | `0.0–0.8 с`: спокойный вход с рукой на дужке очков | `0.0–0.5 с`: старт строго от `S04_04_start_keyframe.jpg` (рука уже на оправе!) | `0.0–0.6 с`: старт от `S04_04_start_keyframe.jpg` с указанием `moderate exposure` |
| **Тайминг реплики** | `0.8–7.6 с`: неспешное снятие очков + *«Так… [пауза 0.8 с] Год не закроем? [пауза 0.6 с] И в курилку теперь не с кем?»* | `0.5–6.9 с`: компактный ритм, финал *«не с кем?»* строго до `7.0 с` (подтверждено в PoC!) | `0.6–6.8 с`: чёткое произношение + естественная атмосфера офиса |
| **Хвост (`Tail Handle`)** | `7.6–9.5 с`: ироничная полуулыбка + моргание → чистый вход в ECU `S04_05` | `6.9–7.9 с`: ироничная полуулыбка `0.9 с` до конца клипа (не резать раньше `7.75 с`!) | `6.8–7.9 с`: полуулыбка + фиксация взгляда |
| **Специфический запрет** | Явный запрет на обрыв и смену света | Жёсткая геометрия оправы + 5 пальцев; без «тишины» | Явное ограничение пересвета (`balanced midtone exposure`) |
