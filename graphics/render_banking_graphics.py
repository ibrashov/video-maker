# -*- coding: utf-8 -*-
"""
Deterministic Banking UI & Retro 1960s Cinema Graphics Renderer
100% Commercial-License-Safe (Python Pillow + NumPy + FFmpeg)
Zero real customer data — strictly fictional BCC 2026 corporate film assets.
"""
import math
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
GFX_DIR = ROOT / "graphics"
GFX_DIR.mkdir(parents=True, exist_ok=True)

W, H = 1920, 1080
FPS = 24

FONTS = {
    "bold": r"C:\Windows\Fonts\segoeuib.ttf",
    "reg": r"C:\Windows\Fonts\segoeui.ttf",
    "mono": r"C:\Windows\Fonts\consolab.ttf",
    "impact": r"C:\Windows\Fonts\impact.ttf",
    "serif_b": r"C:\Windows\Fonts\georgiab.ttf",
}

def fnt(key: str, size: int):
    return ImageFont.truetype(FONTS[key], size)

def add_cinema_polish(img: Image.Image, grain_strength: float = 5.0, warm: bool = True) -> Image.Image:
    arr = np.array(img).astype(np.float32)
    if warm:
        arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.03 + 3, 0, 255)
        arr[:, :, 1] = np.clip(arr[:, :, 1] * 1.01 + 1, 0, 255)
        arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.95, 0, 255)
    # Subtle optical vignette
    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    vig = 1.0 - 0.22 * np.clip(nx**2 + ny**2, 0, 1.5)
    arr = np.clip(arr * vig[:, :, None], 0, 255)
    if grain_strength > 0:
        rng = np.random.default_rng(42)
        noise = rng.normal(0, grain_strength, (H, W, 1)).astype(np.float32)
        arr = np.clip(arr + noise, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGB")

def draw_bcc_logo(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color=(15, 138, 95)):
    """Stylized interlocking geometric triangle emblem inspired by poster folder."""
    pts = []
    for i in range(3):
        ang = math.radians(-90 + i * 120)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, outline=color, width=6)
    pts2 = []
    for i in range(3):
        ang = math.radians(-90 + i * 120)
        pts2.append((cx + r * 0.52 * math.cos(ang), cy + r * 0.52 * math.sin(ang)))
    draw.polygon(pts2, outline=color, width=4)

