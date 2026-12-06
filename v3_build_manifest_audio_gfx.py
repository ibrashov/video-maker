# -*- coding: utf-8 -*-
import asyncio
import csv
import json
import math
import shutil
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.io import wavfile
import edge_tts

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"
SRC_CAST = ROOT / "bcc-new-script"
SANDBOX_UPLOADS = Path(r"C:\Users\Ануар\.gemini\antigravity\brain\f0142baf-8108-45f6-9cab-70d50daf88fc\browser_sandbox\uploads")
SANDBOX_REFS = Path(r"C:\Users\Ануар\.gemini\antigravity\brain\f0142baf-8108-45f6-9cab-70d50daf88fc\browser_sandbox\references")
FLOW_STAGE = V3 / "UPLOAD_TO_FLOW_V3"

for p in (SANDBOX_UPLOADS, SANDBOX_REFS, FLOW_STAGE):
    p.mkdir(parents=True, exist_ok=True)

W, H, FPS, SR = 1920, 1080, 24, 48000

# 1. Stage sanitized character references with single-segment ASCII filenames for browser upload & Flow
STAGE_MAP = {}
for cid in ["nina", "shurik", "byvaly", "balbes", "trus", "sakhov", "doctor"]:
    san_face = V3 / "03_references_sanitized" / f"{cid}_face_anchor_sanitized.jpg"
    port = SRC_CAST / cid / "01_portrait.jpg"
    full = SRC_CAST / cid / "02_full_body.jpg"
    for tag, src_p in [("face", san_face), ("portrait", port), ("fullbody", full)]:
        fname = f"ref_{cid}_{tag}.jpg"
        for dst_dir in (SANDBOX_UPLOADS, SANDBOX_REFS, FLOW_STAGE):
            shutil.copy2(src_p, dst_dir / fname)
        STAGE_MAP[f"{cid}_{tag}"] = fname

# Also stage approved vintage poster style reference (cropped/resized cleanly for style inspiration)
shutil.copy2(ROOT / "poster.jpeg", SANDBOX_UPLOADS / "ref_vintage_poster_style.jpg")
shutil.copy2(ROOT / "poster.jpeg", FLOW_STAGE / "ref_vintage_poster_style.jpg")
print(f"Staged {len(STAGE_MAP) + 1} reference images into browser_sandbox/uploads and UPLOAD_TO_FLOW_V3.")

