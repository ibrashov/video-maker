import asyncio
import json
import subprocess
from pathlib import Path
import edge_tts

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
PROD = ROOT / "production"
VO_DIR = PROD / "08_audio" / "scratch_vo"
VO_DIR.mkdir(parents=True, exist_ok=True)

# Full 53-beat screenplay voiceover check (preserving 100% of jokes; documenting gender-verb fixes separately)
LINES = [
    # Scene 01 (0:00 - 0:30 = 30.0s budget)
    ("S01", "VO_01", "narrator", "2026 год… Год испытаний. Год новых задач.", 0.90, 0.94),
    ("S01", "VO_02", "narrator", "Год, когда даже самые сильные герои хотели поставить статус «Не беспокоить».", 0.90, 0.95),
    ("S01", "VO_03", "narrator", "Но они не знали… что самое страшное ещё впереди.", 0.88, 0.92),
    # Scene 02 (0:30 - 1:00 = 30.0s budget)
    ("S02", "TH_01", "thanos", "Я — Танос. Я собрал все камни бесконечности…", 0.82, 0.94),
    ("S02", "TH_02", "thanos", "Камень срочности! Камень согласования! Камень «мы отправили вчера»! Камень «у нас не работает»!", 0.82, 0.98),
    ("S02", "TH_03", "thanos", "И последний… самый могущественный… Камень «НУЖНО ДО КОНЦА ГОДА»!", 0.82, 0.94),
    ("S02", "TH_04", "thanos", "Ха-ха-ха! Один щелчок… И половина ваших задач перейдёт на следующий год!", 0.82, 0.96),
    # Scene 03 (1:00 - 1:25 = 25.0s budget)
    ("S03", "IM_01", "iron_man", "Если всё сломалось — это не повод паниковать. Это повод открыть ещё одну таблицу.", 0.98, 1.02),
    ("S03", "BW_01", "black_widow", "Партнёры на связи. Даже те, кто написал «срочно» в пятницу в семнадцать пятьдесят девять.", 1.02, 1.03),
    ("S03", "IM_02", "iron_man", "Сколько у нас времени?", 0.98, 1.00),
    ("S03", "BW_02", "black_widow", "До конца года?", 1.02, 1.00),
    ("S03", "TEAM_01", "iron_man", "Мстители… собираемся!", 0.99, 0.98),
    # Scene 04 (1:25 - 2:35 = 70.0s budget for 12 heroes)
    ("S04", "CA_01", "captain_america", "Порядок должен быть! Даже если задача пришла без заявки!", 0.96, 1.04),
    ("S04", "VI_01", "vision", "Я просчитала четырнадцать миллионов вариантов… В четырнадцати миллионах требуется дополнительное согласование.", 1.00, 1.05),
    ("S04", "DS_01", "doctor_strange", "Я видела будущее. В одном из вариантов задача закрывается с первого раза… Но это не наш вариант.", 0.99, 1.04),
    ("S04", "HU_01", "hulk", "СБОЙ?! ХАЛК… ИСПРАВИТ!", 0.88, 0.96),
    ("S04", "HE_01", "hawkeye", "Ошибка обнаружена. На ноль целых одну сотую. Я же говорила — проверяйте цифры!", 1.03, 1.05),
    ("S04", "SM_01", "spider_man", "Я ответил в чате! Написал письмо! Согласовал! А кто-нибудь вообще обедал сегодня?", 1.07, 1.08),
    ("S04", "TR_01", "thor", "Если партнёр говорит «не работает»… Я вызываю гром! И техподдержку!", 0.95, 1.03),
    ("S04", "LO_01", "loki", "Я могу убедить кого угодно… Даже партнёра, который уже трижды отказался. Правда, иногда приходится использовать магию… И дополнительное соглашение.", 1.02, 1.06),
    ("S04", "SL_01", "star_lord", "Главное в работе с партнёрами — позитив! Даже если ты уже сорок шесть минут слушаешь: «Соединение с абонентом…»", 1.04, 1.05),
    ("S04", "RK_01", "rocket", "Вы сломали систему? Не переживайте. Я тоже не знаю, что это за кнопка… Но сейчас узнаем!", 1.14, 1.08),
    ("S04", "SW_01", "scarlet_witch", "Реальность меняется… Тариф меняется… Но задача почему-то всё равно остаётся открытой!", 0.98, 1.04),
    ("S04", "CM_01", "captain_marvel", "Если всё совсем плохо… Зовите меня. Я закрываю даже то, что уже перенесли на следующий год!", 1.00, 1.04),
    # Scene 05 (2:35 - 3:25 = 50.0s budget)
    ("S05", "TH_05", "thanos", "А теперь… Моя финальная атака! Триста новых задач! Сорок семь срочных! Восемнадцать без исполнителя! Двенадцать без описания! И все… в копию руководителям!", 0.82, 0.99),
    ("S05", "SM_02", "spider_man", "О нет… Он поставил всех в копию!", 1.07, 1.05),
    ("S05", "DS_02", "doctor_strange", "Я видела это… Это худший сценарий из всех возможных!", 0.99, 1.04),
    ("S05", "RK_02", "rocket", "Кто вообще создал эти задачи?!", 1.14, 1.06),
    ("S05", "LO_02", "loki", "Не смотрите на меня. Я только добавила пару комментариев.", 1.02, 1.04),
    ("S05", "HU_02", "hulk", "ХАЛК… НЕ ЛЮБИТ… КОПИЮ!", 0.88, 0.95),
    ("S05", "TH_06", "thanos", "Вы проиграли! Год не закрыть! Никогда!", 0.82, 0.95),
    # Scene 06 (3:25 - 4:10 = 45.0s budget)
    ("S06", "IM_03", "iron_man", "У нас есть процессы!", 0.98, 1.03),
    ("S06", "BW_03", "black_widow", "У нас есть партнёры!", 1.02, 1.03),
    ("S06", "CA_02", "captain_america", "У нас есть порядок!", 0.96, 1.03),
    ("S06", "VI_02", "vision", "У нас есть логика!", 1.00, 1.03),
    ("S06", "DS_03", "doctor_strange", "У нас есть решение!", 0.99, 1.03),
    ("S06", "TR_02", "thor", "У нас есть сила!", 0.95, 1.03),
    ("S06", "LO_03", "loki", "И запасной план!", 1.02, 1.04),
    ("S06", "RK_03", "rocket", "И вообще, кто-нибудь выключил уведомления?!", 1.14, 1.07),
    ("S06", "SW_02", "scarlet_witch", "Меняем реальность!", 0.98, 1.03),
    ("S06", "CM_02", "captain_marvel", "Спасаем год!", 1.00, 1.03),
    ("S06", "HE_02", "hawkeye", "Цель обнаружена!", 1.03, 1.04),
    ("S06", "SM_03", "spider_man", "Все задачи — в работу!", 1.07, 1.05),
    ("S06", "SL_02", "star_lord", "А после — на корпоратив!", 1.04, 1.04),
    ("S06", "HU_03", "hulk", "ЗАКРЫВАЕМ ГОД!!!", 0.88, 0.96),
    # Scene 07 (4:10 - 4:35 = 25.0s budget)
    ("S07", "TH_07", "thanos", "А почему я теперь ответственный за эту задачу?", 0.84, 1.00),
    ("S07", "BW_04", "black_widow", "Потому что ты её создал.", 1.02, 1.02),
    ("S07", "IM_04", "iron_man", "И срок исполнения — вчера.", 0.98, 1.00),
    ("S07", "TH_08", "thanos", "Я… неизбежен?", 0.84, 0.94),
    ("S07", "RK_04", "rocket", "Нет. Ты просто исполнитель!", 1.14, 1.05),
    # Scene 08 (4:35 - 4:50 = 15.0s budget)
    ("S08", "VO_04", "narrator", "Настоящая сила не в суперспособностях — она в команде. В тех, кто поддерживает, решает, помогает и всегда рядом.", 0.91, 1.04),
    ("S08", "VO_05", "narrator", "Две дирекции. Одна команда. Один год позади — и целая вселенная впереди!", 0.91, 1.03),
    ("S08", "TEAM_02", "iron_man", "С НОВЫМ ГОДОМ, МСТИТЕЛИ ЦОС!", 0.99, 0.98),
]