def render_scene4_shurik_screen(progress_bar_anim: float = 1.0) -> Image.Image:
    """Fictional BCC dashboard for Scene 4 (Shurik — Partner Support Directorate)."""
    img = Image.new("RGB", (W, H), (18, 28, 30))
    draw = ImageDraw.Draw(img)

    # Subtle monitor bezel frame
    draw.rounded_rectangle([40, 32, W - 40, H - 32], radius=24, fill=(244, 246, 242), outline=(42, 54, 52), width=10)

    # Top Corporate Header Bar (BCC Emerald)
    draw.rounded_rectangle([54, 46, W - 54, 152], radius=16, fill=(14, 108, 76))
    draw_bcc_logo(draw, 118, 99, 32, color=(248, 224, 146))
    draw.text((172, 64), "БАНК ЦЕНТРКРЕДИТ  •  КОРПОРАТИВНЫЙ ПОРТАЛ 2026", font=fnt("bold", 28), fill=(255, 250, 238))
    draw.text((172, 104), "Дирекция сопровождения партнеров  |  Операционный день: 30 декабря 2026 (ДЕМО)", font=fnt("reg", 22), fill=(208, 240, 224))

    # Top-right year-end mini status badge (89% — continuity with Scene 1 & 3!)
    draw.rounded_rectangle([1440, 62, 1835, 136], radius=12, fill=(26, 74, 56), outline=(245, 200, 90), width=2)
    draw.text((1462, 71), "ГОДОВОЕ ЗАКРЫТИЕ БЦК", font=fnt("bold", 17), fill=(245, 210, 120))
    draw.text((1462, 95), "89%  •  ОЖИДАЕТ ДОП", font=fnt("mono", 25), fill=(255, 230, 130))

    # Section title
    draw.text((92, 186), "ОПЕРАЦИОННЫЙ МОНИТОРИНГ — КОНТРОЛЬ ПЕРЕД ЗАКРЫТИЕМ ГОДА", font=fnt("bold", 27), fill=(24, 52, 44))
    draw.line([(92, 228), (W - 92, 228)], fill=(200, 212, 204), width=2)

    # Three main cards matching screenplay Scene 4 verbatim
    cards = [
        {
            "title": "1. РАСЧЁТЫ С ПАРТНЕРАМИ",
            "status": "ПРОВЕРЕНО • В СРОК",
            "badge_col": (16, 136, 86),
            "metric": "48 / 48 реестров",
            "pct": 1.0 * progress_bar_anim,
            "details": [
                "Реестр партнёров № 2026-01 (учебный):  СВЕРЕН",
                "Взаиморасчёты по комиссиям:  ПОДТВЕРЖДЕНО",
                "Сверка остатков:  БЕЗ РАСХОЖДЕНИЙ",
            ],
        },
        {
            "title": "2. ПЛАТЕЖИ И ПЕРЕВОДЫ",
            "status": "УХОДЯТ ВОВРЕМЯ",
            "badge_col": (18, 126, 118),
            "metric": "100% в регламенте",
            "pct": 1.0 * progress_bar_anim,
            "details": [
                "Межбанковские переводы (демо-пакет):  ОТПРАВЛЕНО",
                "Платёжные поручения партнёров:  ИСПОЛНЕНО",
                "Контрольное время закрытия дня:  СОБЛЮДЕНО",
            ],
        },
        {
            "title": "3. ВЫДАЧА КРЕДИТА — ЦИФРОВОЙ ТЕНГЕ",
            "status": "ГОТОВО К ВЫДАЧЕ",
            "badge_col": (196, 132, 24),
            "metric": "Цифровой тенге (CBDC)",
            "pct": 0.94 * progress_bar_anim,
            "details": [
                "Заявка № ДТ-2026-880 (фиктивная):  ОДОБРЕНА",
                "Смарт-контракт цифрового тенге:  ПРОВЕРЕН",
                "Статус транша:  АВТОРИЗОВАНО РУКОВОДИТЕЛЕМ",
            ],
        },
    ]

    y = 256
    for c in cards:
        draw.rounded_rectangle([92, y, W - 92, y + 216], radius=16, fill=(255, 255, 255), outline=(206, 218, 212), width=2)
        draw.rectangle([92, y + 18, 102, y + 198], fill=c["badge_col"])
        draw.text((128, y + 20), c["title"], font=fnt("bold", 28), fill=(22, 42, 38))
        # Status pill
        draw.rounded_rectangle([1445, y + 18, 1796, y + 66], radius=24, fill=c["badge_col"])
        draw.text((1474, y + 28), c["status"], font=fnt("bold", 21), fill=(255, 255, 255))

        # Details
        dy = y + 72
        for line in c["details"]:
            draw.text((130, dy), "•  " + line, font=fnt("reg", 22), fill=(62, 78, 74))
            dy += 34

        # Progress bar on right
        bx1, by1, bx2, by2 = 1240, y + 146, 1796, y + 178
        draw.text((1240, y + 108), c["metric"], font=fnt("bold", 22), fill=(36, 62, 54))
        draw.rounded_rectangle([bx1, by1, bx2, by2], radius=14, fill=(224, 232, 228))
        fill_w = max(24, int((bx2 - bx1) * min(1.0, c["pct"])))
        draw.rounded_rectangle([bx1, by1, bx1 + fill_w, by2], radius=14, fill=c["badge_col"])
        y += 238

    # Footer
    draw.text((92, H - 82), "СИСТЕМА БЦК-ОПЕРАЦИИ (УЧЕБНЫЙ МАКЕТ ДЛЯ КОРПОРАТИВНОГО ФИЛЬМА • БЕЗ ПЕРСОНАЛЬНЫХ ДАННЫХ)", font=fnt("mono", 18), fill=(116, 130, 124))
    draw.text((1565, H - 82), "ВРЕМЯ: 17:42  •  30.12.2026", font=fnt("mono", 20), fill=(40, 88, 68))

    return add_cinema_polish(img, grain_strength=4.5, warm=True)