# 2. Sequential Resilient Dialogue Synthesis & Exact Timing Measurement
LINES = [
    ("S01", "D01", "narrator", "Каждый день Нина отправлялась на работу из Фабричного посёлка. Её путь был нелёгким: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"),
    ("S01", "D02", "nina", "Так… комиссии проверены, карточки клиентов обработаны, сейфы учтены… АИС ОИП работает! Ну всё, можно ехать на работу!"),
    ("S01", "D03", "nina", "Да, коллеги! Я уже в пути! Нет, я не могу согласовать заявку за рулём! Нет, я не могу закрыть тикет голосом!"),
    ("S01", "D04", "byvaly", "Нина! Нам срочно нужно тебя похитить! Товарищ Сахов в тебя безумно влюблён, и ты нужна, чтобы решить его проблемы!"),
    ("S01", "D05", "nina", "У вас что, своих нет? Без меня и так хватает людей!"),
    ("S01", "D06", "balbes", "Есть… но они у нас процессы не запускают, а только обсуждают, пьют кофе и болтают целый день!"),

    ("S02", "D07", "doctor", "Шурик, что тебя беспокоит?"),
    ("S02", "D08", "shurik", "Всё зависло, платежи задерживаются, а ситуация возникла в самый конец года!"),
    ("S02", "D09", "doctor", "Не нервничай, всё уладится!"),
    ("S02", "D10", "shurik", "Они сначала пишут на почту, потом звонят, потом пишут в Ватсап, а потом спрашивают, почему мы не ответили в Ватсап! Тут со всех сторон прилетает!"),
    ("S02", "D11", "doctor", "Ясно, случай тяжёлый! Терпения тебе и сил — главное не нервничай, всё решится!"),
    ("S02", "D12", "shurik", "Нина?! Похищена?! Я должна её спасти!"),
    ("S02", "D13", "doctor", "Тебе не стоит идти одной! У вас текучка, без тебя всё завалится!"),
    ("S02", "D14", "shurik", "Работа подождёт! Коллега — нет, она мой лучший друг!"),
    ("S02", "D15", "doctor", "Вернись! У вас ещё семьдесят восемь необработанных обращений!"),

    ("S03", "D16", "byvaly", "Нина, мы хотим, чтобы вы перешли к нам! У нас перспективы, развитие, карьера!"),
    ("S03", "D17", "nina", "Ни за что! Я своих никогда не бросаю!"),
    ("S03", "D18", "balbes", "Какие ещё свои? У нас лучше, чем у вас!"),
    ("S03", "D19", "nina", "А как же мои процессы? Обработка счетов, электронные каналы, РГУ — они же без меня встанут!"),
    ("S03", "D20", "trus", "Спросим у соседнего отдела!"),
    ("S03", "D21", "sakhov", "Нина, я без тебя не могу жить! Прошу, переходи ко мне — я тебе все условия сделаю!"),
    ("S03", "D22", "nina", "Вы не банк… вы воры! Вы смотрите только на свою выгоду, а хочет человек или нет — вам всё равно! Я ни за что к вам не перейду!"),
    ("S03", "D23", "byvaly", "Вот поэтому мы вас и похитили! Нам нужна система и ваш ум!"),

    ("S04", "D24", "byvaly", "Нина, может, продемонстрируете ваши способности? Покажете, что умеете — потанцуем?"),
    ("S04", "D25", "nina", "С удовольствием! Только не мешайте. Это высшая операционная магия!"),
    ("S04", "D26", "nina", "Ну что, освоили?"),
    ("S04", "D27", "balbes", "Нет… но заявку на обучение уже создали!"),

    ("S05", "D28", "shurik", "Всем здравствуйте! Где Нина? Где ваш товарищ Сахов?"),
    ("S05", "D29", "byvaly", "А вы кто?"),
    ("S05", "D30", "shurik", "Шурик. Я пришла, чтобы спасти свою Нину!"),
    ("S05", "D31", "balbes", "И как ты собираешься её спасти? Ты одна, с одной папкой в руке!"),
    ("S05", "D32", "shurik", "Конечно! Один в поле не воин, но со мной всегда те, кто готов помочь!"),
    ("S05", "D33", "trus", "А как же твои процессы? Как ты их одних оставила?"),
    ("S05", "D34", "shurik", "У меня целая команда, которая справится с любой задачей — от переводов до цифрового тенге! А сейчас главное — спасти моего друга!"),
    ("S05", "D35", "nina", "Шурик! Ты пришла меня спасти?"),
    ("S05", "D36", "shurik", "Конечно! Мы своих не бросаем! Мы — одна команда!"),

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

VOICE_MAP = {
    "narrator": ("ru-RU-DmitryNeural", "rubberband=pitch=0.94:tempo=1.02"),
    "byvaly":   ("ru-RU-DmitryNeural", "rubberband=pitch=0.89:tempo=1.02"),
    "nina":     ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.02:tempo=1.04"),
    "shurik":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=0.96:tempo=1.03"),
    "balbes":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.07:tempo=1.05"),
    "trus":     ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.12:tempo=1.04"),
    "sakhov":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=0.90:tempo=1.01"),
    "doctor":   ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.05:tempo=1.04"),
    "ensemble": ("ru-RU-SvetlanaNeural", "rubberband=pitch=1.00:tempo=1.02"),
}

def ffprobe_dur(p: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(p)],
        capture_output=True, text=True, check=True
    )
    return float(r.stdout.strip())

