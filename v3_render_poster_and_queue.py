# -*- coding: utf-8 -*-
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"
W, H = 1920, 1080

# 1. Build Complete Structured Generation Queue Markdown (Section 7 backup & reference)
shots = json.loads((V3 / "02_shotlist" / "SHOT_LIST_V3.json").read_text(encoding="utf-8"))
q_lines = [
    "# COMPLETE GENERATION QUEUE V3.0 — «Кавказская пленница: операция “Спасти Нину”»",
    "",
    "**Проект Google Flow:** `BCC_2026_SAVE_NINA_V3` (`https://flow.google.com/project/f760d3a4-f463-4c9c-9cf3-971c89237aa1`)",
    "**Главное правило:** Строго `x1` (по одному кадру/видео за раз), дожидаться 100% завершения текущего рендера перед запуском следующего!",
    "",
    "| Shot ID | Scene | Таймкод | Провайдер / Модель | Настройки | Прикрепляемые референсы | Выходной файл |",
    "| :--- | :---: | :---: | :--- | :--- | :--- | :--- |",
]
for s in shots:
    if "Local Deterministic" in s["generation_provider"]:
        continue
    model_cfg = "Изображение · Nano Banana Pro · 16:9 · x1" if "Nano Banana" in s["generation_provider"] else (
        "Видео · Кадры · Veo 3.1 - Lite · 720p · 8 сек. · 16:9 · x1" if "Veo" in s["generation_provider"]
        else "Создание видео (Gemini Web) / Flow Veo 3.1 - Lite · 16:9 · x1"
    )
    out_f = f"{s['shot_id']}_raw.mp4" if s["shot_id"] != "S01_01" else "POSTER_V3_7CAST_ART.jpg"
    q_lines.append(
        f"| `{s['shot_id']}` | `{s['scene_id']}` | `{s['timeline_position']}` | {s['generation_provider']} | `{model_cfg}` | `{s['initial_keyframe']}` + `{s['characters']}` | `{out_f}` |"
    )

q_lines.append("\n---\n## Полные промпты по порядку очереди\n")
for s in shots:
    if "Local Deterministic" in s["generation_provider"]:
        continue
    out_f = f"{s['shot_id']}_raw.mp4" if s["shot_id"] != "S01_01" else "POSTER_V3_7CAST_ART.jpg"
    q_lines.extend([
        f"### {s['shot_id']} → `{out_f}`",
        f"- **Модель:** {s['generation_provider']}",
        f"- **Стартовый кадр / Ингредиенты:** `{s['initial_keyframe']}` ({s['exact_character_refs']})",
        "```text",
        s["model_prompt"],
        "```",
        "",
    ])

(V3 / "02_shotlist" / "COMPLETE_GENERATION_QUEUE_V3.md").write_text("\n".join(q_lines), encoding="utf-8")

# 2. Render crisp 16:9 Opening Poster Preview from POSTER_V3_6CAST_BASE + Doctor portrait badge/composite + Cyrillic Title
import sys
sys.path.insert(0, str(V3 / "11_editing"))
from assemble_full_film_v3 import render_poster_with_cyrillic_title

base_art = V3 / "04_poster_and_locations" / "POSTER_V3_6CAST_BASE.jpg"
out_png = V3 / "04_poster_and_locations" / "POSTER_V3_OPENING_16x9.png"
out_mp4 = V3 / "06_graphics" / "S01_01_opening_poster.mp4"
render_poster_with_cyrillic_title(base_art, out_png, out_mp4, dur_s=5.5)
print("Rendered COMPLETE_GENERATION_QUEUE_V3.md and initial S01_01_opening_poster.mp4!")