# Also measure verbatim S08 VO_04 without slight compression
S08_VERBATIM = "Настоящая сила не в суперспособностях. Она в команде. В тех, кто поддерживает. Кто решает. Кто помогает. Кто всегда рядом. Две дирекции. Одна команда. Один год позади. И целая вселенная впереди!"

MALE_CHARS = {"narrator", "thanos", "spider_man", "rocket"}

def ffprobe_dur(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True
    )
    return float(r.stdout.strip())

async def synth_clean(text: str, voice: str, out_mp3: Path):
    if out_mp3.exists() and out_mp3.stat().st_size > 1000:
        return
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(text, voice)
            await comm.save(str(out_mp3))
            if out_mp3.exists() and out_mp3.stat().st_size > 500:
                return
        except Exception:
            await asyncio.sleep(0.6 * (attempt + 1))
    # Fallback voice
    alt = "ru-RU-SvetlanaNeural" if voice == "ru-RU-DmitryNeural" else "ru-RU-DmitryNeural"
    comm = edge_tts.Communicate(text, alt)
    await comm.save(str(out_mp3))

async def main():
    results = []
    sem = asyncio.Semaphore(3)

    async def process_line(idx, scene, lid, char_id, text, pitch_mul, tempo_mul):
        voice = "ru-RU-DmitryNeural" if char_id in MALE_CHARS else "ru-RU-SvetlanaNeural"
        out_mp3 = VO_DIR / f"{idx:02d}_{scene}_{lid}_{char_id}.mp3"
        out_wav = VO_DIR / f"{idx:02d}_{scene}_{lid}_{char_id}.wav"
        async with sem:
            await synth_clean(text, voice, out_mp3)
            await asyncio.sleep(0.15)
        af = (
            "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,"
            "areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB,areverse,"
            f"rubberband=pitch={pitch_mul:.2f}:tempo={tempo_mul:.2f},highpass=f=80,"
            "acompressor=threshold=-18dB:ratio=2.5:attack=8:release=80,volume=1.25"
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(out_mp3), "-af", af, "-ar", "48000", "-ac", "2", str(out_wav)],
            capture_output=True, check=True
        )
        dur = ffprobe_dur(out_wav)
        return {
            "index": idx, "scene": scene, "line_id": lid, "character": char_id,
            "voice": voice, "pitch": pitch_mul, "tempo": tempo_mul,
            "speech_sec": round(dur, 2), "text": text,
            "wav_path": str(out_wav.relative_to(ROOT))
        }

    for i, row in enumerate(LINES):
        res = await process_line(i + 1, *row)
        results.append(res)

    # Also test verbatim S08 narrator
    s08_verb_mp3 = VO_DIR / "S08_verbatim_check.mp3"
    s08_verb_wav = VO_DIR / "S08_verbatim_check.wav"
    await synth_clean(S08_VERBATIM, "ru-RU-DmitryNeural", s08_verb_mp3)
    subprocess.run([
        "ffmpeg", "-y", "-i", str(s08_verb_mp3),
        "-af", "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB,areverse,rubberband=pitch=0.91:tempo=1.00",
        "-ar", "48000", "-ac", "2", str(s08_verb_wav)
    ], capture_output=True, check=True)
    s08_verb_dur = round(ffprobe_dur(s08_verb_wav), 2)

    SCENE_BUDGETS = {
        "S01": (30.0, 0.8),
        "S02": (30.0, 0.7),
        "S03": (25.0, 0.6),
        "S04": (70.0, 0.45),
        "S05": (50.0, 0.55),
        "S06": (45.0, 0.35),
        "S07": (25.0, 0.55),
        "S08": (15.0, 0.40),
    }
    summary = {}
    total_speech = 0.0
    total_with_pauses = 0.0
    for sc, (bud, pause_per_line) in SCENE_BUDGETS.items():
        sc_lines = [r for r in results if r["scene"] == sc]
        sp = round(sum(r["speech_sec"] for r in sc_lines), 2)
        wp = round(sp + len(sc_lines) * pause_per_line, 2)
        total_speech += sp
        total_with_pauses += wp
        summary[sc] = {
            "budget_sec": bud,
            "line_count": len(sc_lines),
            "pure_speech_sec": sp,
            "est_dialogue_with_pauses_sec": wp,
            "action_and_sfx_breathing_room_sec": round(bud - wp, 2)
        }

    report = {
        "total_budget_sec": 290.0,
        "total_pure_speech_sec": round(total_speech, 2),
        "total_dialogue_with_pauses_sec": round(total_with_pauses, 2),
        "s08_verbatim_narrator_sec": s08_verb_dur,
        "scene_summary": summary,
        "lines": results
    }
    out_json = PROD / "08_audio" / "scratch_vo_timing_report.json"
    out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== FULL FILM SCRATCH VO TIMING AUDIT ===")
    print(f"Total film budget: 290.0s | Pure speech: {total_speech:.2f}s | Speech+pauses: {total_with_pauses:.2f}s | S08 verbatim narrator alone: {s08_verb_dur:.2f}s")
    for sc, s in summary.items():
        print(f"  {sc}: budget={s['budget_sec']:4.1f}s | lines={s['line_count']:2d} | speech={s['pure_speech_sec']:5.2f}s | w/pauses={s['est_dialogue_with_pauses_sec']:5.2f}s | action/SFX room={s['action_and_sfx_breathing_room_sec']:+5.2f}s")
    print("\n=== SCENE 04 PER-HERO TIMING (target 4-6s per hero, 70s total) ===")
    for r in [x for x in results if x["scene"] == "S04"]:
        print(f"  {r['line_id']} ({r['character']:16s}): {r['speech_sec']:4.2f}s | {r['text']}")
    print("\n=== SCENE 08 TIMING (target 15s total including final title!) ===")
    for r in [x for x in results if x["scene"] == "S08"]:
        print(f"  {r['line_id']} ({r['character']:16s}): {r['speech_sec']:4.2f}s | {r['text']}")

if __name__ == "__main__":
    asyncio.run(main())
