# -*- coding: utf-8 -*-
import math
import shutil
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.io import wavfile

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
PROD = ROOT / "production"
ART = Path(r"C:\Users\Ануар\.gemini\antigravity\brain\554fb917-267a-4e3e-bc92-2cc493dd8fe5")
UPLOADS = ART / "browser_sandbox" / "uploads"
UPLOADS.mkdir(parents=True, exist_ok=True)
FLOW_BATCH = PROD / "05_keyframes" / "UPLOAD_TO_FLOW_BATCH_01"
FLOW_BATCH.mkdir(parents=True, exist_ok=True)

W, H, FPS = 1920, 1080, 24
SR = 48000

# 1. Convert & stage all 5 generated 16:9 keyframes to 1920x1080 PNG in production/ + browser_sandbox/uploads/
KEYFRAME_MAP = [
    (ART / "loc_01_command_center_red_alert_1795631551776.jpg", PROD / "04_locations" / "LOC_01_command_center_red_alert.png"),
    (ART / "s01_02_warroom_holotable_keyframe_1795631718261.jpg", PROD / "05_keyframes" / "S01_02_warroom_holotable_keyframe.png"),
    (ART / "s01_03_spiderman_dnd_chaos_keyframe_v2_1795631777533.jpg", PROD / "05_keyframes" / "S01_03_spiderman_dnd_chaos_keyframe.png"),
    (ART / "s01_06_thanos_throne_keyframe_1795631608527.jpg", PROD / "05_keyframes" / "S01_06_thanos_throne_keyframe.png"),
    (ART / "test_gulnara_iron_man_keyframe_1795631581445.jpg", PROD / "05_keyframes" / "TEST_gulnara_iron_man_keyframe.png"),
]

for src, dst in KEYFRAME_MAP:
    with Image.open(src) as im:
        im_1080 = im.convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
        im_1080.save(dst)
        im_1080.save(UPLOADS / dst.name)
        im_1080.save(FLOW_BATCH / dst.name)
        print(f"Staged 1920x1080 keyframe: {dst.relative_to(ROOT)}")

# Also stage core employee face/master references for Milestone 1 shots
CORE_REFS = [
    (ROOT / "characters" / "yusup(thanos)" / "thanos.jpeg", "REF_yusup_orig.jpeg"),
    (ROOT / "generated" / "thanos" / "master_v01.png", "REF_thanos_master.png"),
    (ROOT / "characters" / "gulnara(iron_man)" / "iron_man.png", "REF_gulnara_orig.png"),
    (ROOT / "generated" / "iron_man" / "master_v01.png", "REF_iron_man_master.png"),
    (ROOT / "characters" / "zhasulan(spider_man)" / "spider_man.png", "REF_zhasulan_orig.png"),
    (ROOT / "generated" / "spider_man" / "master_v01.png", "REF_spider_man_master.png"),
]
for s, name in CORE_REFS:
    shutil.copy2(s, UPLOADS / name)
    shutil.copy2(s, FLOW_BATCH / name)

# Copy storyboard & shotlist into 02_storyboard and 03_shotlist for clean organization
shutil.copy2(PROD / "DIRECTOR_SHOTLIST.md", PROD / "02_storyboard" / "DIRECTOR_STORYBOARD.md")
shutil.copy2(PROD / "DIRECTOR_SHOTLIST.md", PROD / "03_shotlist" / "DIRECTOR_SHOTLIST.md")

# 2. Build Cinema-Grade 1080p 24fps Scene 01 VFX Sequences & RGBA HUD Overlays
def fnt(name: str, size: int):
    paths = {
        "bold": r"C:\Windows\Fonts\segoeuib.ttf",
        "reg": r"C:\Windows\Fonts\segoeui.ttf",
        "impact": r"C:\Windows\Fonts\impact.ttf",
        "mono": r"C:\Windows\Fonts\consolab.ttf",
    }
    return ImageFont.truetype(paths[name], size)

