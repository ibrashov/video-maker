# ИНСТРУКЦИЯ ПО ЗАПУСКУ PoC В GOOGLE FLOW (OPERATOR & AGENT RUNBOOK)

Этот документ фиксирует точный пошаговый порядок генерации **5 боевых AI-видеоклипов Proof of Concept Сцены 4** в Google Flow (`https://flow.google.com/`) сразу после входа в аккаунт и утверждения ключевых кадров.

---

## Шаг 1. Вход в Google Flow
1. Откройте вкладку Google Flow в браузере Antigravity (сейчас открыта на странице авторизации `accounts.google.com`).
2. Войдите в свой Google-аккаунт.
3. Сообщите агенту о входе — браузерный агент автоматически:
   - снимет точный остаток кредитов и название вашего тарифа;
   - проверит фактическую стоимость 1 генерации `Veo 3.1 Lite` и наличие 1080p-апскейла;
   - после вашего «Одобрено» по ключевым кадрам сгенерирует 5 клипов PoC Сцены 4 и скачает их в `generated_videos/poc_scene4/`.

---

## Шаг 2. Параметры генерации 5 клипов в Google Flow (если оператор запускает вручную)

Создайте новый проект **`BCC_2026_POC_Scene4`** в Google Flow.  
Для каждого клипа выберите:
- **Режим:** `Frames to Video` (Start Frame)
- **Модель:** `Veo 3.1 Lite`
- **Формат:** `16:9 Landscape`
- **Количество вариантов за запуск:** `1` *(экономия кредитов — при дефекте QA делаем точечную перегенерацию только нужного клипа)*

| Клип | Start Frame (загрузить из папки) | Куда сохранить готовый MP4 | Длительность | Промпт |
| :--- | :--- | :--- | :---: | :--- |
| **`S04_01`** | `generated_images/poc_scene4/S04_01_keyframe.png` | `generated_videos/poc_scene4/S04_01.mp4` | 4–6 с | См. `GENERATION_PROMPTS.md` → PoC Клип 1 |
| **`S04_02`** | `generated_images/poc_scene4/S04_02_keyframe.png` | `generated_videos/poc_scene4/S04_02.mp4` | 4–6 с | См. `GENERATION_PROMPTS.md` → PoC Клип 2 |
| **`S04_03`** | `generated_images/poc_scene4/S04_03_keyframe.png` | `generated_videos/poc_scene4/S04_03.mp4` | 6 с | См. `GENERATION_PROMPTS.md` → PoC Клип 3 |
| **`S04_04`** | `generated_images/poc_scene4/S04_04_keyframe.png` | `generated_videos/poc_scene4/S04_04.mp4` | 6–8 с | См. `GENERATION_PROMPTS.md` → PoC Клип 4 |
| **`S04_05`** | `generated_images/poc_scene4/S04_05_keyframe.png` | `generated_videos/poc_scene4/S04_05.mp4` | 4–6 с | См. `GENERATION_PROMPTS.md` → PoC Клип 5 |

---

## Шаг 3. Автоматическая сборка финального PoC 1080p 24fps

Как только все 5 файлов `S04_01.mp4` – `S04_05.mp4` окажутся в `generated_videos/poc_scene4/`, достаточно выполнить одну команду:

```powershell
python "c:\dev\BCC Corporate Film 2026\editing\assemble_poc_scene4.py"
```

Скрипт автоматически обнаружит боевые видеофайлы Veo 3.1 Lite, применит единую ретро-цветокоррекцию 1960-х, вставит детерминированный экран `S04_01B`, сведёт звук (-14 LUFS), субтитры `poc_scene4.srt` и соберёт **`previews/POC_SCENE4_FINAL_1080P.mp4`**.
