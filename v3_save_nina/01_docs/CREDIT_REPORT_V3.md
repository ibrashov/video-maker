# CREDIT & QUOTA REPORT V3.0 — «Кавказская пленница: операция “Спасти Нину”»

**Дата обновления:** 26.11.2026  
**Проект Google Flow:** `BCC_2026_SAVE_NINA_V3` (`https://flow.google.com/project/f760d3a4-f463-4c9c-9cf3-971c89237aa1`)

## 1. Баланс пулов генерации

| Пул | Провайдер / Модель | Стартовый баланс | Израсходовано | Остаток | Примечание |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pool B (Images)** | Google Flow — `Nano Banana Pro` (`16:9`, `x1`) | 0 кр/кадр | **0 кр** (9 кадров) | Безлимит (`0 кр`) | 7-персонажный постер + ключи Сцен 1–2 |
| **Pool B (Video)** | Google Flow — `Veo 3.1 - Lite` (`720p`, `8 с`, `x1`) | **1 025 кр** | **10 кр** (`S01_02`) | **~1 015 кр** | `S01_03` остановлен защитой Flow (кредиты не списываются при ошибке) |
| **Pool A (Video)** | Google Gemini Web (`gemini.google.com`) | Не тронут | **0 кр** | 100% свободен | Резерв для диалоговых крупных планов |
| **Local Post** | Python Pillow + FFmpeg 9.0.2 | Бесплатно | **0 кр** | — | Все титры, банковская графика 1080p, музыка и SFX |

## 2. Журнал завершённых и утверждённых генераций

| Ассет | Тип | Провайдер | Стоимость | Статус QC | Файл |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `LOC_01..04` (4 локации) | Image 16:9 | Built-in Image Gen | 0 Flow кр | **APPROVED** | `04_poster_and_locations/LOC_*.jpg` |
| `KF_S01_02, 03, 05` + `POSTER_6CAST` | Image 16:9 | Built-in Image Gen | 0 Flow кр | **APPROVED** | `05_keyframes/KF_S01_*.jpg` |
| `POSTER_V3_7CAST_ART` (7 героев) | Image 16:9 | Flow `Nano Banana Pro` | 0 кр | **APPROVED** | `04_poster_and_locations/POSTER_V3_FINAL_16x9.png` |
| `KF_S01_04, 06, 07` | Image 16:9 | Flow `Nano Banana Pro` | 0 кр | **APPROVED** | `05_keyframes/KF_S01_{04,06,07}*.jpg` |
| `KF_S02_01, 02, 03, 09` | Image 16:9 | Flow `Nano Banana Pro` | 0 кр | **APPROVED** | `05_keyframes/KF_S02_*.jpg` |
| `S01_02` (дорога и авто) | Video `720p 8s` | Flow `Veo 3.1 - Lite` | 10 кр | **APPROVED (0.0–3.25s trim)** | `09_video_approved/S01_02_approved.mp4` |
| `S01_03` (Нина в машине) | Video `720p 8s` | Flow `Veo 3.1 - Lite` | 0 кр (блок) | **AWAITING HUMAN CLICK** | Сработала антибот-проверка Flow |
