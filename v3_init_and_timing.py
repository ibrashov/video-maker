# -*- coding: utf-8 -*-
import asyncio
import json
import os
import subprocess
from pathlib import Path
from PIL import Image
import edge_tts

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
SRC_CAST = ROOT / "bcc-new-script"
V3 = ROOT / "v3_save_nina"

DIRS = [
    "01_docs",
    "02_shotlist",
    "03_references_sanitized",
    "04_poster_and_locations",
    "05_keyframes",
    "06_graphics",
    "07_audio/timing_vo",
    "07_audio/dialogue",
    "07_audio/music",
    "07_audio/sfx",
    "07_audio/ambience",
    "08_video_raw",
    "09_video_approved",
    "10_rejected",
    "11_editing",
    "12_output",
]
for d in DIRS:
    (V3 / d).mkdir(parents=True, exist_ok=True)
(ROOT / "output").mkdir(parents=True, exist_ok=True)

# 1. Build Complete 126-File Asset Registry & Sanitized Face Crops (removing office backgrounds/monitors per Section 16)
CHARACTERS = {
    "nina": {
        "role_ru": "Нина (руководитель Дирекции операционных процессов)",
        "gender": "female",
        "orig_photo": "nina/photo of person nina.png",
        "portrait": "nina/01_portrait.jpg",
        "full_body": "nina/02_full_body.jpg",
        "crop_box_norm": (0.0, 0.0, 1.0, 1.0),  # Studio portrait on plain cream backdrop
        "costume_lock": "Red headscarf with white polka dots tied under chin, sleeveless blue-and-white gingham checkered dress with square neckline, white low-heeled shoes, small hoop earrings, small beauty mark below outer right eye",
    },
    "shurik": {
        "role_ru": "Шурик (руководитель Дирекции сопровождения партнеров)",
        "gender": "female",
        "orig_photo": "shurik/photo of person shurik.png",
        "portrait": "shurik/01_portrait.jpg",
        "full_body": "shurik/02_full_body.jpg",
        "crop_box_norm": (0.14, 0.02, 0.86, 0.72),  # Crop out office cabinets
        "costume_lock": "SHURIK SPECIAL IDENTITY LOCK: exact approved lower-face geometry (lips, cheeks, jawline, chin with tiny central beauty mark), dark rounded cat-eye glasses with tiny silver T temple detail, short golden-light-brown layered hair with side part, double gold hoop earrings, brown wool blazer/coat over beige-brown-black plaid shirt, dark brown trousers, brown leather lace-up shoes, brown leather shoulder bag on left shoulder",
    },
    "byvaly": {
        "role_ru": "Бывалый (главный организатор похищения)",
        "gender": "male",
        "orig_photo": "byvaly/photo of person byvaly.png",
        "portrait": "byvaly/01_portrait.jpg",
        "full_body": "byvaly/02_full_body.jpg",
        "crop_box_norm": (0.22, 0.20, 0.60, 0.65),  # Crop out office monitors, calendars & coworkers!
        "costume_lock": "Tall grey-brown astrakhan fur papakha hat, beige long-sleeve shirt with vertical brown-grey stripes, dark charcoal-brown trousers with black belt, dark brown leather shoes",
    },
    "balbes": {
        "role_ru": "Балбес (исполнитель не по инструкции)",
        "gender": "female",
        "orig_photo": "balbes/photo of person balbes.png",
        "portrait": "balbes/01_portrait.jpg",
        "full_body": "balbes/02_full_body.jpg",
        "crop_box_norm": (0.24, 0.16, 0.66, 0.56),  # Crop out office monitor & printer!
        "costume_lock": "Tilted black wool beret, classic black-and-white horizontal striped long-sleeve telnyashka shirt, dark navy-black straight trousers, black loafers, small gold hoop earrings",
    },
    "trus": {
        "role_ru": "Тупой (в папке trus — отвечает за логику операции)",
        "gender": "female",
        "orig_photo": "trus/photo of person trus.png",
        "portrait": "trus/01_portrait.jpg",
        "full_body": "trus/02_full_body.jpg",
        "crop_box_norm": (0.20, 0.08, 0.82, 0.62),  # Crop out office monitor & wall calendar!
        "costume_lock": "Light beige flat cap (newsboy cap), dark charcoal-grey wool suit jacket and matching trousers, light beige collared shirt, dark tie, dark lace-up shoes, light natural freckles and tiny mole on right side of neck",
    },
    "sakhov": {
        "role_ru": "Товарищ Сахов (руководитель «Другого банка»)",
        "gender": "female",
        "orig_photo": "sakhov/photo of person sakhov.png",
        "portrait": "sakhov/01_portrait.jpg",
        "full_body": "sakhov/02_full_body.jpg",
        "crop_box_norm": (0.05, 0.08, 0.95, 0.82),  # Wallpaper only, clean portrait crop
        "costume_lock": "Charcoal-grey felt bowler/homburg hat with upturned brim, medium-grey tailored suit jacket and matching trousers, crisp white collared shirt, black-grey-white horizontally striped tie, black lace-up shoes, silver hoop earrings, distinct beauty mark beside right nostril",
    },
    "doctor": {
        "role_ru": "Врач (подруга Шурика)",
        "gender": "female",
        "orig_photo": "doctor/photo of person doctor.png",
        "portrait": "doctor/01_portrait.jpg",
        "full_body": "doctor/02_full_body.jpg",
        "crop_box_norm": (0.18, 0.02, 0.78, 0.62),  # Clean face crop from circular selfie
        "costume_lock": "Long warm chestnut-blonde straight hair with center part, crisp white medical coat worn open over light blue collared shirt, stethoscope around neck, dark navy trousers, white low-heeled shoes",
    },
}

