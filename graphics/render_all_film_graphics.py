# -*- coding: utf-8 -*-
"""
Full 5-Minute Film — All 9 Deterministic 1080p 24fps Banking UI, Dossier, Alert & Title Sequences
100% Commercial-License-Safe (Python Pillow + NumPy + FFmpeg), 0 Flow credits, 100% crisp Cyrillic!
Strictly fictional data only — zero real customer/internal banking credentials.
"""
import math
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
REF_DIR = ROOT / "references"
GFX_DIR = ROOT / "graphics"
GFX_DIR.mkdir(parents=True, exist_ok=True)

W, H, FPS = 1920, 1080, 24

FONTS = {
    "bold": r"C:\Windows\Fonts\segoeuib.ttf",
    "reg": r"C:\Windows\Fonts\segoeui.ttf",
    "mono": r"C:\Windows\Fonts\consolab.ttf",
    "impact": r"C:\Windows\Fonts\impact.ttf",
    "serif_b": r"C:\Windows\Fonts\georgiab.ttf",
    "serif": r"C:\Windows\Fonts\georgia.ttf",
}

def fnt(key: str, size: int):
    return ImageFont.truetype(FONTS[key], size)

def add_cinema_polish(img: Image.Image, grain: float = 4.5, warm: bool = True, seed: int = 42) -> Image.Image:
    arr = np.array(img).astype(np.float32)
    if warm:
        arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.03 + 2.5, 0, 255)
        arr[:, :, 1] = np.clip(arr[:, :, 1] * 1.01 + 1.0, 0, 255)
        arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.95, 0, 255)
    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    vig = 1.0 - 0.22 * np.clip(nx**2 + ny**2, 0, 1.5)
    arr = np.clip(arr * vig[:, :, None], 0, 255)
    if grain > 0:
        rng = np.random.default_rng(seed)
        arr = np.clip(arr + rng.normal(0, grain, (H, W, 1)).astype(np.float32), 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGB")

def draw_bcc_logo(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color=(248, 224, 146)):
    for scale, width in [(1.0, 6), (0.52, 4)]:
        pts = [
            (cx + r * scale * math.cos(math.radians(-90 + i * 120)),
             cy + r * scale * math.sin(math.radians(-90 + i * 120)))
            for i in range(3)
        ]
        draw.polygon(pts, outline=color, width=width)

def draw_check(draw: ImageDraw.ImageDraw, x: int, y: int, color=(124, 248, 178)):
    draw.line([(x, y), (x + 9, y + 10), (x + 24, y - 10)], fill=color, width=5, joint="curve")

def encode_frames(frames, out_mp4: Path):
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "16", "-preset", "medium", str(out_mp4)
    ]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for im in frames:
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()
    assert p.returncode == 0, f"FFmpeg failed: {out_mp4}"