def render_poc_heroic_card() -> Image.Image:
    """1960s Soviet cinema transition title card matching poster palette."""
    img = Image.new("RGB", (W, H), (242, 231, 206))
    draw = ImageDraw.Draw(img)

    # Outer vintage crimson & navy cinema frame
    draw.rectangle([48, 48, W - 48, H - 48], outline=(196, 38, 34), width=8)
    draw.rectangle([68, 68, W - 68, H - 68], outline=(24, 52, 86), width=3)

    # Subtle diagonal retro ribbon accent
    draw.polygon([(68, 760), (W - 68, 690), (W - 68, 735), (68, 805)], fill=(196, 38, 34))

    t1 = "ОПЕРАЦИЯ: СПАСЕНИЕ НИНЫ"
    t2 = "НАЧИНАЕТСЯ!"
    t3 = "«Кавказская пленница — Операция: закрытие года»"
    t4 = "БАНК ЦЕНТРКРЕДИТ  •  2026  •  PROOF OF CONCEPT (СЦЕНА 4)"

    for text, font_obj, y_pos, col in [
        (t1, fnt("impact", 104), 255, (196, 34, 30)),
        (t2, fnt("impact", 118), 405, (20, 48, 84)),
        (t3, fnt("serif_b", 40), 590, (48, 42, 34)),
        (t4, fnt("bold", 28), 865, (24, 52, 86)),
    ]:
        bbox = draw.textbbox((0, 0), text, font=font_obj)
        tw = bbox[2] - bbox[0]
        x = (W - tw) // 2
        if col == (196, 34, 30):
            draw.text((x + 5, y_pos + 5), text, font=font_obj, fill=(216, 198, 168))
        draw.text((x, y_pos), text, font=font_obj, fill=col)

    return add_cinema_polish(img, grain_strength=7.0, warm=True)