def encode_mp4(frames, out_path: Path):
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.1",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-crf", "16", "-preset", "medium", str(out_path)
    ]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for fr in frames:
        p.stdin.write(fr.tobytes())
    _, err = p.communicate()
    if p.returncode != 0:
        raise RuntimeError(f"FFmpeg encode failed: {err.decode(errors='ignore')}")

def draw_alert_card(card_w, card_h, badge_txt, main_txt, sub_txt, accent=(235, 42, 48)):
    im = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # Soft outer glow
    glow = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([10, 10, card_w - 10, card_h - 10], radius=18, outline=(*accent, 190), width=6)
    glow = glow.filter(ImageFilter.GaussianBlur(8))
    im = Image.alpha_composite(im, glow)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([14, 14, card_w - 14, card_h - 14], radius=16, fill=(18, 12, 20, 226), outline=(*accent, 245), width=3)
    f_badge = fnt("bold", 21)
    bb_b = d.textbbox((0, 0), badge_txt, font=f_badge)
    pill_w = (bb_b[2] - bb_b[0]) + 32
    d.rounded_rectangle([28, 26, 28 + pill_w, 62], radius=8, fill=(*accent, 245))
    d.text((44, 30), badge_txt, font=f_badge, fill=(255, 250, 245, 255))
    d.text((30, 74), main_txt, font=fnt("bold", 33), fill=(255, 255, 255, 255))
    d.text((30, 122), sub_txt, font=fnt("mono", 19), fill=(255, 182, 186, 230))
    return im

# Save reusable RGBA overlays for live AI shots S01_01, S01_02, S01_03
ov1 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
c_srochno = draw_alert_card(560, 168, "КРИТИЧНЫЙ АЛЕРТ", "СРОЧНО!", "SLA: 00:04:59  •  ЦОС БЦК")
ov1.alpha_composite(c_srochno, (1240, 86))
ov1.save(PROD / "11_vfx" / "S01_01_overlay_srochno.png")

ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ov2.alpha_composite(draw_alert_card(580, 168, "ИНЦИДЕНТ #4092", "НЕ РАБОТАЕТ!", "Шлюз отчётности перегружен"), (110, 110))
ov2.alpha_composite(draw_alert_card(620, 168, "ВХОДЯЩИЙ ЗАПРОС", "ПРОСИМ ДО КОНЦА ГОДА", "Приоритет: МАКСИМАЛЬНЫЙ", (245, 142, 32)), (1180, 740))
ov2.save(PROD / "11_vfx" / "S01_02_overlay_alerts.png")

ov3 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
# Status pill "Не беспокоить" blocked + "А МОЖНО ЕЩЁ?"
d3 = ImageDraw.Draw(ov3)
d3.rounded_rectangle([1260, 110, 1820, 205], radius=44, fill=(24, 28, 38, 225), outline=(255, 90, 90, 240), width=3)
d3.ellipse([1282, 132, 1332, 182], fill=(235, 45, 45, 255))
d3.line([(1294, 157), (1320, 157)], fill=(255, 255, 255, 255), width=6)
d3.text((1350, 135), "Статус: «Не беспокоить»", font=fnt("bold", 30), fill=(245, 248, 255, 255))
ov3.alpha_composite(draw_alert_card(540, 162, "ЧАТ ПАРТНЁРОВ • 17:59", "А МОЖНО ЕЩЁ?!", "+48 новых сообщений в очереди"), (76, 760))
ov3.alpha_composite(draw_alert_card(560, 162, "ДЕДЛАЙН ГОДА", "ПРОСИМ ДО КОНЦА ГОДА!", "Без ТЗ • Срок: СЕГОДНЯ"), (1280, 790))
ov3.save(PROD / "11_vfx" / "S01_03_overlay_dnd_chaos.png")

