# PROGRESS — ЖУРНАЛ ПРОИЗВОДСТВА ПРОЕКТА (V2.1)

**Фильм:** «Кавказская пленница — Операция: закрытие года» (БЦК — 2026)  
**Последнее обновление:** 24 ноября 2026 (20:00)  
**Текущий статус:** **PRE-PRODUCTION V2.1 ЗАВЕРШЁН — ОЖИДАНИЕ НОВЫХ ФОТО ПЕРСОНАЖЕЙ И ОБНОВЛЁННОГО СЦЕНАРИЯ**  
**Сохранённые квоты и кредиты (на этапе V2.1 потрачено `0`!):**
- **POOL A (`gemini.google.com`):** квота не расходовалась (требует проверки актуального 5-часового/недельного окна перед стартом съёмок).
- **POOL B (`flow.google.com`, Google AI PRO):** **975 / 1 050 кредитов Flow** сохранены в неприкосновенности (75 кр потрачены ранее на утверждённый PoC Сцены 4; сброс лимита 19 дек., 15:04).

---

## Выполненные этапы (зафиксированы и верифицированы)

| Этап | Результат | Ключевые файлы |
| :--- | :--- | :--- |
| **Этап 1: Базовый PoC Сцены 4 (СОХРАНЁН)** | 100% игровой `30.04 с` мастер 1080p/24fps (`75 кр` всего); все исходные клипы в `generated_videos/poc_scene4/` сохранены нетронутыми | [POC_SCENE4_FINAL_1080P.mp4](previews/POC_SCENE4_FINAL_1080P.mp4), [poc_scene4_final.srt](editing/poc_scene4_final.srt) |
| **Этап 2: Полный пайплайн детерминированной графики** | Проверен движок Python Pillow + FFmpeg (9 сцен 1080p, `0 кр`, коммерчески чисто для БЦК) | [render_all_film_graphics.py](graphics/render_all_film_graphics.py) |
| **Этап 3: Внедрение Multi-Provider System V2.1 (8 агентских навыков)** | Созданы и интегрированы все 8 навыков киностудии в `.agents/skills/`, включая 8-й мастер-навык `ai-video-production-manager` | [ai-video-production-manager/SKILL.md](.agents/skills/ai-video-production-manager/SKILL.md) и 7 профильных навыков |
| **Этап 4: Полный пакет документации V2.1 и 26-польный контракт кадра** | Обновлены Playbook (14 уроков + 4 категории знаний), `CREDIT_BUDGET.md` (двухпуловые реестры), `DIRECTOR_BIBLE.md`, `SHOT_LIST.csv` (54 кадра × 38 колонок); созданы правила маршрутизации, сравнения провайдеров, кросс-провайдерного continuity и 18-пунктные шаблоны промптов | [MODEL_ROUTING_RULES.md](MODEL_ROUTING_RULES.md), [GENERATION_PROVIDER_COMPARISON.md](GENERATION_PROVIDER_COMPARISON.md), [CROSS_PROVIDER_CONTINUITY.md](CROSS_PROVIDER_CONTINUITY.md), [VIDEO_PROMPT_TEMPLATE.md](VIDEO_PROMPT_TEMPLATE.md), [SHOT_LIST.csv](SHOT_LIST.csv) |
| **Этап 5: Аудит базового видео и V2.1-ремастер (`0 кр`!)** | Устранены 4 окна мёртвой тишины (`-99 dB` → `0` окон), скачок яркости `Veo → Omni` (`+28.9` → `+4.2`, в **6.9×** ровнее!), разброс насыщенности (`8.5` → `1.1`), тег `smpte170m` → `bt709`, гармонический конфликт финала, восстановлена полуулыбка `S04_04`, мастер сведён в `-14.03 LUFS / -1.75 dBTP` | [POC_SCENE4_V2_REMASTERED_1080P.mp4](previews/POC_SCENE4_V2_REMASTERED_1080P.mp4), [assemble_poc_v2_remaster.py](editing/assemble_poc_v2_remaster.py), [TRANSITION_AUDIT.md](TRANSITION_AUDIT.md), [DIRECTOR_REVIEW.md](DIRECTOR_REVIEW.md) |

---

## Следующий шаг (сразу после получения новых материалов от заказчика)
1. **Верификация живых квот (0 кр):** проверить актуальный баланс Flow (`975 кр`), бесплатность `Nano Banana Pro` (`0 кр`), доступность моделей и окно квот `gemini.google.com`.
2. **Wave 0 (0 кр):** аудит новых фотографий, постера и обновлённого сценария → сверка `Фото ↔ Character ID ↔ Пол ↔ Род глаголов` → обновление `CHARACTER_BIBLE.md`, `SHOT_LIST.csv` и графики `render_all_film_graphics.py`.
3. **Wave 1 (0 кр):** разовая загрузка новых фото в Google Flow → бесплатные Character Sheets (Turnaround + 5 Emotions) и сцеплённые ключевые кадры в `Nano Banana Pro` → утверждение заказчиком ДО траты видеокредитов.
4. **Wave 2–4 (Двухпуловое производство):** диалоговые крупные планы через **Pool A (`Gemini Web`)**, экшн/пейзажи/погони через **Pool B (`Veo 3.1 - Lite` / `Omni 1.2 Flash`)** с сохранением резерва `≥ 250 кр Flow`, кросс-провайдерная Rec.709 нормализация и финальный 5-минутный мастер `-14 LUFS`.