async def synth_dialogue():
    res = []
    for idx, (sc, did, spk, txt) in enumerate(LINES, 1):
        vname, rb = VOICE_MAP[spk]
        mp3 = V3 / "07_audio/timing_vo" / f"{idx:02d}_{sc}_{did}_{spk}.mp3"
        wav = V3 / "07_audio/timing_vo" / f"{idx:02d}_{sc}_{did}_{spk}.wav"
        if not wav.exists() or wav.stat().st_size < 1000:
            ok = False
            for attempt in range(3):
                try:
                    v_try = vname if attempt < 2 else "ru-RU-SvetlanaNeural"
                    comm = edge_tts.Communicate(txt, v_try)
                    await comm.save(str(mp3))
                    if mp3.exists() and mp3.stat().st_size > 500:
                        ok = True
                        break
                except Exception:
                    await asyncio.sleep(1.5 * (attempt + 1))
            if not ok:
                sapi_wav = mp3.with_suffix(".sapi.wav")
                safe_t = txt.replace("'", "''")
                ps_cmd = (
                    "Add-Type -AssemblyName System.Speech; "
                    "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                    f"$s.SetOutputToWaveFile('{sapi_wav}'); "
                    f"$s.Speak('{safe_t}'); $s.Dispose()"
                )
                subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=True)
                subprocess.run(["ffmpeg", "-y", "-i", str(sapi_wav), str(mp3)],
                               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

            af = (
                "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,"
                "areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB,areverse,"
                f"{rb},highpass=f=80,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=70"
            )
            subprocess.run(["ffmpeg", "-y", "-i", str(mp3), "-af", af, "-ar", "48000", "-ac", "2", str(wav)],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            await asyncio.sleep(0.55)
        dur = ffprobe_dur(wav)
        res.append({"index": idx, "scene": sc, "dialogue_id": did, "speaker": spk, "duration_sec": round(dur, 2), "text": txt, "wav": str(wav.relative_to(ROOT))})

    budgets = {"S01": 40.0, "S02": 45.0, "S03": 45.0, "S04": 50.0, "S05": 70.0, "S06": 48.5}
    summary = {}
    print("=== DIALOGUE TIMING SUMMARY ===")
    for sc, bud in budgets.items():
        sl = [x for x in res if x["scene"] == sc]
        sp = round(sum(x["duration_sec"] for x in sl), 2)
        pauses = round(len(sl) * 0.45, 2)
        headroom = round(bud - (sp + pauses), 2)
        summary[sc] = {"budget_sec": bud, "lines": len(sl), "speech_sec": sp, "with_pauses_sec": round(sp + pauses, 2), "visual_action_headroom_sec": headroom}
        print(f"  {sc}: budget={bud:4.1f}s | speech={sp:5.2f}s | w/pauses={sp+pauses:5.2f}s | non-dlg headroom={headroom:+5.2f}s")

    (V3 / "07_audio" / "dialogue_timing_report_v3.json").write_text(
        json.dumps({"total_target_sec": 298.5, "scene_summary": summary, "lines": res}, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    return {x["dialogue_id"]: x for x in res}

dlg_map = asyncio.run(synth_dialogue())

# 3. Synthesize Original 1960s Comedy Soundtrack, Coherent 132-BPM Dance Twist, Room Tones & Foley SFX
def save_wav(path: Path, arr: np.ndarray, peak_target: float = 0.88):
    arr = np.asarray(arr, dtype=np.float32)
    if arr.ndim == 1:
        arr = np.stack([arr, arr], axis=1)
    pk = float(np.max(np.abs(arr))) + 1e-9
    arr = arr * (peak_target / pk)
    wavfile.write(str(path), SR, (arr * 32767).astype(np.int16))

def note_wave(freq: float, dur: float, timbre: str = "brass") -> np.ndarray:
    n = max(1, int(dur * SR))
    t = np.linspace(0, dur, n, endpoint=False)
    att = np.clip(t / 0.018, 0, 1)
    if timbre == "bass":
        dec = np.exp(-3.2 * t)
        w = 0.75 * np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t)
    elif timbre == "organ":
        dec = np.exp(-1.1 * t)
        w = 0.55 * np.sin(2 * np.pi * freq * t) + 0.30 * np.sin(4 * np.pi * freq * t) + 0.15 * np.sin(6 * np.pi * freq * t)
    elif timbre == "guitar":
        dec = np.exp(-4.5 * t)
        w = 0.50 * np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(4 * np.pi * freq * t) + 0.15 * np.sin(6 * np.pi * freq * t)
    else:  # brass
        dec = np.exp(-1.4 * t)
        w = 0.50 * np.sin(2 * np.pi * freq * t) + 0.28 * np.sin(4 * np.pi * freq * t) + 0.14 * np.sin(6 * np.pi * freq * t) + 0.08 * np.sin(8 * np.pi * freq * t)
    return (w * att * dec).astype(np.float32)

def build_retro_track(dur_s: float, bpm: float, root_hz: float, mode: str, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    total = int(dur_s * SR)
    L = np.zeros(total, dtype=np.float32)
    R = np.zeros(total, dtype=np.float32)
    beat_s = 60.0 / bpm
    n_beats = int(dur_s / beat_s)

    scale = [1.0, 9/8, 5/4, 4/3, 3/2, 5/3, 15/8, 2.0] if mode != "minor" else [1.0, 9/8, 6/5, 4/3, 3/2, 8/5, 9/5, 2.0]
    melody_deg = [0, 2, 4, 5, 4, 2, 1, 0, 2, 4, 7, 5, 4, 2, 1, 0]

    for b in range(n_beats):
        t0 = int(b * beat_s * SR)
        # Walking upright bass on every beat
        bass_deg = [0, 2, 4, 2][b % 4]
        bw = note_wave(root_hz * scale[bass_deg] * 0.5, beat_s * 0.92, "bass") * 0.36
        e0 = min(total, t0 + len(bw))
        L[t0:e0] += bw[:e0 - t0]
        R[t0:e0] += bw[:e0 - t0]

        # Off-beat surf/twist guitar & tambourine chop on "&" of each beat
        off = t0 + int(0.5 * beat_s * SR)
        if off < total:
            gw = (note_wave(root_hz * 2.0, beat_s * 0.38, "guitar") + note_wave(root_hz * 2.0 * scale[2], beat_s * 0.38, "guitar")) * 0.18
            eg = min(total, off + len(gw))
            L[off:eg] += gw[:eg - off] * 1.1
            R[off:eg] += gw[:eg - off] * 0.8
            # Tambourine shimmer
            tl = min(int(0.09 * SR), total - off)
            tamb = rng.normal(0, 0.08, tl).astype(np.float32) * np.exp(-np.linspace(0, 8, tl)).astype(np.float32)
            L[off:off + tl] += tamb * 0.8
            R[off:off + tl] += tamb * 1.1

        # Snare/kick pulse for twist & chase
        if b % 2 == 1:
            sl = min(int(0.10 * SR), total - t0)
            st = np.linspace(0, sl / SR, sl, endpoint=False)
            sn = (0.18 * rng.normal(0, 1, sl) + 0.14 * np.sin(2 * np.pi * 165 * st)) * np.exp(-16 * st)
            L[t0:t0 + sl] += sn.astype(np.float32)
            R[t0:t0 + sl] += sn.astype(np.float32)
        else:
            kl = min(int(0.11 * SR), total - t0)
            kt = np.linspace(0, kl / SR, kl, endpoint=False)
            kk = 0.28 * np.sin(2 * np.pi * (95 * np.exp(-18 * kt) + 48) * kt) * np.exp(-12 * kt)
            L[t0:t0 + kl] += kk.astype(np.float32)
            R[t0:t0 + kl] += kk.astype(np.float32)

        # Bright 1960s combo organ / brass motif
        mdeg = melody_deg[b % len(melody_deg)]
        mw = note_wave(root_hz * 2.0 * scale[mdeg], beat_s * 0.82, "organ" if mode == "twist" else "brass") * 0.22
        em = min(total, t0 + len(mw))
        L[t0:em] += mw[:em - t0] * 0.85
        R[t0:em] += mw[:em - t0] * 1.12

    fade_n = min(int(0.6 * SR), total // 6)
    fade_in = np.linspace(0, 1, fade_n, dtype=np.float32)
    fade_out = np.linspace(1, 0, fade_n, dtype=np.float32)
    L[:fade_n] *= fade_in; R[:fade_n] *= fade_in
    L[-fade_n:] *= fade_out; R[-fade_n:] *= fade_out
    return np.stack([L, R], axis=1)

MUS_DIR = V3 / "07_audio/music"
AMB_DIR = V3 / "07_audio/ambience"
SFX_DIR = V3 / "07_audio/sfx"

save_wav(MUS_DIR / "mx_01_morning_road.wav", build_retro_track(42.0, 124.0, 146.83, "major", 101), 0.82)
save_wav(MUS_DIR / "mx_02_office_rush.wav", build_retro_track(47.0, 128.0, 164.81, "minor", 102), 0.78)
save_wav(MUS_DIR / "mx_03_kidnappers_hq.wav", build_retro_track(47.0, 108.0, 130.81, "minor", 103), 0.75)
# Scene 4 Coherent 132-BPM Original Retro-Twist Dance Soundtrack (36.0s, exact beat = 0.4545s)
save_wav(MUS_DIR / "mx_04_nina_dance_twist.wav", build_retro_track(36.0, 132.0, 174.61, "twist", 104), 0.90)
save_wav(MUS_DIR / "mx_05_rescue_chase.wav", build_retro_track(72.0, 138.0, 146.83, "major", 105), 0.85)
save_wav(MUS_DIR / "mx_06_finale_celebration.wav", build_retro_track(52.0, 130.0, 196.00, "twist", 106), 0.90)

# Continuous Room Tones (zero digital dropouts!)
rng_s = np.random.default_rng(2026)
for name, freq_lo, dur_a in [
    ("amb_mountain_morning.wav", 180.0, 45.0),
    ("amb_bcc_office.wav", 120.0, 50.0),
    ("amb_kidnappers_hq.wav", 95.0, 175.0),
    ("amb_festive_hall.wav", 130.0, 55.0),
]:
    na = int(dur_a * SR)
    noise = np.convolve(rng_s.normal(0, 0.018, na), np.ones(140) / 140.0, mode="same").astype(np.float32)
    hum = (0.004 * np.sin(2 * np.pi * freq_lo * np.linspace(0, dur_a, na, endpoint=False))).astype(np.float32)
    save_wav(AMB_DIR / name, noise + hum, 0.16)

# Crisp Foley & Comedic SFX
def make_sfx():
    # WhatsApp / Smartphone crisp two-tone chime
    t = np.linspace(0, 0.7, int(0.7 * SR), endpoint=False)
    wa = np.zeros_like(t)
    m1 = t < 0.22
    m2 = (t >= 0.18) & (t < 0.65)
    wa[m1] += 0.5 * np.sin(2 * np.pi * 880 * t[m1]) * np.exp(-9 * t[m1])
    wa[m2] += 0.6 * np.sin(2 * np.pi * 1174.66 * (t[m2] - 0.18)) * np.exp(-6 * (t[m2] - 0.18))
    save_wav(SFX_DIR / "sfx_whatsapp_ping.wav", wa, 0.80)

    # Office phone ring
    t2 = np.linspace(0, 1.8, int(1.8 * SR), endpoint=False)
    ring = ((np.sin(2 * np.pi * 440 * t2) + 0.6 * np.sin(2 * np.pi * 480 * t2)) * ((t2 % 0.12) < 0.06) * (t2 < 1.3)).astype(np.float32)
    save_wav(SFX_DIR / "sfx_phone_ring.wav", ring, 0.55)

    # Papers flutter scatter
    t3 = np.linspace(0, 1.6, int(1.6 * SR), endpoint=False)
    pap = np.zeros_like(t3)
    for pt in np.linspace(0.05, 1.1, 14):
        idx = int(pt * SR)
        ln = min(int(0.08 * SR), len(t3) - idx)
        pap[idx:idx + ln] += rng_s.normal(0, 0.4, ln) * np.exp(-np.linspace(0, 10, ln))
    save_wav(SFX_DIR / "sfx_papers_scatter.wav", pap, 0.70)

    # Comedic boing / cord tangle
    t4 = np.linspace(0, 1.1, int(1.1 * SR), endpoint=False)
    boing = np.sin(2 * np.pi * (160 + 90 * np.sin(2 * np.pi * 11 * t4)) * t4) * np.exp(-3.2 * t4)
    save_wav(SFX_DIR / "sfx_cord_tangle.wav", boing, 0.65)

    # Soft chair thud
    t5 = np.linspace(0, 0.6, int(0.6 * SR), endpoint=False)
    thud = (0.7 * np.sin(2 * np.pi * 78 * np.exp(-10 * t5) * t5) + 0.3 * rng_s.normal(0, 1, len(t5))) * np.exp(-12 * t5)
    save_wav(SFX_DIR / "sfx_chair_thud.wav", thud, 0.72)

make_sfx()
print("Synthesized 6 original 1960s music cues, 4 room-tone beds, and 5 foley SFX files.")

# 4. Render Deterministic 1080p Russian Banking Graphics, Overlays & Title Cards (06_graphics/)
GFX = V3 / "06_graphics"
FONTS = {
    "bold": r"C:\Windows\Fonts\segoeuib.ttf",
    "reg": r"C:\Windows\Fonts\segoeui.ttf",
    "mono": r"C:\Windows\Fonts\consolab.ttf",
    "impact": r"C:\Windows\Fonts\impact.ttf",
    "serif_b": r"C:\Windows\Fonts\georgiab.ttf",
}
def fnt(k, sz): return ImageFont.truetype(FONTS[k], sz)

def draw_bcc_star_logo(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color=(248, 224, 146)):
    # Stylized geometric triangle emblem matching approved poster folder emblem
    for scale, width in [(1.0, 6), (0.50, 4)]:
        pts = [(cx + r * scale * math.cos(math.radians(-90 + i * 120)),
                cy + r * scale * math.sin(math.radians(-90 + i * 120))) for i in range(3)]
        d.polygon(pts, outline=color, width=width)

def encode_png_zoom(png_path: Path, mp4_path: Path, dur_s: float, zoom_expr: str = "1.00+on*0.0006"):
    frames = int(round(dur_s * FPS))
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(png_path), "-t", f"{dur_s:.3f}",
        "-vf", (
            f"scale=2560:1440,zoompan=z='{zoom_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s=1920x1080:fps=24,noise=alls=3:allf=t+u,format=yuv420p"
        ),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "24",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(mp4_path)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 4A. Transparent Opening Poster Cyrillic Title Overlay (applied over 7-character Nano Banana Pro poster!)
poster_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
pod = ImageDraw.Draw(poster_ov)
# Top warm vintage banner ribbon
pod.rounded_rectangle([90, 28, W - 90, 210], radius=18, fill=(246, 236, 208, 236), outline=(196, 32, 28, 255), width=6)
draw_bcc_star_logo(pod, 156, 119, 38, color=(16, 108, 72, 255))
pod.text((216, 44), "БАНК ЦЕНТРКРЕДИТ  •  ДИРЕКЦИЯ ОПЕРАЦИОННЫХ ПРОЦЕССОВ И СОПРОВОЖДЕНИЯ ПАРТНЕРОВ", font=fnt("bold", 23), fill=(22, 48, 82, 255))
pod.text((216, 82), "КАВКАЗСКАЯ ПЛЕННИЦА: ОПЕРАЦИЯ «СПАСТИ НИНУ»", font=fnt("impact", 58), fill=(196, 28, 26, 255))
pod.text((216, 156), "НОВОГОДНЯЯ ПРИКЛЮЧЕНЧЕСКАЯ КОМЕДИЯ", font=fnt("serif_b", 26), fill=(16, 108, 72, 255))
poster_ov.save(GFX / "OV_00_opening_title_banner.png")

# 4B. S01_03 Transparent Checklist HUD Overlay (Комиссии, Карточки клиентов, Сейфы, АИС ОИП, Тарифы)
chk_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(chk_ov)
cd.rounded_rectangle([1260, 70, 1850, 430], radius=18, fill=(20, 40, 38, 224), outline=(244, 206, 104, 255), width=4)
cd.text((1292, 92), "ЧЕК-ЛИСТ НИНЫ (БЦК):", font=fnt("bold", 26), fill=(255, 224, 122, 255))
for i, item in enumerate(["Комиссии — проверены", "Карточки клиентов — ОК", "Сейфы и тарифы — учтены", "АИС ОИП — работает!"]):
    yy = 150 + i * 64
    cd.line([(1296, yy + 16), (1308, yy + 28), (1326, yy + 6)], fill=(112, 248, 168, 255), width=5)
    cd.text((1344, yy), item, font=fnt("bold", 25), fill=(246, 250, 246, 255))
chk_ov.save(GFX / "OV_S01_nina_checklist.png")

# 4C. S01_08 Kidnapped Vintage Cinema Title Card («ПОХИЩЕНА В ИНТЕРЕСАХ ДРУГОГО БАНКА»)
kid_img = Image.new("RGB", (W, H), (176, 26, 24))
kd = ImageDraw.Draw(kid_img)
kd.rectangle([42, 42, W - 42, H - 42], outline=(248, 232, 190), width=10)
kd.rectangle([70, 70, W - 70, H - 70], fill=(244, 232, 204), outline=(22, 46, 82), width=5)
for txt, fo, yp, col in [
    ("ЧРЕЗВЫЧАЙНОЕ ПРОИСШЕСТВИЕ НА ТРАССЕ!", fnt("bold", 34), 210, (22, 46, 82)),
    ("ПОХИЩЕНА", fnt("impact", 148), 310, (196, 26, 24)),
    ("В ИНТЕРЕСАХ «ДРУГОГО БАНКА»!", fnt("impact", 84), 515, (22, 46, 82)),
    ("Операционные процессы, РГУ и электронные каналы под угрозой!", fnt("serif_b", 36), 695, (68, 42, 32)),
]:
    bb = kd.textbbox((0, 0), txt, font=fo)
    kd.text(((W - (bb[2] - bb[0])) // 2, yp), txt, font=fo, fill=col)
kid_img.save(GFX / "S01_08_kidnapped_card.png")
encode_png_zoom(GFX / "S01_08_kidnapped_card.png", GFX / "S01_08_kidnapped_card.mp4", 2.6, "1.05-on*0.0012")

# 4D. S02_01 Office Storm Transparent Popups («СРОЧНО», «ПОВТОРНО», «ПРОСИМ УСКОРИТЬ», «ГДЕ СТАТУС?», «Всё зависло, всё застряло»)
off_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(off_ov)
badges = [
    (68, 68, "СРОЧНО! ПЛАТЕЖИ И ПЕРЕВОДЫ", (198, 32, 30, 232)),
    (68, 158, "ПОВТОРНО: ПРОСИМ УСКОРИТЬ!", (212, 118, 22, 232)),
    (1280, 68, "ГДЕ СТАТУС? ЦИФРОВОЙ ТЕНГЕ", (24, 78, 148, 232)),
    (1210, 158, "ВСЁ ЗАВИСЛО, ВСЁ ЗАСТРЯЛО!", (176, 28, 56, 232)),
]
for bx, by, btxt, bcol in badges:
    bb = od.textbbox((0, 0), btxt, font=fnt("bold", 26))
    bw = (bb[2] - bb[0]) + 48
    od.rounded_rectangle([bx, by, bx + bw, by + 66], radius=14, fill=bcol, outline=(255, 242, 190, 255), width=3)
    od.text((bx + 24, by + 16), btxt, font=fnt("bold", 26), fill=(255, 255, 255, 255))
off_ov.save(GFX / "OV_S02_office_alerts.png")

# 4E. S02_06 WhatsApp Notification Screen Insert (2.5s)
wa_img = Image.new("RGB", (W, H), (24, 34, 38))
wd = ImageDraw.Draw(wa_img)
wd.rounded_rectangle([310, 80, W - 310, H - 80], radius=36, fill=(236, 229, 221), outline=(64, 78, 82), width=10)
wd.rounded_rectangle([320, 90, W - 320, 210], radius=28, fill=(7, 94, 84))
draw_bcc_star_logo(wd, 390, 150, 28, color=(255, 255, 255))
wd.text((442, 112), "Чат руководителей БЦК (Операционка + Партнёры)", font=fnt("bold", 30), fill=(255, 255, 255))
wd.text((442, 156), "онлайн: 24 участника  •  WhatsApp (Демо)", font=fnt("reg", 22), fill=(198, 238, 224))
# Incoming urgent message bubble
wd.rounded_rectangle([370, 260, W - 390, 430], radius=22, fill=(255, 255, 255), outline=(210, 204, 196), width=2)
wd.text((404, 282), "Дежурный ЦОС", font=fnt("bold", 24), fill=(198, 36, 32))
wd.text((404, 324), "Коллеги, где Нина?! АИС ОИП и сверка с РГУ ждут подтверждения!", font=fnt("reg", 28), fill=(28, 32, 34))
wd.rounded_rectangle([370, 465, W - 370, 745], radius=22, fill=(255, 236, 232), outline=(204, 34, 30), width=5)
wd.text((406, 492), "ЭКСТРЕННАЯ МОЛНИЯ!", font=fnt("impact", 46), fill=(198, 28, 26))
wd.text((406, 560), "Нину похитил «Другой банк» прямо по дороге", font=fnt("bold", 34), fill=(28, 24, 24))
wd.text((406, 608), "из Фабричного посёлка! Срочно нужна помощь Шурика!", font=fnt("bold", 34), fill=(28, 24, 24))
wd.text((406, 672), "10:14  •  Пометка: КРИТИЧЕСКИЙ ПРИОРИТЕТ", font=fnt("mono", 22), fill=(168, 36, 32))
wa_img.save(GFX / "S02_06_whatsapp_alert.png")
encode_png_zoom(GFX / "S02_06_whatsapp_alert.png", GFX / "S02_06_whatsapp_alert.mp4", 2.5, "1.00+on*0.0014")

# 4F. S02_09 Transparent «78 НЕОБРАБОТАННЫХ ОБРАЩЕНИЙ!» Badge
req_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(req_ov)
rd.rounded_rectangle([1140, 790, 1850, 995], radius=20, fill=(196, 28, 26, 238), outline=(255, 230, 140, 255), width=5)
rd.text((1180, 812), "В ОЧЕРЕДИ ОСТАЛОСЬ:", font=fnt("bold", 28), fill=(255, 238, 170, 255))
rd.text((1180, 856), "78 НЕОБРАБОТАННЫХ ОБРАЩЕНИЙ!", font=fnt("impact", 48), fill=(255, 255, 255, 255))
req_ov.save(GFX / "OV_S02_78_requests.png")

# 4G. Scene 4 — 6 Retro Dance Move Kinetic Lower-Third Badges
DANCE_MOVES = [
    ("01_create", "ДВИЖЕНИЕ №1: «СОЗДАТЬ ЗАЯВКУ»"),
    ("02_approve", "ДВИЖЕНИЕ №2: «ПЕРЕДАТЬ НА СОГЛАСОВАНИЕ»"),
    ("03_return", "ДВИЖЕНИЕ №3: «ВЕРНУТЬ НА ДОРАБОТКУ»"),
    ("04_tariff", "ДВИЖЕНИЕ №4: «ПРОВЕРИТЬ ТАРИФ»"),
    ("05_meeting", "ДВИЖЕНИЕ №5: «РАБОЧАЯ ВСТРЕЧА»"),
    ("06_error", "ДВИЖЕНИЕ №6: «ОБНАРУЖИТЬ ОШИБКУ»"),
]
for m_slug, m_txt in DANCE_MOVES:
    dm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dm)
    bb = dd.textbbox((0, 0), m_txt, font=fnt("impact", 48))
    tw = bb[2] - bb[0] + 96
    x0 = (W - tw) // 2
    dd.rounded_rectangle([x0, 885, x0 + tw, 995], radius=22, fill=(246, 234, 204, 238), outline=(196, 30, 28, 255), width=5)
    dd.text((x0 + 48, 908), m_txt, font=fnt("impact", 48), fill=(196, 28, 26, 255))
    dm.save(GFX / f"OV_S04_dance_{m_slug}.png")

# 4H. S04_08 SOS Note Insert + Overlay («SOS! ШУРИК, Я В ШТАБЕ ДРУГОГО БАНКА!»)
sos_img = Image.new("RGB", (W, H), (78, 52, 34))
sd = ImageDraw.Draw(sos_img)
# Warm wood tabletop + slightly angled cream banking form sheet with bold red marker SOS
sd.rectangle([0, 0, W, H], fill=(86, 56, 36))
for y_line in range(0, H, 28):
    sd.line([(0, y_line), (W, y_line)], fill=(74, 48, 30), width=3)
sd.rounded_rectangle([330, 120, W - 330, H - 120], radius=12, fill=(250, 244, 226), outline=(180, 162, 132), width=4)
sd.text((390, 166), "СЛУЖЕБНАЯ ЗАПИСКА  •  СРОЧНО В ДИРЕКЦИЮ ПАРТНЕРОВ", font=fnt("mono", 26), fill=(92, 82, 68))
sd.line([(390, 212), (W - 390, 212)], fill=(196, 32, 28), width=4)
bb_sos = sd.textbbox((0, 0), "SOS!", font=fnt("impact", 210))
sd.text(((W - (bb_sos[2] - bb_sos[0])) // 2, 265), "SOS!", font=fnt("impact", 210), fill=(204, 24, 22))
for txt, yp in [
    ("ШУРИК! МЕНЯ УДЕРЖИВАЕТ «ДРУГОЙ БАНК»!", 545),
    ("Танцую и тяну время — спасайте операционку!", 620),
    ("Подпись: Нина (ДОП БЦК)", 720),
]:
    fo = fnt("bold" if yp < 700 else "serif_b", 40 if yp < 700 else 34)
    bb = sd.textbbox((0, 0), txt, font=fo)
    sd.text(((W - (bb[2] - bb[0])) // 2, yp), txt, font=fo, fill=(32, 28, 26))
sos_img.save(GFX / "S04_08_sos_note.png")
encode_png_zoom(GFX / "S04_08_sos_note.png", GFX / "S04_08_sos_note.mp4", 3.5, "1.00+on*0.0018")

# 4I. S06_06 Transparent «ГОД ЗАКРЫТ — 100%!» Festive Badge + S06_08 Closing Credits (8.5s)
fin_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(fin_ov)
fd.rounded_rectangle([1260, 56, 1854, 210], radius=20, fill=(14, 108, 72, 236), outline=(255, 226, 120, 255), width=5)
fd.text((1296, 76), "СТАТУС БЦК 2026:", font=fnt("bold", 26), fill=(224, 248, 232, 255))
fd.text((1296, 114), "ГОД ЗАКРЫТ — 100%!", font=fnt("impact", 52), fill=(255, 232, 122, 255))
fin_ov.save(GFX / "OV_S06_100pct_badge.png")

# S06_08 Closing Titles (8.5s = 204 frames across 3 festive 1960s cinema cards)
slides = [
    (2.8, [
        ("ОПЕРАЦИОНКА СПАСЕНА!", "impact", 104, (196, 28, 26)),
        ("ГОД ЗАКРЫТ — 100%!", "impact", 112, (16, 108, 72)),
        ("Платежи, переводы, АИС ОИП, РГУ и цифровой тенге работают в штатном режиме!", "bold", 30, (36, 42, 48)),
    ]),
    (2.8, [
        ("В РОЛЯХ — ОДНА КОМАНДА БЦК:", "bold", 40, (22, 48, 86)),
        ("Дирекция операционных процессов", "serif_b", 54, (196, 28, 26)),
        ("Дирекция сопровождения партнеров", "serif_b", 54, (16, 108, 72)),
        ("Мы своих не бросаем!", "bold", 38, (44, 38, 32)),
    ]),
    (2.9, [
        ("С НОВЫМ 2027 ГОДОМ!", "impact", 122, (196, 28, 26)),
        ("БАНК ЦЕНТРКРЕДИТ", "impact", 72, (16, 108, 72)),
        ("Новых побед, бесперебойных процессов и стопроцентного KPI!", "serif_b", 36, (22, 48, 86)),
    ]),
]
frames_end = []
for s_i, (sdur, slines) in enumerate(slides):
    im = Image.new("RGB", (W, H), (244, 234, 208))
    d = ImageDraw.Draw(im)
    d.rectangle([42, 42, W - 42, H - 42], outline=(196, 32, 28), width=8)
    d.rectangle([62, 62, W - 62, H - 62], outline=(16, 108, 72), width=4)
    for cx, cy in [(112, 112), (W - 112, 112), (112, H - 112), (W - 112, H - 112)]:
        draw_bcc_star_logo(d, cx, cy, 26, color=(202, 152, 46))
    hs = [d.textbbox((0, 0), t, font=fnt(fk, fs))[3] - d.textbbox((0, 0), t, font=fnt(fk, fs))[1] for t, fk, fs, _ in slines]
    tot_h = sum(hs) + 38 * (len(slines) - 1)
    yy = (H - tot_h) // 2
    for (t, fk, fs, col), lh in zip(slines, hs):
        fo = fnt(fk, fs)
        bb = d.textbbox((0, 0), t, font=fo)
        xx = (W - (bb[2] - bb[0])) // 2
        if fs >= 70:
            d.text((xx + 4, yy + 4), t, font=fo, fill=(216, 200, 170))
        d.text((xx, yy), t, font=fo, fill=col)
        yy += lh + 38
    im.save(GFX / f"S06_08_closing_slide_{s_i+1}.png")
    frames_end.extend([im] * int(round(sdur * FPS)))

cmd_end = [
    "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
    "-i", "-", "-vf", "fade=t=in:st=0:d=0.4,fade=t=out:st=7.5:d=1.0,noise=alls=3:allf=t+u,format=yuv420p",
    "-c:v", "libx264", "-crf", "16", "-preset", "medium",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    str(GFX / "S06_08_closing_titles.mp4")
]
p_end = subprocess.Popen(cmd_end, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for fr in frames_end[:204]:
    p_end.stdin.write(fr.tobytes())
p_end.stdin.close()
p_end.wait()
print("Rendered all deterministic 1080p graphics, dance badges, WhatsApp/SOS inserts, and closing titles!")
