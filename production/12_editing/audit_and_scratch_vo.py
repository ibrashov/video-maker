import asyncio
import json
import os
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import edge_tts

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
PROD = ROOT / "production"

SUBDIRS = [
    "01_character_bible",
    "02_storyboard",
    "03_shotlist",
    "04_locations",
    "05_keyframes",
    "06_video_raw",
    "07_video_approved",
    "08_audio",
    "09_music",
    "10_sound_effects",
    "11_vfx",
    "12_editing",
    "13_renders",
    "14_quality_control",
    "15_logs",
]

for sd in SUBDIRS:
    (PROD / sd).mkdir(parents=True, exist_ok=True)
(PROD / "08_audio" / "scratch_vo").mkdir(parents=True, exist_ok=True)

# Preserve original immutable script copy
shutil.copy2(ROOT / "01_SCRIPT_RU.md", PROD / "03_shotlist" / "01_SCRIPT_RU_ORIGINAL.md")

# 1. Build 5 high-res Character Audit Sheets (3 characters per sheet = 15 characters)
with open(ROOT / "cast_manifest.json", "r", encoding="utf-8") as f:
    cast_data = json.load(f)["characters"]

# Order per approved cast list in mission brief:
CAST_ORDER = [
    "iron_man", "black_widow", "thanos",
    "hulk", "hawkeye", "star_lord",
    "scarlet_witch", "captain_america", "captain_marvel",
    "thor", "loki", "vision",
    "spider_man", "doctor_strange", "rocket"
]
cast_map = {c["id"]: c for c in cast_data}

try:
    font_title = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26)
    font_sub = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 19)
except Exception:
    font_title = ImageFont.load_default()
    font_sub = ImageFont.load_default()