def build_s00_01_opening_poster():
    """Block 0 (6s): Approved corporate poster photo6_POSTER.jpeg adapted cleanly to 16:9 cinema frame."""
    poster = Image.open(REF_DIR / "photo6_POSTER.jpeg").convert("RGB")
    # Warm blurred poster backdrop filling 16:9 + crisp full uncropped poster centered with 1960s cinema frame
    bg = poster.resize((W, H), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(28))
    bg_arr = (np.array(bg).astype(np.float32) * 0.42 + np.array([28, 22, 16], dtype=np.float32) * 0.58)
    base = Image.fromarray(np.clip(bg_arr, 0, 255).astype(np.uint8), "RGB")

    # Fit full poster nicely inside 16:9 with 36px vertical margin so ZERO text/faces are ever cropped!
    ph = H - 72
    pw = int(poster.width * (ph / poster.height))
    p_resized = poster.resize((pw, ph), Image.Resampling.LANCZOS)
    px = (W - pw) // 2
    py = 36

    draw = ImageDraw.Draw(base)
    # Soft drop shadow + warm cream mat border
    draw.rectangle([px - 14, py - 14, px + pw + 14, py + ph + 14], fill=(242, 232, 208), outline=(196, 38, 34), width=4)
    base.paste(p_resized, (px, py))

    # Subtle side retro cinema badges (left & right pillars)
    draw.text((70, 460), "БАНК\nЦЕНТРКРЕДИТ", font=fnt("impact", 42), fill=(246, 228, 178))
    draw.text((70, 575), "ПРЕДСТАВЛЯЕТ\nКОРПОРАТИВНЫЙ\nФИЛЬМ 2026", font=fnt("bold", 22), fill=(224, 214, 192))
    draw.text((W - 390, 470), "ПО МОТИВАМ\nСОВЕТСКОЙ\nКЛАССИКИ 60-Х", font=fnt("bold", 24), fill=(246, 228, 178))
    draw.text((W - 390, 585), "В ГЛАВНЫХ РОЛЯХ:\nСОТРУДНИКИ БЦК", font=fnt("bold", 20), fill=(224, 214, 192))

    still = add_cinema_polish(base, grain=5.0, warm=True)
    still.save(GFX_DIR / "S00_01_opening_poster.png")

    # 6s smooth slow push-in (1.00 -> 1.05) + warm fade-in
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(GFX_DIR / "S00_01_opening_poster.png"),
        "-t", "6.0",
        "-vf", (
            "scale=2560:1440,zoompan=z='1.00+on*0.00035':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            "d=144:s=1920x1080:fps=24,fade=t=in:st=0:d=0.6,noise=alls=4:allf=t+u,format=yuv420p"
        ),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "24",
        str(GFX_DIR / "S00_01_opening_poster.mp4")
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def build_s01_04_nina_screen():
    """Scene 1 (4s): Nina's BCC operational screen at 89% + transparent Alert Popup for S01_06."""
    def frame(pct_val: float, idx: int):
        img = Image.new("RGB", (W, H), (16, 26, 28))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([44, 34, W - 44, H - 34], radius=24, fill=(244, 246, 242), outline=(42, 56, 52), width=10)
        d.rounded_rectangle([58, 48, W - 58, 152], radius=16, fill=(14, 108, 76))
        draw_bcc_logo(d, 122, 100, 32)
        d.text((176, 65), "БАНК ЦЕНТРКРЕДИТ  •  ДИРЕКЦИЯ ОПЕРАЦИОННЫХ ПРОЦЕССОВ", font=fnt("bold", 28), fill=(255, 250, 238))
        d.text((176, 106), "Операционный монитор закрытия 2026 года  |  30 декабря 2026 (ДЕМО)", font=fnt("reg", 22), fill=(208, 240, 224))

        rows = [
            ("Обработка счетов", "в процессе", (214, 146, 26), 0.88),
            ("Электронные каналы", "сверка", (20, 130, 122), 0.91),
            ("РГУ", "завершение", (16, 136, 86), 0.94),
        ]
        y = 205
        for title, st, col, frac in rows:
            d.rounded_rectangle([96, y, W - 96, y + 148], radius=16, fill=(255, 255, 255), outline=(206, 218, 212), width=2)
            d.rectangle([96, y + 18, 108, y + 130], fill=col)
            d.text((138, y + 32), title, font=fnt("bold", 34), fill=(22, 42, 38))
            d.rounded_rectangle([1410, y + 32, 1785, y + 88], radius=26, fill=col)
            tb = d.textbbox((0, 0), st.upper(), font=fnt("bold", 24))
            d.text((1410 + (375 - (tb[2] - tb[0])) // 2, y + 46), st.upper(), font=fnt("bold", 24), fill=(255, 255, 255))
            # bar
            d.rounded_rectangle([138, y + 96, 1360, y + 120], radius=12, fill=(226, 234, 230))
            d.rounded_rectangle([138, y + 96, 138 + int(1222 * frac), y + 120], radius=12, fill=col)
            y += 172

        # Hero 89% bar
        d.rounded_rectangle([96, 740, W - 96, 986], radius=20, fill=(22, 46, 48), outline=(242, 196, 78), width=4)
        d.text((140, 774), "ГОДОВОЕ ЗАКРЫТИЕ — 2026", font=fnt("bold", 36), fill=(246, 248, 242))
        pct_i = int(round(pct_val))
        pt = f"{pct_i}%"
        pb = d.textbbox((0, 0), pt, font=fnt("impact", 104))
        d.text((W - 140 - (pb[2] - pb[0]), 754), pt, font=fnt("impact", 104), fill=(255, 214, 92))
        d.rounded_rectangle([140, 892, W - 140, 948], radius=20, fill=(44, 68, 70))
        d.rounded_rectangle([140, 892, 140 + int((W - 280) * (pct_val / 100.0)), 948], radius=20, fill=(238, 184, 58))
        return add_cinema_polish(img, grain=4.0, warm=True, seed=100 + idx)

    frames = [frame(84.0 + 5.0 * min(1.0, i / 55.0), i) for i in range(96)]  # 4.0s
    frames[-1].save(GFX_DIR / "S01_04_nina_screen.png")
    encode_frames(frames, GFX_DIR / "S01_04_nina_screen.mp4")

    # Transparent alert popup overlay for S01_06: «Срочно! Есть замечания!»
    pop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pop)
    pd.rounded_rectangle([1180, 64, 1844, 246], radius=20, fill=(188, 32, 30, 240), outline=(255, 224, 130, 255), width=5)
    pd.text((1224, 92), "СРОЧНО!", font=fnt("impact", 48), fill=(255, 242, 168, 255))
    pd.text((1224, 164), "Есть замечания по сверке!", font=fnt("bold", 32), fill=(255, 255, 255, 255))
    pop.save(GFX_DIR / "S01_06_alert_popup.png")

def build_s02_02_secret_plan():
    """Scene 2 (3s): Secret competitor dossier board with Nina's photo & red stamp."""
    img = Image.new("RGB", (W, H), (62, 46, 34))
    d = ImageDraw.Draw(img)
    # Vintage cork/wood desk texture + manila dossier folder
    d.rounded_rectangle([110, 66, W - 110, H - 66], radius=14, fill=(232, 218, 184), outline=(146, 124, 88), width=6)

    # Pinned photo of Nina (photo4_NINA.jpeg) on left
    nina = Image.open(REF_DIR / "photo4_NINA.jpeg").convert("RGB").resize((430, 464), Image.Resampling.LANCZOS)
    d.rectangle([182, 164, 636, 656], fill=(250, 246, 238), outline=(110, 96, 78), width=3)
    img.paste(nina, (194, 176))
    # Red pushpin
    d.ellipse([392, 152, 424, 184], fill=(204, 34, 30), outline=(120, 18, 16), width=3)
    d.text((226, 676), "ОБЪЕКТ: НИНА (ДОП БЦК)", font=fnt("bold", 26), fill=(48, 34, 24))

    # Red conspiracy strings to process boxes (drawn cleanly between edges — never crossing over text!)
    left_boxes = [
        (740, 190, "ОБРАБОТКА СЧЕТОВ"),
        (740, 315, "ЭЛЕКТРОННЫЕ КАНАЛЫ"),
        (740, 440, "ВЗАИМОДЕЙСТВИЕ С РГУ"),
    ]
    for bx, by, txt in left_boxes:
        d.line([(636, 360), (bx, by + 38)], fill=(196, 36, 32), width=5)
        d.line([(bx + 440, by + 38), (1240, 353)], fill=(196, 36, 32), width=5)
        d.rounded_rectangle([bx, by, bx + 440, by + 76], radius=8, fill=(248, 242, 224), outline=(56, 46, 36), width=3)
        d.text((bx + 20, by + 22), txt, font=fnt("bold", 23), fill=(36, 28, 22))
    d.rounded_rectangle([1240, 315, 1680, 391], radius=8, fill=(248, 242, 224), outline=(196, 36, 32), width=4)
    d.text((1260, 337), "ЗАКРЫТИЕ ГОДА БЦК (89%)", font=fnt("bold", 23), fill=(176, 28, 24))

    # Big bold stamped secret plan banner across bottom
    d.rounded_rectangle([180, 756, W - 180, 964], radius=12, fill=(244, 232, 204), outline=(198, 28, 26), width=8)
    t1 = "СЕКРЕТНЫЙ ПЛАН «ДРУГОГО БАНКА»:"
    t2 = "ПЕРЕМАНИТЬ НИНУ. СОРВАТЬ ЗАКРЫТИЕ ГОДА БЦК!"
    for txt, f_obj, yp, col in [
        (t1, fnt("bold", 30), 782, (42, 34, 28)),
        (t2, fnt("impact", 58), 838, (198, 28, 26)),
    ]:
        tb = d.textbbox((0, 0), txt, font=f_obj)
        d.text(((W - (tb[2] - tb[0])) // 2, yp), txt, font=f_obj, fill=col)

    still = add_cinema_polish(img, grain=6.0, warm=True, seed=202)
    still.save(GFX_DIR / "S02_02_secret_plan.png")
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(GFX_DIR / "S02_02_secret_plan.png"), "-t", "3.0",
        "-vf", "scale=2560:1440,zoompan=z='1.00+on*0.0012':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=72:s=1920x1080:fps=24,format=yuv420p",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "24",
        str(GFX_DIR / "S02_02_secret_plan.mp4")
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def build_s03_07_nina_missing():
    """Scene 3 (3s): Soviet flash alert card «НИНА ИСЧЕЗЛА. ЗАКРЫТИЕ ГОДА ПОД УГРОЗОЙ!» + 89% frozen HUD."""
    img = Image.new("RGB", (W, H), (176, 26, 24))
    d = ImageDraw.Draw(img)
    d.rectangle([42, 42, W - 42, H - 42], outline=(248, 232, 190), width=10)
    d.rectangle([72, 72, W - 72, H - 72], fill=(244, 232, 204), outline=(22, 46, 82), width=4)

    for txt, fo, yp, col in [
        ("ЭКСТРЕННОЕ СООБЩЕНИЕ", fnt("bold", 34), 170, (22, 46, 82)),
        ("НИНА ИСЧЕЗЛА!", fnt("impact", 136), 275, (196, 26, 24)),
        ("ЗАКРЫТИЕ ГОДА ПОД УГРОЗОЙ!", fnt("impact", 84), 485, (22, 46, 82)),
        ("ИНДИКАТОР БЦК ЗАВИС НА ОТМЕТКЕ 89%", fnt("mono", 34), 680, (176, 30, 26)),
    ]:
        tb = d.textbbox((0, 0), txt, font=fo)
        d.text(((W - (tb[2] - tb[0])) // 2, yp), txt, font=fo, fill=col)

    # Frozen 89% progress bar inside card
    d.rounded_rectangle([320, 765, W - 320, 835], radius=20, fill=(214, 202, 178), outline=(176, 30, 26), width=4)
    d.rounded_rectangle([324, 769, 324 + int((W - 648) * 0.89), 831], radius=16, fill=(216, 134, 24))

    still = add_cinema_polish(img, grain=7.5, warm=True, seed=307)
    still.save(GFX_DIR / "S03_07_nina_missing_card.png")
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(GFX_DIR / "S03_07_nina_missing_card.png"), "-t", "3.0",
        "-vf", "scale=2560:1440,zoompan=z='1.06-on*0.0008':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=72:s=1920x1080:fps=24,format=yuv420p",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "24",
        str(GFX_DIR / "S03_07_nina_missing_card.mp4")
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Transparent 89% frozen HUD badge for Scene 3 panic shot
    hud = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hud)
    hd.rounded_rectangle([1360, 840, 1860, 1020], radius=18, fill=(24, 34, 38, 232), outline=(244, 176, 48, 255), width=4)
    hd.text((1392, 862), "ЗАКРЫТИЕ ГОДА БЦК", font=fnt("bold", 24), fill=(244, 220, 150, 255))
    hd.text((1392, 898), "89%  •  ЗАВИСЛО!", font=fnt("impact", 48), fill=(255, 184, 52, 255))
    hd.rounded_rectangle([1392, 968, 1826, 996], radius=10, fill=(56, 68, 72, 255))
    hd.rounded_rectangle([1392, 968, 1392 + int(434 * 0.89), 996], radius=10, fill=(244, 152, 34, 255))
    hud.save(GFX_DIR / "S03_08_hud_89_frozen.png")

def build_s05_06_fine_print():
    """Scene 5 (5s): Macro zoom onto competitor offer contract fine print!"""
    img = Image.new("RGB", (W, H), (242, 234, 212))
    d = ImageDraw.Draw(img)
    d.rectangle([120, 56, W - 120, H - 56], fill=(252, 248, 236), outline=(182, 168, 140), width=4)

    # Top "glorious offer" promises
    d.text((220, 110), "ТРУДОВОЙ ОФФЕР  •  «ДРУГОЙ БАНК» (ВЫМЫШЛЕННЫЙ)", font=fnt("bold", 34), fill=(26, 52, 86))
    d.line([(220, 162), (W - 220, 162)], fill=(26, 52, 86), width=3)
    d.text((220, 198), "✓  ВЫСОКАЯ ЗАРПЛАТА!       ✓  НОВЫЙ ОФИС!       ✓  НИКАКИХ ОТЧЁТОВ!", font=fnt("bold", 30), fill=(24, 118, 72))
    # Wait: don't use Unicode checkmark glyph in segoeuib — draw clean bullets!
    d.rectangle([200, 190, W - 200, 260], fill=(252, 248, 236))
    d.text((220, 200), "• ВЫСОКАЯ ЗАРПЛАТА!     • НОВЫЙ ОФИС!     • НИКАКИХ ОТЧЁТОВ!", font=fnt("bold", 30), fill=(24, 118, 72))

    # Filler faint clauses
    for i, ln in enumerate([
        "1. Работник принимается на должность руководителя с максимальным комфортом.",
        "2. Письма после 18:00 официально запрещены внутренним уставом.",
        "3. Премия обсуждается в торжественной обстановке на горном воздухе.",
    ]):
        d.text((220, 290 + i * 54), ln, font=fnt("serif", 26), fill=(116, 110, 98))

    # Dramatic highlighted fine-print box (exact screenplay quote!)
    d.rounded_rectangle([196, 520, W - 196, 930], radius=16, fill=(255, 242, 234), outline=(202, 28, 26), width=6)
    d.text((236, 552), "* ПРИМЕЧАНИЕ МЕЛКИМ ШРИФТОМ (п. 99.9):", font=fnt("bold", 30), fill=(202, 28, 26))
    lines_fp = [
        "«Обязанность самостоятельно закрывать",
        "все операционные процессы,",
        "включая годовые, квартальные",
        "и внеплановые»."
    ]
    yy = 620
    for ln in lines_fp:
        d.text((236, yy), ln, font=fnt("serif_b", 48), fill=(28, 22, 20))
        yy += 72

    still = add_cinema_polish(img, grain=5.5, warm=True, seed=506)
    still.save(GFX_DIR / "S05_06_fine_print.png")
    # Dramatic 5s zoom focusing downward onto the red fine-print box!
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(GFX_DIR / "S05_06_fine_print.png"), "-t", "5.0",
        "-vf", "scale=2560:1440,zoompan=z='1.00+on*0.0022':x='iw/2-(iw/zoom/2)':y='ih*0.58-(ih/zoom/2)':d=120:s=1920x1080:fps=24,format=yuv420p",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "24",
        str(GFX_DIR / "S05_06_fine_print_contract.mp4")
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def build_s06_closing_graphics():
    """Scene 6: S06_02 (10s rapid 8-process & 5-status montage) + S06_03 (7s hero 89%->95%->99%->100% climb)."""
    all_8 = [
        ("Обработка счетов", "100%"),
        ("Сверка реестров", "100%"),
        ("Электронные каналы", "100%"),
        ("Операции с РГУ", "100%"),
        ("Расчёты с партнерами", "Завершены"),
        ("Дебиторская задолженность", "Закрыта"),
        ("Формирование отчётов", "Готово"),
        ("Показатели KPI", "Подтверждены"),
    ]
    def draw_console(done_count: int, pct: int, headline: str, seed_i: int):
        img = Image.new("RGB", (W, H), (14, 30, 34))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([60, 48, W - 60, 154], radius=18, fill=(14, 108, 76))
        draw_bcc_logo(d, 122, 101, 32)
        d.text((178, 66), "БАНК ЦЕНТРКРЕДИТ  •  ОПЕРАЦИЯ: ЗАКРЫТИЕ ГОДА 2026", font=fnt("bold", 32), fill=(255, 250, 238))
        d.text((178, 110), "Дирекция операционных процессов  +  Дирекция сопровождения партнеров", font=fnt("reg", 22), fill=(208, 240, 224))

        for idx, (lbl, st) in enumerate(all_8):
            ci, ri = idx % 2, idx // 2
            x = 74 + ci * 896
            y = 190 + ri * 116
            done = idx < done_count
            bg = (26, 76, 58) if done else (28, 44, 48)
            ol = (84, 224, 152) if done else (68, 88, 94)
            d.rounded_rectangle([x, y, x + 858, y + 96], radius=14, fill=bg, outline=ol, width=3)
            d.text((x + 28, y + 28), lbl, font=fnt("bold", 28), fill=(246, 250, 246))
            st_txt = st if done else "Выполняется…"
            st_col = (124, 248, 178) if done else (246, 206, 114)
            tb = d.textbbox((0, 0), st_txt, font=fnt("bold", 26))
            tx = x + 826 - (tb[2] - tb[0])
            d.text((tx, y + 30), st_txt, font=fnt("bold", 26), fill=st_col)
            if done:
                draw_check(d, tx - 38, y + 48)

        # Bottom summary bar
        d.rounded_rectangle([74, 678, W - 74, 994], radius=22, fill=(20, 42, 46), outline=(248, 206, 98) if pct == 100 else (72, 114, 110), width=4)
        d.text((120, 710), headline, font=fnt("bold", 34), fill=(255, 228, 118) if pct == 100 else (228, 242, 236))
        pt = f"{pct}%"
        pb = d.textbbox((0, 0), pt, font=fnt("impact", 112))
        d.text((W - 120 - (pb[2] - pb[0]), 692), pt, font=fnt("impact", 112), fill=(112, 252, 168) if pct == 100 else (255, 218, 102))
        bx1, by1, bx2, by2 = 120, 844, W - 120, 916
        d.rounded_rectangle([bx1, by1, bx2, by2], radius=24, fill=(38, 62, 66))
        d.rounded_rectangle([bx1, by1, bx1 + int((bx2 - bx1) * (pct / 100.0)), by2], radius=24, fill=(42, 214, 128) if pct == 100 else (238, 186, 62))

        milestones = [89, 95, 99, 100]
        pw, gap = 180, 64
        sx = (W - (4 * pw + 3 * gap)) // 2
        for im_i, m in enumerate(milestones):
            px = sx + im_i * (pw + gap)
            ok = pct >= m
            d.rounded_rectangle([px, 936, px + pw, 974], radius=14, fill=(34, 148, 92) if ok else (36, 56, 60), outline=(132, 252, 184) if ok else (80, 108, 110), width=2)
            mt = f"{m}%"
            mb = d.textbbox((0, 0), mt, font=fnt("mono", 22))
            d.text((px + (pw - (mb[2] - mb[0])) // 2, 943), mt, font=fnt("mono", 22), fill=(255, 255, 255) if ok else (170, 192, 188))
            if im_i < 3:
                ax = px + pw + 14
                d.line([(ax, 955), (ax + 34, 955)], fill=(180, 210, 200), width=3)
                d.polygon([(ax + 36, 955), (ax + 24, 948), (ax + 24, 962)], fill=(180, 210, 200))
        return add_cinema_polish(img, grain=3.5, warm=True, seed=seed_i)

    # S06_02 (10s = 240 frames): processes ticking from 0 -> 8 done while % climbs 89 -> 94!
    f_02 = []
    headlines_02 = [
        "ОБРАБОТКА СЧЕТОВ — 100%",
        "ЭЛЕКТРОННЫЕ КАНАЛЫ — 100%",
        "РГУ — 100%",
        "РАСЧЁТЫ С ПАРТНЕРАМИ — ЗАВЕРШЕНЫ",
        "ОПЕРАЦИОННЫЕ ПРОЦЕССЫ — ЗАВЕРШЕНЫ",
    ]
    for step in range(8):
        hl = headlines_02[min(len(headlines_02) - 1, step // 2)]
        fr = draw_console(step + 1, 89 + min(5, step), hl, 600 + step)
        f_02.extend([fr] * 30)  # 8 * 30 = 240 frames = 10.0s
    encode_frames(f_02, GFX_DIR / "S06_02_processes_montage.mp4")

    # S06_03 (7s = 168 frames): Dramatic climb 89% -> 95% -> 99% (tension hold!) -> 100%!
    f_03 = []
    sched = [
        (89, "ФИНАЛЬНЫЙ РЫВОК ЗАКРЫТИЯ ГОДА…", 28),
        (95, "ПОЧТИ ГОТОВО — СВЕРКА КАНАЛОВ…", 36),
        (99, "КОНТРОЛЬНАЯ СЕКУНДА — 99%…", 52),
        (100, "ГОД ЗАКРЫТ! ОПЕРАЦИЯ ВЫПОЛНЕНА!", 52),
    ]
    for idx_s, (p, hl, nf) in enumerate(sched):
        fr = draw_console(8, p, hl, 650 + idx_s)
        f_03.extend([fr] * nf)
    encode_frames(f_03, GFX_DIR / "S06_03_progress_89_to_100.mp4")

def build_s08_01_closing_titles():
    """Block 8 (10s): Festive 1960s Soviet cinema closing credits preserving EVERY line from screenplay.txt!"""
    slides = [
        {
            "dur": 3.4,
            "lines": [
                ("БЦК — 2026", "bold", 42, (22, 48, 86)),
                ("ОПЕРАЦИЯ ВЫПОЛНЕНА!", "impact", 104, (196, 30, 28)),
                ("ГОД ЗАКРЫТ!", "impact", 112, (16, 108, 72)),
                ("Счета обработаны.  •  Процессы завершены.  •  Партнеры довольны.", "bold", 34, (44, 38, 32)),
                ("KPI выполнены.  •  Нина спасена.", "bold", 36, (44, 38, 32)),
                ("Курилка снова работает в штатном режиме!", "serif_b", 40, (196, 30, 28)),
            ]
        },
        {
            "dur": 3.3,
            "lines": [
                ("В новом году нас не переманить,", "serif_b", 52, (22, 48, 86)),
                ("не похитить и не остановить!", "serif_b", 52, (22, 48, 86)),
                ("ПОТОМУ ЧТО ОПЕРАЦИОННЫЕ —", "impact", 84, (196, 30, 28)),
                ("ЭТО СИЛА!", "impact", 116, (16, 108, 72)),
            ]
        },
        {
            "dur": 3.3,
            "lines": [
                ("С НОВЫМ 2027 ГОДОМ!", "impact", 118, (196, 30, 28)),
                ("Дирекция операционных процессов", "bold", 44, (22, 48, 86)),
                ("Дирекция сопровождения партнеров", "bold", 44, (22, 48, 86)),
                ("БАНК ЦЕНТРКРЕДИТ", "impact", 64, (16, 108, 72)),
            ]
        },
    ]

    all_frames = []
    for s_idx, sl in enumerate(slides):
        img = Image.new("RGB", (W, H), (242, 232, 208))
        d = ImageDraw.Draw(img)
        d.rectangle([42, 42, W - 42, H - 42], outline=(196, 34, 30), width=8)
        d.rectangle([62, 62, W - 62, H - 62], outline=(16, 108, 72), width=3)
        # Subtle festive golden stars at corners
        for cx, cy in [(112, 112), (W - 112, 112), (112, H - 112), (W - 112, H - 112)]:
            draw_bcc_logo(d, cx, cy, 24, color=(202, 152, 46))

        # Vertically center all lines cleanly
        heights = []
        for txt, fk, fsz, _ in sl["lines"]:
            bb = d.textbbox((0, 0), txt, font=fnt(fk, fsz))
            heights.append(bb[3] - bb[1])
        gap = 34
        tot_h = sum(heights) + gap * (len(heights) - 1)
        y = (H - tot_h) // 2
        for (txt, fk, fsz, col), lh in zip(sl["lines"], heights):
            fo = fnt(fk, fsz)
            bb = d.textbbox((0, 0), txt, font=fo)
            tw = bb[2] - bb[0]
            x = (W - tw) // 2
            if fsz >= 80:
                d.text((x + 4, y + 4), txt, font=fo, fill=(214, 198, 168))
            d.text((x, y), txt, font=fo, fill=col)
            y += lh + gap

        card = add_cinema_polish(img, grain=6.0, warm=True, seed=800 + s_idx)
        card.save(GFX_DIR / f"S08_01_slide{s_idx+1}.png")
        nf = int(round(sl["dur"] * FPS))
        all_frames.extend([card] * nf)

    # Trim/pad to exact 240 frames (10.0s)
    all_frames = all_frames[:240]
    encode_frames(all_frames, GFX_DIR / "S08_01_closing_titles_raw.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-i", str(GFX_DIR / "S08_01_closing_titles_raw.mp4"),
        "-vf", "fade=t=in:st=0:d=0.4,fade=t=out:st=9.0:d=1.0,format=yuv420p",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "24",
        str(GFX_DIR / "S08_01_closing_titles.mp4")
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    (GFX_DIR / "S08_01_closing_titles_raw.mp4").unlink()

if __name__ == "__main__":
    build_s00_01_opening_poster()
    build_s01_04_nina_screen()
    build_s02_02_secret_plan()
    build_s03_07_nina_missing()
    build_s05_06_fine_print()
    build_s06_closing_graphics()
    build_s08_01_closing_titles()
    print("ALL 9 FULL-FILM DETERMINISTIC 1080P GRAPHICS RENDERED SUCCESSFULLY!")