# 2A. Render S01_04_chaos_alert_storm_1080p.mp4 (4.4s = 106 frames): Multi-layer 3D holographic storm
bg_base = Image.open(PROD / "05_keyframes" / "S01_02_warroom_holotable_keyframe.png").convert("RGB")
POPUPS_SPEC = [
    (0.05, 70, 56, "АЛЕРТ ЦОС", "СРОЧНО!", "Приоритет P0 • Требуется реакция", (235, 38, 45)),
    (0.28, 1220, 64, "СИСТЕМНЫЙ МОНИТОР", "НЕ РАБОТАЕТ!", "Ошибка сверки в 17 потоках", (240, 58, 42)),
    (0.55, 96, 292, "ЗАЯВКА ПАРТНЁРА", "ПРОСИМ ДО КОНЦА ГОДА", "Согласовать все 14 приложений", (245, 130, 35)),
    (0.85, 1200, 306, "ВХОДЯЩИЙ ТИКЕТ", "А МОЖНО ЕЩЁ?", "И ещё одну маленькую доработку...", (235, 38, 45)),
    (1.15, 76, 536, "КРИТИЧНЫЙ ДЕДЛАЙН", "БЕЗ ОПИСАНИЯ!", "Исполнитель не назначен • Срок: СЕЙЧАС", (215, 35, 95)),
    (1.48, 1210, 548, "ОЧЕРЕДЬ ЗАДАЧ", "ОТКРЫТЫЕ ЗАДАЧИ: 847 ↑", "Нагрузка на дирекции: 198%", (245, 50, 50)),
    (1.82, 140, 790, "СЛУЖЕБНАЯ ЗАПИСКА", "НУЖНО ЕЩЁ ВЧЕРА!", "Копия: Все руководители", (245, 115, 30)),
    (2.20, 650, 410, "КРАСНЫЙ КОД 2026", "ПЕРЕГРУЗКА КОНТУРА!", "Приближается главное испытание...", (255, 30, 40)),
]
pre_cards = [(t0, x, y, draw_alert_card(610, 170, b, m, s, col)) for (t0, x, y, b, m, s, col) in POPUPS_SPEC]

