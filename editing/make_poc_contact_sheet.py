# -*- coding: utf-8 -*-
"""Generate a studio-grade 16:9 Scene 4 PoC Visual Contact Sheet for quick stakeholder review."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
OUT = ROOT / "previews" / "POC_SCENE4_STORYBOARD_SHEET.png"

FONT_B = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 24)
FONT_R = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 19)
FONT_H = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 34)

PANELS = [
    ("S04_01 (00:00–00:03.5)", "Шурик работает в офисе БЦК, смотрит на часы", ROOT / "generated_images/poc_scene4/S04_01_keyframe.png"),
    ("S04_01B (00:03.5–00:06.0)", "Детерминированный экран: Расчёты, Цифровой тенге", ROOT / "graphics/scene4_shurik_screen.png"),
    ("S04_02 (00:06.0–00:10.0)", "«Нина? Пойдём в курилку?» (Тишина)", ROOT / "generated_images/poc_scene4/S04_02_keyframe.png"),
    ("S04_03 (00:10.0–00:15.0)", "Голос из трубки: «Нина теперь у нас! Год не закроете!»", ROOT / "generated_images/poc_scene4/S04_03_fixed_keyframe.jpg"),
    ("S04_04 (00:15.0–00:21.5)", "Снимает очки: «Так… Год не закроем? И в курилку не с кем?»", ROOT / "generated_images/poc_scene4/S04_04_start_keyframe.jpg"),
    ("S04_05 (00:20.5–00:25.0)", "[Пауза 2 с] «Это уже личное!» → Героическая фанфара", ROOT / "generated_images/poc_scene4/S04_05_keyframe.png"),
]

PW, PH = 600, 338
PAD = 32
CAP_H = 74
COLS, ROWS = 3, 2
W = PAD + COLS * (PW + PAD)
H = 120 + ROWS * (PH + CAP_H + PAD)

canvas = Image.new("RGB", (W, H), (24, 28, 30))
draw = ImageDraw.Draw(canvas)
draw.text((PAD, 28), "BCC CORPORATE FILM 2026 — SCENE 4 PROOF OF CONCEPT (STORYBOARD CONTACT SHEET)", font=FONT_H, fill=(248, 232, 184))
draw.text((PAD, 74), "Кадры подготовлены для Veo 3.1 Lite (Frames-to-Video) в Google Flow  •  Эталон лица: photo5_SHURIK.jpeg", font=FONT_R, fill=(184, 200, 196))

for idx, (title, desc, img_path) in enumerate(PANELS):
    c = idx % COLS
    r = idx // COLS
    x = PAD + c * (PW + PAD)
    y = 120 + r * (PH + CAP_H + PAD)
    im = Image.open(img_path).convert("RGB").resize((PW, PH), Image.Resampling.LANCZOS)
    canvas.paste(im, (x, y))
    draw.rectangle([x, y, x + PW, y + PH], outline=(214, 186, 128), width=2)
    draw.text((x, y + PH + 8), title, font=FONT_B, fill=(252, 224, 140))
    draw.text((x, y + PH + 38), desc, font=FONT_R, fill=(224, 232, 228))

canvas.save(OUT)
print(f"Saved contact sheet: {OUT} ({W}x{H})")