registry = {"total_files_verified": 0, "characters": {}}
for cid, meta in CHARACTERS.items():
    cdir = SRC_CAST / cid
    angles = sorted([f"{cid}/angles/{p.name}" for p in (cdir / "angles").glob("*.jpg")])
    emotions = sorted([f"{cid}/emotions/{p.name}" for p in (cdir / "emotions").glob("*.jpg")])
    files_count = 3 + len(angles) + len(emotions)
    registry["total_files_verified"] += files_count

    # Create privacy-sanitized face anchor (never overwrites original!)
    orig_p = SRC_CAST / meta["orig_photo"]
    with Image.open(orig_p) as im:
        im_rgb = im.convert("RGB")
        w, h = im_rgb.size
        x0, y0, x1, y1 = meta["crop_box_norm"]
        cropped = im_rgb.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
        san_path = V3 / "03_references_sanitized" / f"{cid}_face_anchor_sanitized.jpg"
        cropped.save(san_path, quality=95)

    registry["characters"][cid] = {
        **meta,
        "sanitized_face_anchor": str(san_path.relative_to(ROOT)),
        "angles": angles,
        "emotions": emotions,
        "file_count": files_count,
    }

(V3 / "01_docs" / "ASSET_REGISTRY.json").write_text(json.dumps(registry, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Verified {registry['total_files_verified']} character reference files across {len(CHARACTERS)} characters.")

# 2. Full Screenplay Dialogue Timing Validation (All 6 Scenes)
LINES = [
    # SCENE 1: 00:00 - 00:40 (40.0s budget, incl. 5.0s opening poster)
    ("S01", "D01", "narrator", "Каждый день Нина отправлялась на работу из Фабричного посёлка. Её путь был нелёгким: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"),
    ("S01", "D02", "nina", "Так… комиссии проверены, карточки клиентов обработаны, сейфы учтены… АИС ОИП работает! Ну всё, можно ехать на работу!"),
    ("S01", "D03", "nina", "Да, коллеги! Я уже в пути! Нет, я не могу согласовать заявку за рулём! Нет, я не могу закрыть тикет голосом!"),
    ("S01", "D04", "byvaly", "Нина! Нам срочно нужно тебя похитить! Товарищ Сахов в тебя безумно влюблён, и ты нужна, чтобы решить его проблемы!"),
    ("S01", "D05", "nina", "У вас что, своих нет? Без меня и так хватает людей!"),
    ("S01", "D06", "balbes", "Есть… но они у нас процессы не запускают, а только обсуждают, пьют кофе и болтают целый день!"),

    # SCENE 2: 00:40 - 01:25 (45.0s budget)
    ("S02", "D07", "doctor", "Шурик, что тебя беспокоит?"),
    ("S02", "D08", "shurik", "Всё зависло, платежи задерживаются, а ситуация возникла в самый конец года!"),
    ("S02", "D09", "doctor", "Не нервничай, всё уладится!"),
    ("S02", "D10", "shurik", "Они сначала пишут на почту, потом звонят, потом пишут в Ватсап, а потом спрашивают, почему мы не ответили в Ватсап! Тут со всех сторон прилетает!"),
    ("S02", "D11", "doctor", "Ясно, случай тяжёлый! Терпения тебе и сил — главное не нервничай, всё решится!"),
    ("S02", "D12", "shurik", "Нина?! Похищена?! Я должна её спасти!"),
    ("S02", "D13", "doctor", "Тебе не стоит идти одной! У вас текучка, без тебя всё завалится!"),
    ("S02", "D14", "shurik", "Работа подождёт! Коллега — нет, она мой лучший друг!"),
    ("S02", "D15", "doctor", "Вернись! У вас ещё семьдесят восемь необработанных обращений!"),

    # SCENE 3: 01:25 - 02:10 (45.0s budget)
    ("S03", "D16", "byvaly", "Нина, мы хотим, чтобы вы перешли к нам! У нас перспективы, развитие, карьера!"),
    ("S03", "D17", "nina", "Ни за что! Я своих никогда не бросаю!"),
    ("S03", "D18", "balbes", "Какие ещё свои? У нас лучше, чем у вас!"),
    ("S03", "D19", "nina", "А как же мои процессы? Обработка счетов, электронные каналы, РГУ — они же без меня встанут!"),
    ("S03", "D20", "trus", "Спросим у соседнего отдела!"),
    ("S03", "D21", "sakhov", "Нина, я без тебя не могу жить! Прошу, переходи ко мне — я тебе все условия сделаю!"),
    ("S03", "D22", "nina", "Вы не банк… вы воры! Вы смотрите только на свою выгоду, а хочет человек или нет — вам всё равно! Я ни за что к вам не перейду!"),
    ("S03", "D23", "byvaly", "Вот поэтому мы вас и похитили! Нам нужна система и ваш ум!"),

    # SCENE 4: 02:10 - 03:00 (50.0s budget: ~12s intro/outro dialogue + ~36s dance sequence!)
    ("S04", "D24", "byvaly", "Нина, может, продемонстрируете ваши способности? Покажете, что умеете — потанцуем?"),
    ("S04", "D25", "nina", "С удовольствием! Только не мешайте. Это высшая операционная магия!"),
    ("S04", "D26", "nina", "Ну что, освоили?"),
    ("S04", "D27", "balbes", "Нет… но заявку на обучение уже создали!"),

    # SCENE 5: 03:00 - 04:10 (70.0s budget: arrival + dialogue + slapstick + chase + reunion)
    ("S05", "D28", "shurik", "Всем здравствуйте! Где Нина? Где ваш товарищ Сахов?"),
    ("S05", "D29", "byvaly", "А вы кто?"),
    ("S05", "D30", "shurik", "Шурик. Я пришла, чтобы спасти свою Нину!"),
    ("S05", "D31", "balbes", "И как ты собираешься её спасти? Ты одна, с одной папкой в руке!"),
    ("S05", "D32", "shurik", "Конечно! Один в поле не воин, но со мной всегда те, кто готов помочь!"),
    ("S05", "D33", "trus", "А как же твои процессы? Как ты их одних оставила?"),
    ("S05", "D34", "shurik", "У меня целая команда, которая справится с любой задачей — от переводов до цифрового тенге! А сейчас главное — спасти моего друга!"),
    ("S05", "D35", "nina", "Шурик! Ты пришла меня спасти?"),
    ("S05", "D36", "shurik", "Конечно! Мы своих не бросаем! Мы — одна команда!"),

    # SCENE 6: 04:10 - 05:00 (48.0s budget incl. 10s closing titles -> total film 298.0s <= 300s!)
    ("S06", "D37", "byvaly", "Всё! Сдаёмся! Только не приводите к нам аудит, мы их боимся!"),
    ("S06", "D38", "nina", "Поздно! Аудит уже едет к вам!"),
    ("S06", "D39", "trus", "А можно без замечаний и штрафных санкций?"),
    ("S06", "D40", "shurik", "Нет! За похищение Нины вы ответите головой! Но если всё исправите до конца года — штрафов не будет!"),
    ("S06", "D41", "balbes", "А если не успеем?"),
    ("S06", "D42", "nina", "Тогда не получите тринадцатую зарплату и свой долгожданный KPI!"),
    ("S06", "D43", "shurik", "Коллеги, партнёры сопровождаются, переводы и платежи прошли без зависаний!"),
    ("S06", "D44", "nina", "Процессы работают!"),
    ("S06", "D45", "ensemble", "А год — закрыт! Ура! Мы всё закрыли и завершили! С Новым годом!"),
]

# Distinct Russian voice configurations (for accurate timing + fallback reference)
VOICE_MAP = {
    "narrator": ("ru-RU-DmitryNeural", "rubberband=pitch=0.94:tempo=1.02"),
    "byvaly":   ("ru-RU-DmitryNeural", "rubberband=pitch=0.89:tempo=1.00"),
    "nina":     ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.02:tempo=1.03"),
    "shurik":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=0.96:tempo=1.02"),
    "balbes":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.07:tempo=1.05"),
    "trus":     ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.11:tempo=1.04"),
    "sakhov":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=0.91:tempo=0.99"),
    "doctor":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.04:tempo=1.03"),
    "ensemble": ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.00:tempo=1.00"),
}

def ffprobe_dur(p: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(p)],
        capture_output=True, text=True, check=True
    )
    return float(r.stdout.strip())

async def synth_all():
    sem = asyncio.Semaphore(5)
    out_rows = []

    async def one(idx, sc, did, spk, txt):
        vname, rb = VOICE_MAP[spk]
        mp3 = V3 / "07_audio/timing_vo" / f"{idx:02d}_{sc}_{did}_{spk}.mp3"
        wav = V3 / "07_audio/timing_vo" / f"{idx:02d}_{sc}_{did}_{spk}.wav"
        async with sem:
            for attempt in range(3):
                try:
                    comm = edge_tts.Communicate(txt, vname)
                    await comm.save(str(mp3))
                    break
                except Exception:
                    await asyncio.sleep(0.8)
        af = (
            "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,"
            "areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB,areverse,"
            f"{rb},highpass=f=80,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=70"
        )
        subprocess.run(["ffmpeg", "-y", "-i", str(mp3), "-af", af, "-ar", "48000", "-ac", "2", str(wav)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        dur = ffprobe_dur(wav)
        return {"index": idx, "scene": sc, "dialogue_id": did, "speaker": spk, "duration_sec": round(dur, 2), "text": txt, "wav": str(wav.relative_to(ROOT))}

    res = await asyncio.gather(*[one(i + 1, *r) for i, r in enumerate(LINES)])
    res.sort(key=lambda x: x["index"])

    budgets = {"S01": 40.0, "S02": 45.0, "S03": 45.0, "S04": 50.0, "S05": 70.0, "S06": 48.0}
    summary = {}
    print("\n=== V3 DIALOGUE TIMING VALIDATION ===")
    for sc, bud in budgets.items():
        sl = [x for x in res if x["scene"] == sc]
        sp = round(sum(x["duration_sec"] for x in sl), 2)
        pauses = round(len(sl) * 0.55, 2)
        non_dlg = round(bud - (sp + pauses), 2)
        summary[sc] = {"budget_sec": bud, "lines": len(sl), "speech_sec": sp, "with_pauses_sec": round(sp + pauses, 2), "action_visual_headroom_sec": non_dlg}
        print(f"{sc}: budget={bud:4.1f}s | lines={len(sl):2d} | speech={sp:5.2f}s | w/pauses={sp+pauses:5.2f}s | visual/action/dance/titles headroom={non_dlg:+5.2f}s")

    print("\n=== PER-LINE DURATIONS ===")
    for x in res:
        print(f"  {x['scene']} {x['dialogue_id']} [{x['speaker']:8s}] {x['duration_sec']:4.2f}s : {x['text']}")

    (V3 / "07_audio" / "dialogue_timing_report_v3.json").write_text(
        json.dumps({"total_target_sec": 298.0, "scene_summary": summary, "lines": res}, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

asyncio.run(synth_all())