s01_04_frames = []
rng = np.random.default_rng(202611)
for fi in range(106):
    t = fi / FPS
    # Dynamic camera push + subtle seismic shake building toward 4.4s
    zoom = 1.0 + 0.14 * (t / 4.4) ** 1.4
    shake_amp = 2.0 + 10.0 * max(0.0, (t - 2.2) / 2.2) ** 2
    sx = int(rng.uniform(-shake_amp, shake_amp))
    sy = int(rng.uniform(-shake_amp, shake_amp))
    cw, ch = int(W / zoom), int(H / zoom)
    cx0 = max(0, min(W - cw, (W - cw) // 2 + sx))
    cy0 = max(0, min(H - ch, (H - ch) // 2 + sy))
    frame = bg_base.crop((cx0, cy0, cx0 + cw, cy0 + ch)).resize((W, H), Image.Resampling.BILINEAR)
    # Darken slightly & pulse red emergency strobe
    pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 2.2 * t)
    arr = np.array(frame, dtype=np.float32) * 0.55
    arr[:, :, 0] = np.clip(arr[:, :, 0] + 38.0 * pulse, 0, 255)
    canvas = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

    # Falling report numbers column rain in background
    d_rain = ImageDraw.Draw(canvas)
    for col_i in range(12):
        rx = 90 + col_i * 155
        ry = int((t * (260 + (col_i % 4) * 70) + col_i * 130) % (H + 200)) - 140
        val = f"-{(col_i*17 + fi*3) % 99}.{ (fi*7)%99 :02d}%"
        d_rain.text((rx, ry), val, font=fnt("mono", 22), fill=(255, 70, 75, 110))

    # Pop-in cards with scale spring
    for t0, x, y, card in pre_cards:
        if t >= t0:
            dt = t - t0
            sc = min(1.0, 0.72 + dt * 2.6) if dt < 0.12 else 1.0 + 0.015 * math.sin(6 * dt)
            nw, nh = int(card.width * sc), int(card.height * sc)
            c_scaled = card.resize((nw, nh), Image.Resampling.BILINEAR)
            canvas.alpha_composite(c_scaled, (x + sx // 2, y + sy // 2))

    # Final 0.35s crimson-violet flash into Title Slam
    if t > 4.05:
        fl = min(1.0, (t - 4.05) / 0.35)
        out_arr = np.array(canvas.convert("RGB"), dtype=np.float32)
        flash_col = np.array([220, 45, 70], dtype=np.float32)
        out_arr = np.clip(out_arr * (1.0 - 0.85 * fl) + flash_col * (0.85 * fl), 0, 255)
        s01_04_frames.append(Image.fromarray(out_arr.astype(np.uint8), "RGB"))
    else:
        s01_04_frames.append(canvas.convert("RGB"))

encode_mp4(s01_04_frames, PROD / "11_vfx" / "S01_04_chaos_alert_storm_1080p.mp4")
s01_04_frames[75].save(PROD / "11_vfx" / "S01_04_preview_frame.png")
print("Rendered S01_04_chaos_alert_storm_1080p.mp4")

# 2B. Render S01_05_zakrytie_goda_title_slam_1080p.mp4 (3.8s = 91 frames): Epic Marvel Metallic Title Slam
s01_05_frames = []
yy, xx = np.mgrid[0:H, 0:W]
rad = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)

# Pre-build metallic brushed gold/crimson typography plate
txt_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
td = ImageDraw.Draw(txt_layer)
main_title = "ЗАКРЫТИЕ ГОДА"
sub_top = "БАНК ЦЕНТРКРЕДИТ  •  ЦОС 2026"
f_main = fnt("impact", 168)
f_top = fnt("bold", 30)
bb = td.textbbox((0, 0), main_title, font=f_main)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
tx, ty = (W - tw) // 2, (H - th) // 2 - 20

# Deep 3D bevel extrusion
for depth in range(14, 0, -1):
    c_val = 30 + depth * 4
    td.text((tx + depth // 2, ty + depth), main_title, font=f_main, fill=(c_val + 40, c_val, c_val + 20, 255))
# Metallic gradient mask fill
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).text((tx, ty), main_title, font=f_main, fill=255)
grad = np.zeros((H, W, 4), dtype=np.uint8)
for row in range(H):
    frac = np.clip((row - ty) / max(1, th), 0.0, 1.0)
    # Brushed champagne-gold top -> fiery amber middle -> deep crimson-gold bottom
    if frac < 0.48:
        k = frac / 0.48
        r_c = int(255)
        g_c = int(246 * (1 - k) + 195 * k)
        b_c = int(210 * (1 - k) + 95 * k)
    else:
        k = (frac - 0.48) / 0.52
        r_c = int(245 * (1 - k) + 198 * k)
        g_c = int(170 * (1 - k) + 72 * k)
        b_c = int(75 * (1 - k) + 48 * k)
    grad[row, :, 0] = r_c
    grad[row, :, 1] = g_c
    grad[row, :, 2] = b_c
grad[:, :, 3] = np.array(mask)
metal_face = Image.fromarray(grad, "RGBA")
glow_title = metal_face.filter(ImageFilter.GaussianBlur(16))
txt_layer = Image.alpha_composite(glow_title, txt_layer)
txt_layer = Image.alpha_composite(txt_layer, metal_face)
td2 = ImageDraw.Draw(txt_layer)
bb_t = td2.textbbox((0, 0), sub_top, font=f_top)
td2.text(((W - (bb_t[2] - bb_t[0])) // 2, ty - 56), sub_top, font=f_top, fill=(225, 198, 240, 230))
td2.line([(tx + 60, ty + th + 38), (tx + tw - 60, ty + th + 38)], fill=(235, 85, 65, 210), width=4)

embers = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(40, 140), rng.uniform(2, 6)) for _ in range(90)]

for fi in range(91):
    t = fi / FPS
    # Slam happens at t = 0.16s!
    bg = np.zeros((H, W, 3), dtype=np.float32)
    shock = math.exp(-5.0 * abs(t - 0.18)) if t >= 0.12 else 0.0
    bg[:, :, 0] = np.clip(28.0 * (1.2 - rad) + 95.0 * shock * (1.1 - rad), 0, 255)
    bg[:, :, 1] = np.clip(10.0 * (1.2 - rad) + 22.0 * shock, 0, 255)
    bg[:, :, 2] = np.clip(42.0 * (1.2 - rad) + 85.0 * shock * (1.0 - rad), 0, 255)
    im = Image.fromarray(bg.astype(np.uint8), "RGB").convert("RGBA")

    # Shockwave ring expanding from center after slam
    if 0.16 <= t <= 1.35:
        ring_r = int((t - 0.16) * 1150)
        ring_alpha = int(max(0, 190 * (1.0 - (t - 0.16) / 1.19)))
        ring_im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ring_im).ellipse(
            [W // 2 - ring_r, H // 2 - int(ring_r * 0.45), W // 2 + ring_r, H // 2 + int(ring_r * 0.45)],
            outline=(255, 165, 95, ring_alpha), width=10
        )
        im = Image.alpha_composite(im, ring_im.filter(ImageFilter.GaussianBlur(6)))

    # Scale slam: from 2.1x down to 1.0x in 4 frames, then slow menacing drift 1.00 -> 1.04
    if t < 0.16:
        sc = 2.1 - (t / 0.16) * 1.1
    else:
        sc = 1.0 + 0.04 * ((t - 0.16) / 3.64)
    shake_x = int(rng.uniform(-14, 14) * math.exp(-12 * (t - 0.16))) if t >= 0.16 else 0
    shake_y = int(rng.uniform(-10, 10) * math.exp(-12 * (t - 0.16))) if t >= 0.16 else 0

    nw, nh = int(W * sc), int(H * sc)
    tl_scaled = txt_layer.resize((nw, nh), Image.Resampling.BICUBIC)
    ox, oy = (W - nw) // 2 + shake_x, (H - nh) // 2 + shake_y
    temp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    temp.paste(tl_scaled, (ox, oy))
    im = Image.alpha_composite(im, temp)

    # Rising glowing embers
    ed = ImageDraw.Draw(im)
    for ex, ey, spd, er in embers:
        cy = (ey - t * spd) % H
        cx = (ex + 25 * math.sin(t * 1.5 + ey * 0.01)) % W
        ed.ellipse([cx - er, cy - er, cx + er, cy + er], fill=(255, 145, 70, 165))

    # Fade into dark violet smoke in last 0.45s to bridge into Thanos reveal S01_06!
    rgb = np.array(im.convert("RGB"), dtype=np.float32)
    if t > 3.35:
        k = (t - 3.35) / 0.45
        smoke_violet = np.array([22, 12, 34], dtype=np.float32)
        rgb = rgb * (1.0 - k) + smoke_violet * k
    s01_05_frames.append(Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB"))

encode_mp4(s01_05_frames, PROD / "11_vfx" / "S01_05_zakrytie_goda_title_slam_1080p.mp4")
s01_05_frames[24].save(PROD / "11_vfx" / "S01_05_preview_frame.png")
print("Rendered S01_05_zakrytie_goda_title_slam_1080p.mp4")

# 3. Synthesize 30.0s Original Trailer Score & Multilayer SFX Stems for Scene 01 (48kHz Stereo)
N = 30 * SR
t_arr = np.linspace(0, 30.0, N, endpoint=False)

# Music stem: D-minor dark cinematic trailer pulse + clockwork tension + 20.2s slam braam + 24.0s Thanos brass chord
mx = np.zeros((N, 2), dtype=np.float32)
# Deep sub-bass pulse on D1 (36.71 Hz) & D2 (73.42 Hz)
sub_env = np.clip(t_arr / 1.5, 0, 1) * np.where((t_arr >= 19.6) & (t_arr < 20.35), 0.08, 1.0)
pulse_gate = 0.55 + 0.45 * np.maximum(0, np.sin(2 * np.pi * 1.5 * t_arr))
bass = (0.16 * np.sin(2 * np.pi * 36.71 * t_arr) + 0.11 * np.sin(2 * np.pi * 73.42 * t_arr)) * sub_env * pulse_gate
mx[:, 0] += bass
mx[:, 1] += bass

# Cinematic ticking ostinato (0.5s intervals from 0.5s to 19.5s)
for bt in np.arange(0.5, 19.6, 0.5):
    i0 = int(bt * SR)
    ln = int(0.06 * SR)
    env = np.exp(-np.linspace(0, 18, ln))
    freq = 1320.0 if int(bt * 2) % 2 == 0 else 990.0
    tick = 0.09 * env * np.sin(2 * np.pi * freq * np.linspace(0, 0.06, ln))
    pan = 0.65 if int(bt * 2) % 2 == 0 else 0.35
    mx[i0:i0 + ln, 0] += tick * pan
    mx[i0:i0 + ln, 1] += tick * (1.0 - pan)

# Orchestral tension riser (15.8s -> 20.1s)
r0, r1 = int(15.8 * SR), int(20.1 * SR)
rt = np.linspace(0, 1.0, r1 - r0)
riser_f = 146.83 * (2.0 ** (1.5 * rt ** 1.8))
riser_w = 0.22 * (rt ** 2) * np.sin(2 * np.pi * np.cumsum(riser_f) / SR)
mx[r0:r1, 0] += riser_w
mx[r0:r1, 1] += riser_w

# Massive Title Slam Braam at 20.36s (D1 + A1 + D2 + F2 brass stack)
b0, bl = int(20.36 * SR), int(3.4 * SR)
bt_s = np.linspace(0, 3.4, bl)
braam = np.zeros(bl, dtype=np.float32)
for f_b, amp in [(36.71, 0.34), (73.42, 0.28), (110.0, 0.20), (146.83, 0.18), (174.61, 0.14)]:
    braam += amp * np.tanh(2.2 * np.sin(2 * np.pi * f_b * bt_s))
braam *= np.clip(bt_s / 0.03, 0, 1) * np.exp(-0.68 * bt_s)
mx[b0:b0 + bl, 0] += braam
mx[b0:b0 + bl, 1] += braam

# Menacing Thanos Low Brass Theme at 24.0s -> 30.0s (C#1/D1 dark minor fifths)
th0, thl = int(24.0 * SR), int(6.0 * SR)
tht = np.linspace(0, 6.0, thl)
th_chord = (
    0.26 * np.tanh(1.8 * np.sin(2 * np.pi * 36.71 * tht))
    + 0.22 * np.tanh(1.8 * np.sin(2 * np.pi * 55.00 * tht))
    + 0.16 * np.sin(2 * np.pi * 73.42 * tht)
    + 0.13 * np.sin(2 * np.pi * 87.31 * tht)
) * np.clip(tht / 0.35, 0, 1) * np.exp(-0.18 * tht)
mx[th0:th0 + thl, 0] += th_chord
mx[th0:th0 + thl, 1] += th_chord

# SFX + Room Tone stem: Continuous command center hum + red alert klaxon + UI notification cascade + slam impact + Infinity Stones shimmer
sfx = np.zeros((N, 2), dtype=np.float32)
# Continuous room tone (-36 dBFS low sci-fi server hum)
hum = 0.015 * np.sin(2 * np.pi * 58.0 * t_arr) + 0.006 * rng.normal(0, 1, N)
hum = np.convolve(hum, np.ones(64) / 64.0, mode="same")
sfx[:, 0] += hum
sfx[:, 1] += hum

# Distant red-alert siren sweeps (0.2s -> 9.5s)
for s_t in [0.25, 2.75, 5.25, 7.75]:
    si = int(s_t * SR)
    sl = int(1.6 * SR)
    st = np.linspace(0, 1.6, sl)
    s_freq = 420.0 + 240.0 * np.sin(np.pi * st / 1.6)
    siren = 0.075 * np.sin(2 * np.pi * np.cumsum(s_freq) / SR) * np.sin(np.pi * st / 1.6)
    sfx[si:si + sl, 0] += siren * 0.8
    sfx[si:si + sl, 1] += siren * 1.0

# Cascading Teams/Mail/Alert UI pings (5.0s -> 19.6s, accelerating!)
ping_times = list(np.linspace(5.2, 10.0, 8)) + list(np.linspace(10.3, 15.5, 12)) + list(np.linspace(15.9, 19.6, 22))
for idx_p, pt in enumerate(ping_times):
    pi = int(pt * SR)
    pl = int(0.14 * SR)
    if pi + pl < N:
        pt_a = np.linspace(0, 0.14, pl)
        f1 = [880.0, 1046.5, 1174.7, 1318.5][idx_p % 4]
        ping = 0.11 * (np.sin(2 * np.pi * f1 * pt_a) + 0.5 * np.sin(2 * np.pi * f1 * 1.5 * pt_a)) * np.exp(-22 * pt_a)
        pan = 0.25 + 0.5 * ((idx_p * 37) % 10) / 10.0
        sfx[pi:pi + pl, 0] += ping * pan
        sfx[pi:pi + pl, 1] += ping * (1.0 - pan)

# Seismic sub-impact & metallic hit at 20.36s ("ЗАКРЫТИЕ ГОДА")
imp_i = int(20.36 * SR)
imp_l = int(1.8 * SR)
it = np.linspace(0, 1.8, imp_l)
boom = (0.48 * np.sin(2 * np.pi * 85 * np.exp(-8 * it) * it) + 0.28 * rng.normal(0, 1, imp_l) * np.exp(-14 * it))
sfx[imp_i:imp_i + imp_l, 0] += boom
sfx[imp_i:imp_i + imp_l, 1] += boom

# Infinity Gauntlet crystalline power shimmer at 25.2s -> 29.8s
sh_i, sh_l = int(25.2 * SR), int(4.6 * SR)
sht = np.linspace(0, 4.6, sh_l)
shimmer = (
    0.06 * np.sin(2 * np.pi * 587.33 * sht)
    + 0.05 * np.sin(2 * np.pi * 880.0 * sht)
    + 0.04 * np.sin(2 * np.pi * 1318.5 * sht) * (0.6 + 0.4 * np.sin(2 * np.pi * 5.0 * sht))
) * np.clip(sht / 0.8, 0, 1) * np.exp(-0.35 * sht)
sfx[sh_i:sh_i + sh_l, 0] += shimmer
sfx[sh_i:sh_i + sh_l, 1] += shimmer

def save_wav(path: Path, stereo: np.ndarray):
    pk = float(np.max(np.abs(stereo))) + 1e-9
    if pk > 0.92:
        stereo = stereo * (0.92 / pk)
    wavfile.write(str(path), SR, (stereo * 32767.0).astype(np.int16))

save_wav(PROD / "09_music" / "S01_epic_trailer_score.wav", mx)
save_wav(PROD / "10_sound_effects" / "S01_alarms_and_ui_storm.wav", sfx)
print("Synthesized S01_epic_trailer_score.wav and S01_alarms_and_ui_storm.wav")