def fit_img(img_path: Path, box_w: int, box_h: int) -> Image.Image:
    canvas = Image.new("RGB", (box_w, box_h), (24, 26, 32))
    if not img_path or not img_path.exists():
        d = ImageDraw.Draw(canvas)
        d.text((20, box_h // 2 - 10), "MISSING", fill=(200, 80, 80), font=font_sub)
        return canvas
    with Image.open(img_path) as im:
        im = im.convert("RGB")
        ratio = min(box_w / im.width, box_h / im.height)
        nw, nh = max(1, int(im.width * ratio)), max(1, int(im.height * ratio))
        resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
        canvas.paste(resized, ((box_w - nw) // 2, (box_h - nh) // 2))
    return canvas

for sheet_idx in range(5):
    group = CAST_ORDER[sheet_idx * 3 : (sheet_idx + 1) * 3]
    W, H = 2400, 1650
    sheet = Image.new("RGB", (W, H), (15, 17, 22))
    draw = ImageDraw.Draw(sheet)
    for row_i, cid in enumerate(group):
        c = cast_map[cid]
        y0 = 20 + row_i * 540
        draw.rectangle([20, y0, W - 20, y0 + 520], outline=(65, 75, 95), width=2)
        gen_dir = ROOT / "generated" / cid
        gen_files = sorted([p.name for p in gen_dir.glob("*.png")]) if gen_dir.exists() else []
        header = f"{sheet_idx*3 + row_i + 1:02d}. {cid.upper()} — {c['character_ru']} ({c['employee']}) | Generated: {len(gen_files)} files: {', '.join(gen_files)}"
        draw.text((35, y0 + 10), header, fill=(240, 215, 130), font=font_title)

        # Columns: 1) Primary Original, 2) master_v01/v02, 3) front / 3_4, 4) full_body, 5) action / expressions
        prim_ref = None
        for rf in c["reference_files"]:
            if rf.get("primary"):
                prim_ref = ROOT / rf["path"]
                break
        if not prim_ref and c["reference_files"]:
            prim_ref = ROOT / c["reference_files"][0]["path"]

        master_p = gen_dir / "master_v02.png" if (gen_dir / "master_v02.png").exists() else gen_dir / "master_v01.png"
        angle_p = gen_dir / "three_quarter_left.png" if (gen_dir / "three_quarter_left.png").exists() else gen_dir / "front.png"
        body_p = gen_dir / "full_body_front.png" if (gen_dir / "full_body_front.png").exists() else gen_dir / "full_body_turnaround.png"
        act_p = gen_dir / "action.png" if (gen_dir / "action.png").exists() else gen_dir / "expressions.png"

        cols = [
            ("ORIG REF", prim_ref, 360),
            ("MASTER", master_p, 360),
            ("3/4 OR FRONT", angle_p, 360),
            ("FULL BODY", body_p, 360),
            ("ACTION / EXPR", act_p, 820),
        ]
        x = 35
        for label, pth, cw in cols:
            tile = fit_img(pth, cw, 430)
            sheet.paste(tile, (x, y0 + 50))
            lbl_txt = f"{label}: {pth.name if pth and pth.exists() else 'NONE'}"
            draw.text((x + 6, y0 + 486), lbl_txt, fill=(180, 200, 230), font=font_sub)
            x += cw + 18

    out_sheet = PROD / "01_character_bible" / f"CHARACTER_AUDIT_SHEET_{sheet_idx+1:02d}.png"
    sheet.save(out_sheet)
    print(f"Saved {out_sheet.name}")

# 2. Check available Russian Edge-TTS voices & synthesize scratch VO for ALL 8 scenes
LINES = [
    # Scene 01 (0:00 - 0:30 = 30s budget)
    ("S01", "VO_01", "narrator", "2026 год… Год испытаний. Год новых задач.", "-5%"),
    ("S01", "VO_02", "narrator", "Год, когда даже самые сильные герои хотели поставить статус «Не беспокоить».", "-5%"),
    ("S01", "VO_03", "narrator", "Но они не знали… что самое страшное ещё впереди.", "-8%"),
    # Scene 02 (0:30 - 1:00 = 30s budget)
    ("S02", "TH_01", "thanos", "Я — Танос. Я собрал все камни бесконечности…", "-8%"),
    ("S02", "TH_02", "thanos", "Камень срочности! Камень согласования! Камень «мы отправили вчера»! Камень «у нас не работает»!", "-4%"),
    ("S02", "TH_03", "thanos", "И последний… самый могущественный… Камень «НУЖНО ДО КОНЦА ГОДА»!", "-6%"),
    ("S02", "TH_04", "thanos", "Ха-ха-ха! Один щелчок… И половина ваших задач перейдёт на следующий год!", "-5%"),
    # Scene 03 (1:00 - 1:25 = 25s budget)
    ("S03", "IM_01", "iron_man", "Если всё сломалось — это не повод паниковать. Это повод открыть ещё одну таблицу.", "+2%"),
    ("S03", "BW_01", "black_widow", "Партнёры на связи. Даже те, кто написал «срочно» в пятницу в семнадцать пятьдесят девять.", "+3%"),
    ("S03", "IM_02", "iron_man", "Сколько у нас времени?", "+2%"),
    ("S03", "BW_02", "black_widow", "До конца года?", "+2%"),
    ("S03", "TEAM_01", "iron_man", "Мстители… собираемся!", "+0%"),
    # Scene 04 (1:25 - 2:35 = 70s budget for 12 heroes!)
    ("S04", "CA_01", "captain_america", "Порядок должен быть! Даже если задача пришла без заявки!", "+4%"),
    ("S04", "VI_01", "vision", "Я просчитала четырнадцать миллионов вариантов… В четырнадцати миллионах требуется дополнительное согласование.", "+4%"),
    ("S04", "DS_01", "doctor_strange", "Я видела будущее. В одном из вариантов задача закрывается с первого раза… Но это не наш вариант.", "+4%"),
    ("S04", "HU_01", "hulk", "СБОЙ?! ХАЛК… ИСПРАВИТ!", "-4%"),
    ("S04", "HE_01", "hawkeye", "Ошибка обнаружена. На ноль целых одну сотую. Я же говорила — проверяйте цифры!", "+5%"),
    ("S04", "SM_01", "spider_man", "Я ответил в чате! Написал письмо! Согласовал! А кто-нибудь вообще обедал сегодня?", "+8%"),
    ("S04", "TR_01", "thor", "Если партнёр говорит «не работает»… Я вызываю гром! И техподдержку!", "+3%"),
    ("S04", "LO_01", "loki", "Я могу убедить кого угодно… Даже партнёра, который уже трижды отказался. Правда, иногда приходится использовать магию… И дополнительное соглашение.", "+5%"),
    ("S04", "SL_01", "star_lord", "Главное в работе с партнёрами — позитив! Даже если ты уже сорок шесть минут слушаешь: «Соединение с абонентом…»", "+5%"),
    ("S04", "RK_01", "rocket", "Вы сломали систему? Не переживайте. Я тоже не знаю, что это за кнопка… Но сейчас узнаем!", "+8%"),
    ("S04", "SW_01", "scarlet_witch", "Реальность меняется… Тариф меняется… Но задача почему-то всё равно остаётся открытой!", "+3%"),
    ("S04", "CM_01", "captain_marvel", "Если всё совсем плохо… Зовите меня. Я закрываю даже то, что уже перенесли на следующий год!", "+4%"),
    # Scene 05 (2:35 - 3:25 = 50s budget)
    ("S05", "TH_05", "thanos", "А теперь… Моя финальная атака! Триста новых задач! Сорок семь срочных! Восемнадцать без исполнителя! Двенадцать без описания! И все… в копию руководителям!", "-3%"),
    ("S05", "SM_02", "spider_man", "О нет… Он поставил всех в копию!", "+6%"),
    ("S05", "DS_02", "doctor_strange", "Я видела это… Это худший сценарий из всех возможных!", "+4%"),
    ("S05", "RK_02", "rocket", "Кто вообще создал эти задачи?!", "+8%"),
    ("S05", "LO_02", "loki", "Не смотрите на меня. Я только добавила пару комментариев.", "+4%"),
    ("S05", "HU_02", "hulk", "ХАЛК… НЕ ЛЮБИТ… КОПИЮ!", "-4%"),
    ("S05", "TH_06", "thanos", "Вы проиграли! Год не закрыть! Никогда!", "-5%"),
    # Scene 06 (3:25 - 4:10 = 45s budget)
    ("S06", "IM_03", "iron_man", "У нас есть процессы!", "+4%"),
    ("S06", "BW_03", "black_widow", "У нас есть партнёры!", "+4%"),
    ("S06", "CA_02", "captain_america", "У нас есть порядок!", "+4%"),
    ("S06", "VI_02", "vision", "У нас есть логика!", "+4%"),
    ("S06", "DS_03", "doctor_strange", "У нас есть решение!", "+4%"),
    ("S06", "TR_02", "thor", "У нас есть сила!", "+4%"),
    ("S06", "LO_03", "loki", "И запасной план!", "+5%"),
    ("S06", "RK_03", "rocket", "И вообще, кто-нибудь выключил уведомления?!", "+8%"),
    ("S06", "SW_02", "scarlet_witch", "Меняем реальность!", "+4%"),
    ("S06", "CM_02", "captain_marvel", "Спасаем год!", "+4%"),
    ("S06", "HE_02", "hawkeye", "Цель обнаружена!", "+5%"),
    ("S06", "SM_03", "spider_man", "Все задачи — в работу!", "+7%"),
    ("S06", "SL_02", "star_lord", "А после — на корпоратив!", "+6%"),
    ("S06", "HU_03", "hulk", "ЗАКРЫВАЕМ ГОД!!!", "-2%"),
    # Scene 07 (4:10 - 4:35 = 25s budget)
    ("S07", "TH_07", "thanos", "А почему я теперь ответственный за эту задачу?", "+0%"),
    ("S07", "BW_04", "black_widow", "Потому что ты её создал.", "+2%"),
    ("S07", "IM_04", "iron_man", "И срок исполнения — вчера.", "+2%"),
    ("S07", "TH_08", "thanos", "Я… неизбежен?", "-6%"),
    ("S07", "RK_04", "rocket", "Нет. Ты просто исполнитель!", "+6%"),
    # Scene 08 (4:35 - 4:50 = 15s budget)
    ("S08", "VO_04", "narrator", "Настоящая сила не в суперспособностях. Она в команде. В тех, кто поддерживает, кто решает, кто помогает, кто всегда рядом.", "+2%"),
    ("S08", "VO_05", "narrator", "Две дирекции. Одна команда. Один год позади. И целая вселенная впереди!", "+2%"),
    ("S08", "TEAM_02", "iron_man", "С НОВЫМ ГОДОМ, МСТИТЕЛИ ЦОС!", "+0%"),
]

def ffprobe_dur(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True
    )
    return float(r.stdout.strip())

async def main():
    voices = await edge_tts.list_voices()
    ru_voices = [v["ShortName"] for v in voices if v["Locale"].startswith("ru-")]
    print("Available RU voices:", ru_voices)

    # Distinct pitch/voice mapping per character
    male_v = "ru-RU-DmitryNeural"
    fem_v = "ru-RU-SvetlanaNeural"
    fem_v2 = "ru-RU-DariyaNeural" if "ru-RU-DariyaNeural" in ru_voices else fem_v

    VOICE_CFG = {
        "narrator": (male_v, "-12Hz"),
        "thanos": (male_v, "-22Hz"),
        "spider_man": (male_v, "+8Hz"),
        "rocket": (male_v, "+18Hz"),
        "iron_man": (fem_v, "-2Hz"),
        "black_widow": (fem_v2, "+0Hz"),
        "captain_america": (fem_v, "-4Hz"),
        "vision": (fem_v2, "-3Hz"),
        "doctor_strange": (fem_v, "+2Hz"),
        "hulk": (fem_v, "-14Hz"),
        "hawkeye": (fem_v2, "+3Hz"),
        "thor": (fem_v, "-6Hz"),
        "loki": (fem_v2, "+4Hz"),
        "star_lord": (fem_v, "+6Hz"),
        "scarlet_witch": (fem_v2, "-2Hz"),
        "captain_marvel": (fem_v, "+1Hz"),
    }

    results = []
    sem = asyncio.Semaphore(6)

    async def synth_one(idx, scene, lid, char_id, text, rate):
        vname, pitch = VOICE_CFG[char_id]
        out_mp3 = PROD / "08_audio" / "scratch_vo" / f"{idx:02d}_{scene}_{lid}_{char_id}.mp3"
        async with sem:
            comm = edge_tts.Communicate(text=text, voice=vname, rate=rate, pitch=pitch)
            await comm.save(str(out_mp3))
        # Trim leading/trailing digital silence > -45dB to measure true speech duration!
        out_wav = PROD / "08_audio" / "scratch_vo" / f"{idx:02d}_{scene}_{lid}_{char_id}.wav"
        subprocess.run([
            "ffmpeg", "-y", "-i", str(out_mp3),
            "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.08:start_threshold=-45dB,areverse",
            "-ar", "48000", "-ac", "2", str(out_wav)
        ], capture_output=True, check=True)
        raw_d = ffprobe_dur(out_mp3)
        trim_d = ffprobe_dur(out_wav)
        return {
            "index": idx, "scene": scene, "line_id": lid, "character": char_id,
            "voice": vname, "rate": rate, "pitch": pitch,
            "raw_sec": round(raw_d, 2), "speech_sec": round(trim_d, 2),
            "text": text, "wav_path": str(out_wav.relative_to(ROOT))
        }

    tasks = [synth_one(i + 1, *row) for i, row in enumerate(LINES)]
    results = await asyncio.gather(*tasks)
    results.sort(key=lambda x: x["index"])

    SCENE_BUDGETS = {
        "S01": 30.0, "S02": 30.0, "S03": 25.0, "S04": 70.0,
        "S05": 50.0, "S06": 45.0, "S07": 25.0, "S08": 15.0
    }
    summary = {}
    for sc, bud in SCENE_BUDGETS.items():
        sc_lines = [r for r in results if r["scene"] == sc]
        speech_sum = round(sum(r["speech_sec"] for r in sc_lines), 2)
        pauses_est = round(len(sc_lines) * 0.45, 2)
        total_est = round(speech_sum + pauses_est, 2)
        summary[sc] = {
            "budget_sec": bud,
            "line_count": len(sc_lines),
            "pure_speech_sec": speech_sum,
            "with_natural_pauses_sec": total_est,
            "headroom_sec": round(bud - total_est, 2)
        }

    report = {"scene_summary": summary, "lines": results}
    out_json = PROD / "08_audio" / "scratch_vo_timing_report.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print("\n=== SCRATCH VOICEOVER TIMING SUMMARY ===")
    for sc, s in summary.items():
        status = "OK" if s["headroom_sec"] >= 1.5 else ("TIGHT" if s["headroom_sec"] >= 0 else "OVERFLOW")
        print(f"{sc}: budget={s['budget_sec']}s | lines={s['line_count']} | speech={s['pure_speech_sec']}s | w/pauses={s['with_natural_pauses_sec']}s | headroom={s['headroom_sec']:+.2f}s [{status}]")
    print("\n=== PER-LINE TIMING ===")
    for r in results:
        print(f"{r['scene']} {r['line_id']:7s} ({r['character']:15s}): {r['speech_sec']:4.2f}s | {r['text']}")

if __name__ == "__main__":
    asyncio.run(main())