def render_progress_frame(pct: int, active_idx: int) -> Image.Image:
    """Deterministic Section 8 year-end progress indicator: 89% -> 95% -> 99% -> 100%."""
    img = Image.new("RGB", (W, H), (16, 34, 36))
    draw = ImageDraw.Draw(img)

    # Header
    draw.rounded_rectangle([64, 52, W - 64, 164], radius=18, fill=(14, 108, 76))
    draw_bcc_logo(draw, 128, 108, 34, color=(248, 224, 146))
    draw.text((186, 72), "БАНК ЦЕНТРКРЕДИТ  •  ЗАКРЫТИЕ ОПЕРАЦИОННОГО ГОДА 2026", font=fnt("bold", 32), fill=(255, 250, 238))
    draw.text((186, 118), "Дирекция операционных процессов  +  Дирекция сопровождения партнеров", font=fnt("reg", 22), fill=(208, 240, 224))

    # 8 mandatory banking processes from screenplay
    items = [
        ("Обработка счетов", "100%"),
        ("Электронные каналы", "100%"),
        ("РГУ", "100%"),
        ("Расчёты с партнерами", "Завершены"),
        ("Цифровой тенге", "Исполнено"),
        ("Дебиторская задолженность", "Закрыта"),
        ("KPI", "Выполнены"),
        ("Контрольная сверка", "Готова" if pct == 100 else "Ожидание"),
    ]

    for idx, (label, done_txt) in enumerate(items):
        col_i = idx % 2
        row_i = idx // 2
        x = 80 + col_i * 890
        y = 205 + row_i * 112
        done = idx <= active_idx
        bg = (28, 72, 58) if done else (32, 48, 52)
        border = (78, 214, 148) if done else (72, 92, 98)
        draw.rounded_rectangle([x, y, x + 850, y + 92], radius=14, fill=bg, outline=border, width=3)
        draw.text((x + 28, y + 26), label, font=fnt("bold", 28), fill=(246, 250, 246))
        status_label = done_txt if done else "В работе…"
        st_col = (124, 248, 178) if done else (246, 206, 114)
        bbox = draw.textbbox((0, 0), status_label, font=fnt("bold", 26))
        tw = bbox[2] - bbox[0]
        tx = x + 820 - tw
        draw.text((tx, y + 28), status_label, font=fnt("bold", 26), fill=st_col)
        if done:
            # Crisp vector checkmark (no missing font glyphs!)
            cx = tx - 38
            cy = y + 46
            draw.line([(cx, cy), (cx + 9, cy + 10), (cx + 24, cy - 10)], fill=(124, 248, 178), width=5, joint="curve")

    # Big Hero Progress Bar
    draw.rounded_rectangle([80, 680, W - 80, 980], radius=22, fill=(22, 44, 48), outline=(242, 200, 96) if pct == 100 else (72, 112, 108), width=4)
    title = "ГОД ЗАКРЫТ! ОПЕРАЦИЯ ВЫПОЛНЕНА!" if pct == 100 else "ИНДИКАТОР ГОДОВОГО ЗАКРЫТИЯ БЦК"
    tcol = (255, 224, 112) if pct == 100 else (228, 242, 236)
    draw.text((126, 712), title, font=fnt("bold", 34), fill=tcol)

    pct_txt = f"{pct}%"
    pfont = fnt("impact", 112)
    bbox = draw.textbbox((0, 0), pct_txt, font=pfont)
    draw.text((W - 126 - (bbox[2] - bbox[0]), 694), pct_txt, font=pfont, fill=(112, 252, 168) if pct == 100 else (255, 218, 102))

    # Bar track
    bx1, by1, bx2, by2 = 126, 845, W - 126, 922
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=24, fill=(38, 62, 66))
    fill_w = int((bx2 - bx1) * (pct / 100.0))
    bar_col = (42, 214, 128) if pct == 100 else (238, 186, 62)
    draw.rounded_rectangle([bx1, by1, bx1 + fill_w, by2], radius=24, fill=bar_col)

    # Evenly spaced milestone step pills (no 99%/100% overlap!)
    milestones = [89, 95, 99, 100]
    pill_w = 180
    gap = 64
    total_w = len(milestones) * pill_w + (len(milestones) - 1) * gap
    sx = (W - total_w) // 2
    for idx_m, m in enumerate(milestones):
        px = sx + idx_m * (pill_w + gap)
        reached = pct >= m
        p_bg = (34, 148, 92) if reached else (36, 56, 60)
        p_ol = (132, 252, 184) if reached else (80, 108, 110)
        draw.rounded_rectangle([px, 934, px + pill_w, 970], radius=14, fill=p_bg, outline=p_ol, width=2)
        m_txt = f"{m}%"
        mb = draw.textbbox((0, 0), m_txt, font=fnt("mono", 22))
        draw.text((px + (pill_w - (mb[2] - mb[0])) // 2, 940), m_txt, font=fnt("mono", 22), fill=(255, 255, 255) if reached else (170, 192, 188))
        if idx_m < len(milestones) - 1:
            ax = px + pill_w + 14
            draw.line([(ax, 952), (ax + 34, 952)], fill=(180, 210, 200), width=3)
            draw.polygon([(ax + 36, 952), (ax + 24, 945), (ax + 24, 959)], fill=(180, 210, 200))

    return add_cinema_polish(img, grain_strength=4.0, warm=True)

def encode_frames_to_mp4(frames, out_mp4: Path):
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "16", "-preset", "medium", str(out_mp4)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for im in frames:
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    proc.wait()
    assert proc.returncode == 0, f"FFmpeg failed for {out_mp4}"

if __name__ == "__main__":
    # 1. Static + animated Scene 4 Shurik screen (2.5s = 60 frames)
    s4_static = render_scene4_shurik_screen(1.0)
    s4_static.save(GFX_DIR / "scene4_shurik_screen.png")
    s4_frames = [render_scene4_shurik_screen(0.75 + 0.25 * (i / 59.0)) for i in range(60)]
    encode_frames_to_mp4(s4_frames, GFX_DIR / "S04_01B_shurik_screen.mp4")

    # 2. Heroic PoC transition card (3.0s = 72 frames)
    card = render_poc_heroic_card()
    card.save(GFX_DIR / "poc_heroic_transition.png")
    encode_frames_to_mp4([card] * 72, GFX_DIR / "poc_heroic_transition.mp4")

    # 3. Section 8 Demo Progress 89% -> 95% -> 99% -> 100% (6.0s = 144 frames)
    prog_frames = []
    schedule = [
        (89, 2, 32),   # 89% hold
        (95, 5, 36),   # 95% jump
        (99, 6, 40),   # 99% dramatic tension hold
        (100, 7, 36),  # 100% triumphant!
    ]
    for pct, aidx, nfr in schedule:
        fr = render_progress_frame(pct, aidx)
        if pct == 100:
            fr.save(GFX_DIR / "scene6_progress_100.png")
        prog_frames.extend([fr] * nfr)
    encode_frames_to_mp4(prog_frames, GFX_DIR / "demo_progress_89_to_100.mp4")

    print("Rendered deterministic banking graphics successfully!")
