# -*- coding: utf-8 -*-
import json, subprocess
from pathlib import Path

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"

# 1. Approve clean 0.0-3.2s segment of S01_02 (cuts out 4-5s wall turn artifact at 0 extra credits!)
raw_s01_02 = V3 / "08_video_raw" / "S01_02_raw.mp4"
app_s01_02 = V3 / "09_video_approved" / "S01_02_approved.mp4"
if raw_s01_02.exists():
    subprocess.run([
        "ffmpeg", "-y", "-ss", "0.000", "-t", "3.250", "-i", str(raw_s01_02),
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", "24",
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
        str(app_s01_02)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 2. Write live Credit & Generation Ledger (CREDIT_REPORT_V3.md)
credit_md = """# CREDIT & QUOTA REPORT V3.0 — «Кавказская пленница: операция “Спасти Нину”»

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
"""
(V3 / "01_docs" / "CREDIT_REPORT_V3.md").write_text(credit_md, encoding="utf-8")

# 3. Write clean ready-to-paste operator cheat sheet for Scene 1 remaining + Scene 2 (in case user prefers clicking Submit directly in Flow)
txt = """========================================================================
GOOGLE FLOW (BCC_2026_SAVE_NINA_V3) — ГОТОВАЯ ОЧЕРЕДЬ (x1, Veo 3.1 - Lite)
Настройки: Видео -> Кадры -> Veo 3.1 - Lite -> 720p -> 8 сек. -> 16:9 -> x1
ВАЖНО: Ждать 100% завершения текущего видео перед запуском следующего!
========================================================================

--- СЦЕНА 1 (осталось 5 видео; S01_02 уже готов и утверждён!) ---

[S01_03] Первый кадр: KF_S01_03_nina_car.jpg  ->  Сохранить как: S01_03_raw.mp4
Medium close-up 16:9 1960s comedy 35mm film shot matching start frame (same woman face, red polka-dot headscarf, gingham dress, stationary parked beige car): 0.0-0.6s gentle smile looking at open kraft folder; 0.6-6.3s checks items with pen and looks up cheerfully speaking in a warm lively Russian female voice with crisp lip-sync: "Так… комиссии проверены, карточки и сейфы учтены, АИС ОИП работает! Едем на работу!"; 6.3-7.9s closes folder with bright satisfied smile and natural breathing.

[S01_04] Первый кадр: Woman holding phone in car (KF_S01_04_nina_phone.jpg)  ->  S01_04_raw.mp4
Close-up 16:9 1960s comedy 35mm film shot matching start frame (same woman in stationary beige car holding dark phone to right ear with 5 natural fingers): 0.5-6.5s speaks in a lively playful exasperated Russian female voice with crisp lip-sync: "Да, коллеги, я в пути! Не могу согласовать заявку за рулём и закрыть тикет голосом!"; 6.5-7.9s lowers phone slightly as eyes widen spotting people ahead on the road.

[S01_05] Первый кадр: KF_S01_05_trio_road.jpg  ->  S01_05_raw.mp4
Medium-wide 16:9 1960s comedy 35mm film shot matching start frame (three characters on sunny mountain road): 0.5-6.4s ONLY the center man in fur papakha and striped shirt speaks in a rich theatrical comedic Russian male baritone while gesturing grandly, as the two women on left and right nod eagerly without speaking: "Нина! Нам срочно нужно тебя похитить! Товарищ Сахов влюблён — помоги решить проблемы!"; 6.4-7.9s all three hold an expectant comedic grin.

[S01_06] Первый кадр: Woman standing on mountain overlook (KF_S01_06_nina_road.jpg)  ->  S01_06_raw.mp4
Medium close-up 16:9 1960s comedy 35mm film shot matching start frame (same woman in red polka-dot headscarf standing beside beige vintage car on mountain road): 0.5-5.8s raises eyebrow with fearless ironic disbelief and speaks in a crisp expressive Russian female voice: "У вас что, своих нет? Без меня и так хватает людей!"; 5.8-7.9s holds a poised skeptical half-smile with natural mountain breeze.

[S01_07] Первый кадр: Woman gesturing on mountain road (KF_S01_07_balbes_road.jpg)  ->  S01_07_raw.mp4
Medium close-up 16:9 1960s comedy 35mm film shot matching start frame (same woman in black beret and striped telnyashka holding plain coffee cup on mountain road): 0.5-6.4s gestures expressively with open hand and speaks in a playful lively Russian female comedic voice: "Есть… но они процессы не запускают, а только пьют кофе и болтают целый день!"; 6.4-7.9s gives a sheepish comedic shrug and grin.
"""
(V3 / "02_shotlist" / "FLOW_COPYPASTE_SCENE1.txt").write_text(txt, encoding="utf-8")
print("Approved S01_02_approved.mp4, updated CREDIT_REPORT_V3.md, and wrote FLOW_COPYPASTE_SCENE1.txt!")
