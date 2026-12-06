# -*- coding: utf-8 -*-
import shutil, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"
GFX = V3 / "06_graphics"
TMP = V3 / "11_editing" / "tmp_s12"
OUT = V3 / "12_output"
W, H, FPS = 1920, 1080, 24

def fnt(sz): return ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", sz)

# 1. Move OV_S01_nina_checklist to TOP-LEFT (x=48..575, y=48..365) — 100% clear of Nina's face & headscarf!
chk = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(chk)
cd.rounded_rectangle([48, 48, 575, 368], radius=18, fill=(20, 40, 38, 224), outline=(244, 206, 104, 255), width=4)
cd.text((76, 68), "ЧЕК-ЛИСТ НИНЫ (БЦК):", font=fnt(24), fill=(255, 224, 122, 255))
for i, item in enumerate(["Комиссии — проверены", "Карточки клиентов — ОК", "Сейфы и тарифы — учтены", "АИС ОИП — работает!"]):
    yy = 118 + i * 58
    cd.line([(80, yy + 14), (91, yy + 25), (108, yy + 5)], fill=(112, 248, 168, 255), width=5)
    cd.text((124, yy), item, font=fnt(23), fill=(246, 250, 246, 255))
chk.save(GFX / "OV_S01_nina_checklist.png")

# 2. Move ALL 4 office alerts cleanly to TOP-RIGHT above monitor & tree (x=1220..1865, y=42..345) — 100% clear of Doctor & Shurik!
off = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(off)
badges = [
    (42, "СРОЧНО! ПЛАТЕЖИ И ПЕРЕВОДЫ", (198, 32, 30, 232)),
    (118, "ПОВТОРНО: ПРОСИМ УСКОРИТЬ!", (212, 118, 22, 232)),
    (194, "ГДЕ СТАТУС? ЦИФРОВОЙ ТЕНГЕ", (24, 78, 148, 232)),
    (270, "ВСЁ ЗАВИСЛО, ВСЁ ЗАСТРЯЛО!", (176, 28, 56, 232)),
]
for by, btxt, bcol in badges:
    bb = od.textbbox((0, 0), btxt, font=fnt(24))
    bw = (bb[2] - bb[0]) + 44
    bx = W - 52 - bw
    od.rounded_rectangle([bx, by, bx + bw, by + 60], radius=14, fill=bcol, outline=(255, 242, 190, 255), width=3)
    od.text((bx + 22, by + 14), btxt, font=fnt(24), fill=(255, 255, 255, 255))
off.save(GFX / "OV_S02_office_alerts.png")

# Re-render ONLY seg_S01_03.mp4 and seg_S02_01.mp4 using exact helper from assemble_scenes_1_2_master!
import sys
sys.path.insert(0, str(V3 / "11_editing"))
import assemble_scenes_1_2_master as m

m.prep_live("S01_03", 0.00, 7.50, TMP / "seg_S01_03.mp4", TMP / "aud_S01_03.wav",
            overlay_png=GFX / "OV_S01_nina_checklist.png", ov_start=1.0, ov_end=5.8)
m.prep_live("S02_01", 0.30, 8.50, TMP / "seg_S02_01.mp4", TMP / "aud_S02_01.wav",
            overlay_png=GFX / "OV_S02_office_alerts.png", ov_start=3.2, ov_end=7.8)

# Re-concat video & remux with already mastered -14 LUFS audio & SRT!
m.run([
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "vlist.txt"),
    "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    str(TMP / "master_v.mp4")
])
out_mp4 = OUT / "BCC_2026_SCENES_1_2_MASTER_1080P.mp4"
srt_path = OUT / "BCC_2026_SCENES_1_2_MASTER.srt"
m.run([
    "ffmpeg", "-y",
    "-i", str(TMP / "master_v.mp4"),
    "-i", str(TMP / "final_audio.wav"),
    "-i", str(srt_path),
    "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
    "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
    "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", "-r", str(FPS),
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
    "-c:s", "mov_text", "-metadata:s:s:0", "language=rus",
    "-movflags", "+faststart",
    str(out_mp4)
])
shutil.copy2(out_mp4, ROOT / "output" / out_mp4.name)

# Re-extract the 2 fixed QC frames
qc = TMP / "qc_frames"
m.run(["ffmpeg", "-y", "-ss", "11.5", "-i", str(out_mp4), "-frames:v", "1", str(qc / "qc_01_nina_checklist_fixed.jpg")])
m.run(["ffmpeg", "-y", "-ss", "52.0", "-i", str(out_mp4), "-frames:v", "1", str(qc / "qc_02_office_alerts_fixed.jpg")])
print("Re-rendered fixed overlays & remuxed BCC_2026_SCENES_1_2_MASTER_1080P.mp4 cleanly!")
