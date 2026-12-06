# -*- coding: utf-8 -*-
"""
BCC Corporate Film V3.0 — Full Cinema Master Assembly of Scene 1 + Scene 2 (1080p 24fps Rec.709 -14 LUFS)
"""
import asyncio
import json
import re
import shutil
import subprocess
from pathlib import Path
import edge_tts

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"
RAW = V3 / "08_video_raw"
APP = V3 / "09_video_approved"
GFX = V3 / "06_graphics"
AUD = V3 / "07_audio"
TMP = V3 / "11_editing" / "tmp_s12"
OUT = V3 / "12_output"
TMP.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
APP.mkdir(parents=True, exist_ok=True)

W, H, FPS, SR = 1920, 1080, 24, 48000

AUDIT = json.loads((V3 / "11_editing" / "tmp_audit" / "s01_s02_audit.json").read_text(encoding="utf-8"))

UNIFIED_1960S_GRADE = (
    "colorbalance=rs=0.020:gs=0.006:bs=-0.020:rm=0.010:gm=0.003:bm=-0.010:rh=0.022:gh=0.007:bh=-0.016,"
    "eq=contrast=1.03:saturation=1.05,"
    "vignette=PI/7,"
    "noise=alls=3.5:allf=t+u,"
    "fps=24,format=yuv420p"
)

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def ffprobe_dur(p: Path) -> float:
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(p)
    ]).decode().strip())

def format_srt_ts(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def two_pass_loudnorm(in_wav: Path, out_wav: Path, target_i: float = -14.0, target_tp: float = -1.6, lra: float = 8.0):
    p = subprocess.run([
        "ffmpeg", "-v", "info", "-i", str(in_wav),
        "-af", f"loudnorm=I={target_i}:TP={target_tp}:LRA={lra}:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    m = re.search(r"\{[^{}]*input_i[^{}]*\}", p.stderr, re.S)
    st = json.loads(m.group(0))
    af = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={lra}"
        f":measured_I={st['input_i']}:measured_TP={st['input_tp']}"
        f":measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}"
        f":offset={st['target_offset']}:linear=true"
    )
    run(["ffmpeg", "-y", "-i", str(in_wav), "-af", af, "-ar", str(SR), "-ac", "2", str(out_wav)])
    return st

async def ensure_crisp_narrator_d01() -> Path:
    """Create crisp natural-pace warm baritone Narrator D01 (~7.3s) spanning S01_01 tail + S01_02 drive."""
    out_wav = TMP / "narrator_d01_crisp.wav"
    if out_wav.exists() and out_wav.stat().st_size > 10000:
        return out_wav
    mp3 = TMP / "narrator_d01_crisp.mp3"
    txt = "Каждый день Нина отправлялась на работу из Фабричного посёлка: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"
    try:
        comm = edge_tts.Communicate(txt, "ru-RU-DmitryNeural")
        await comm.save(str(mp3))
        if mp3.exists() and mp3.stat().st_size > 1000:
            run([
                "ffmpeg", "-y", "-i", str(mp3),
                "-af", (
                    "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,"
                    "areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB,areverse,"
                    "rubberband=pitch=0.94:tempo=1.06,highpass=f=75,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=70"
                ),
                "-ar", str(SR), "-ac", "2", str(out_wav)
            ])
            return out_wav
    except Exception:
        pass
    # Fallback: speed-shape existing timing_vo D01 cleanly to fit 7.2s without chipmunking via rubberband
    src = AUD / "timing_vo" / "01_S01_D01_narrator.wav"
    run([
        "ffmpeg", "-y", "-i", str(src),
        "-af", "rubberband=pitch=0.96:tempo=1.48,highpass=f=75,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=70",
        "-ar", str(SR), "-ac", "2", str(out_wav)
    ])
    return out_wav

def pre_grade_for(sid: str) -> str:
    st = AUDIT[sid]
    target_y = 122.0 if sid.startswith("S01") else 92.5
    target_sat = 13.8 if sid.startswith("S01") else 13.4
    b_adj = max(-0.06, min(0.06, ((target_y - st["YAVG"]) / 255.0) * 0.80))
    sat_r = max(0.86, min(1.22, target_sat / max(8.0, st["SATAVG"])))
    gam = 1.05 if b_adj > 0.025 else (0.95 if b_adj < -0.025 else 1.00)
    return f"eq=brightness={b_adj:.3f}:gamma={gam:.2f}:saturation={sat_r:.2f}"

def prep_live(sid: str, start_s: float, dur_s: float, out_v: Path, out_a: Path,
              overlay_png: Path = None, ov_start: float = 0.0, ov_end: float = 0.0,
              fade_out_v: float = 0.0, target_lufs: float = -16.5):
    src = RAW / f"{sid}_raw.mp4"
    # Save approved trimmed clip into 09_video_approved too!
    shutil.copy2(src, APP / f"{sid}_approved.mp4")

    st = AUDIT[sid]
    scale_f = (
        "zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,unsharp=5:5:0.28:5:5:0.0"
        if st["width"] != 1920 else
        "zscale=1920:1080:matrixin=170m:matrix=709"
    )
    vf_base = f"{scale_f},{pre_grade_for(sid)},{UNIFIED_1960S_GRADE}"
    if fade_out_v > 0:
        vf_base += f",fade=t=out:st={max(0.1, dur_s - fade_out_v):.3f}:d={fade_out_v:.3f}"

    if overlay_png and overlay_png.exists():
        # Smooth alpha fade-in/out on transparent 1080p Cyrillic HUD overlay!
        fc = (
            f"[0:v]{vf_base}[bg];"
            f"[1:v]format=rgba,fade=t=in:st={ov_start:.2f}:d=0.35:alpha=1,"
            f"fade=t=out:st={max(ov_start+0.4, ov_end-0.35):.2f}:d=0.35:alpha=1[ov];"
            f"[bg][ov]overlay=0:0:enable='between(t,{ov_start:.2f},{ov_end:.2f})',format=yuv420p[v]"
        )
        run([
            "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
            "-loop", "1", "-t", f"{dur_s:.3f}", "-i", str(overlay_png),
            "-filter_complex", fc, "-map", "[v]", "-an",
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(out_v)
        ])
    else:
        run([
            "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
            "-vf", vf_base, "-an",
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(out_v)
        ])

    # Extract & per-clip normalize vocal audio so Omni & Veo speak at identical auditorium presence!
    raw_a = TMP / f"{sid}_raw_a.wav"
    run([
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
        "-vn", "-af", "highpass=f=80,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=70",
        "-ar", str(SR), "-ac", "2", str(raw_a)
    ])
    norm_a = TMP / f"{sid}_norm_a.wav"
    if sid == "S01_02":
        # Scenic road shot (Narrator speaks over this) — keep engine bed gentle!
        run([
            "ffmpeg", "-y", "-i", str(raw_a),
            "-af", f"volume=0.40,afade=t=in:st=0:d=0.10,afade=t=out:st={dur_s-0.12:.3f}:d=0.12",
            "-ar", str(SR), "-ac", "2", str(out_a)
        ])
    else:
        two_pass_loudnorm(raw_a, norm_a, target_i=target_lufs, target_tp=-2.0, lra=7.0)
        run([
            "ffmpeg", "-y", "-i", str(norm_a),
            "-af", f"afade=t=in:st=0:d=0.05,afade=t=out:st={max(0.05, dur_s-0.08):.3f}:d=0.08",
            "-ar", str(SR), "-ac", "2", str(out_a)
        ])

def prep_graphic(src_mp4: Path, dur_s: float, out_v: Path, out_a: Path, sfx_wav: Path = None, sfx_vol: float = 0.70):
    run([
        "ffmpeg", "-y", "-i", str(src_mp4), "-t", f"{dur_s:.3f}",
        "-vf", "fps=24,format=yuv420p", "-an",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(out_v)
    ])
    if sfx_wav and sfx_wav.exists():
        run([
            "ffmpeg", "-y", "-i", str(sfx_wav),
            "-af", f"volume={sfx_vol:.2f},apad=whole_dur={dur_s:.3f},atrim=0:{dur_s:.3f},afade=t=out:st={max(0.05, dur_s-0.10):.3f}:d=0.10",
            "-ar", str(SR), "-ac", "2", str(out_a)
        ])
    else:
        # Low-level silent placeholder track (continuous room tone bed + music cover it 100% — zero dead silence!)
        run([
            "ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", f"{dur_s:.3f}",
            "-ar", str(SR), "-ac", "2", str(out_a)
        ])

def main():
    narr_d01 = asyncio.run(ensure_crisp_narrator_d01())
    narr_dur = ffprobe_dur(narr_d01)
    print(f"Narrator D01 duration: {narr_dur:.2f}s")

    # Exact Director Cut List for Scene 1 + Scene 2 (15 editorial cuts!)
    SEGMENTS = [
        # (id, type, start_s, dur_s, extra)
        ("S01_01", "gfx", 0.0, 4.90, {"src": GFX / "S01_01_opening_poster.mp4"}),
        ("S01_02", "live", 0.00, 3.25, {}),  # Clean drive before 4s wall turn!
        ("S01_03", "live", 0.00, 7.50, {"ov": GFX / "OV_S01_nina_checklist.png", "ov_s": 1.0, "ov_e": 5.8}),
        ("S01_04", "live", 0.40, 9.40, {}),  # Full phone call + wide-eyed gasp eyeline cut!
        ("S01_05", "live", 0.05, 7.40, {}),  # Byvaly + Balbes + Trus on mountain road
        ("S01_06", "live", 0.50, 6.20, {}),  # Nina comeback + wry half-smile
        ("S01_07", "live", 0.00, 6.65, {}),  # Clean trim BEFORE duplicate cup at 7.0s!
        ("S01_08", "gfx", 0.0, 2.40, {"src": GFX / "S01_08_kidnapped_card.mp4", "sfx": AUD / "sfx/sfx_phone_ring.wav", "sfx_v": 0.45}),

        ("S02_01", "live", 0.30, 8.50, {"ov": GFX / "OV_S02_office_alerts.png", "ov_s": 3.2, "ov_e": 7.8}),
        ("S02_02", "live", 0.20, 9.10, {}),  # Email -> Phone -> WhatsApp comedy gold!
        ("S02_03", "live", 0.30, 8.80, {}),  # Doctor reassurance + real phone chime & glance down!
        ("S02_06", "gfx", 0.0, 2.50, {"src": GFX / "S02_06_whatsapp_alert.mp4", "sfx": AUD / "sfx/sfx_whatsapp_ping.wav", "sfx_v": 0.72}),
        ("S02_07", "live", 0.15, 9.60, {}),  # Shurik heroic vow + grabs blue folder!
        ("S02_08", "live", 0.40, 5.90, {}),  # Clean trim BEFORE background stranger at 7.0s!
        ("S02_09", "live", 0.00, 7.70, {"ov": GFX / "OV_S02_78_requests.png", "ov_s": 1.8, "ov_e": 7.2, "fade_out_v": 0.65}),
    ]

    import sys
    rebuild_ids = set(sys.argv[1:])  # Optional list of shot IDs to force-rebuild; if empty, rebuild all.

    v_files, a_files = [], []
    timeline = []
    t_cur = 0.0
    s1_end = 0.0

    for sid, stype, st_s, dur_s, ex in SEGMENTS:
        ov_v = TMP / f"seg_{sid}.mp4"
        ov_a = TMP / f"aud_{sid}.wav"
        need_build = (not rebuild_ids) or (sid in rebuild_ids) or (not ov_v.exists()) or (not ov_a.exists())
        if need_build:
            if stype == "live":
                prep_live(
                    sid, st_s, dur_s, ov_v, ov_a,
                    overlay_png=ex.get("ov"), ov_start=ex.get("ov_s", 0.0), ov_end=ex.get("ov_e", 0.0),
                    fade_out_v=ex.get("fade_out_v", 0.0)
                )
            else:
                prep_graphic(ex["src"], dur_s, ov_v, ov_a, sfx_wav=ex.get("sfx"), sfx_vol=ex.get("sfx_v", 0.6))
        actual_d = ffprobe_dur(ov_v)
        timeline.append({"shot_id": sid, "start": round(t_cur, 3), "end": round(t_cur + actual_d, 3), "dur": round(actual_d, 3)})
        t_cur += actual_d
        if sid == "S01_08":
            s1_end = t_cur
        v_files.append(ov_v)
        a_files.append(ov_a)

    # Concatenate video & dialogue stem
    (TMP / "vlist.txt").write_text("\n".join(f"file '{p.as_posix()}'" for p in v_files), encoding="utf-8")
    (TMP / "alist.txt").write_text("\n".join(f"file '{p.as_posix()}'" for p in a_files), encoding="utf-8")

    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "vlist.txt"),
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(TMP / "master_v.mp4")
    ])
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "alist.txt"),
        "-ar", str(SR), "-ac", "2", str(TMP / "dx_stem.wav")
    ])

    total_dur = ffprobe_dur(TMP / "master_v.mp4")
    s2_dur = max(1.0, total_dur - s1_end)

    # Build Continuous Room Tone Beds (Scene 1 Mountain Morning + Scene 2 BCC Office — ZERO dead silence!)
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(AUD / "ambience/amb_mountain_morning.wav"), "-t", f"{s1_end:.3f}",
        "-af", f"volume=0.22,afade=t=in:st=0:d=0.4,afade=t=out:st={s1_end-0.4:.3f}:d=0.4",
        "-ar", str(SR), "-ac", "2", str(TMP / "amb_s1.wav")
    ])
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(AUD / "ambience/amb_bcc_office.wav"), "-t", f"{s2_dur:.3f}",
        "-af", f"volume=0.26,afade=t=in:st=0:d=0.3,afade=t=out:st={s2_dur-0.6:.3f}:d=0.6",
        "-ar", str(SR), "-ac", "2", str(TMP / "amb_s2.wav")
    ])

    # Build Original 1960s Music Bed (Scene 1 Sunny Twist-March + Scene 2 Office Rush, gently ducked under dialogue!)
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(AUD / "music/mx_01_morning_road.wav"), "-t", f"{s1_end:.3f}",
        "-af", (
            "highpass=f=70,lowpass=f=9000,"
            # Fuller during opening poster (0-4.9s) and kidnapped card (45.4-47.8s), smoothly ducked under dialogue!
            "volume='if(lt(t,4.8),0.22,if(gt(t,45.2),0.24,0.065))':eval=frame,"
            f"afade=t=in:st=0:d=0.4,afade=t=out:st={s1_end-0.5:.3f}:d=0.5"
        ),
        "-ar", str(SR), "-ac", "2", str(TMP / "mx_s1.wav")
    ])
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(AUD / "music/mx_02_office_rush.wav"), "-t", f"{s2_dur:.3f}",
        "-af", (
            "highpass=f=70,lowpass=f=9000,"
            f"volume='if(gt(t,{s2_dur-5.0:.2f}),0.16,0.055)':eval=frame,"
            f"afade=t=in:st=0:d=0.4,afade=t=out:st={s2_dur-0.8:.3f}:d=0.8"
        ),
        "-ar", str(SR), "-ac", "2", str(TMP / "mx_s2.wav")
    ])

    # Mix all stems: DX + Narrator D01 (starts at 0.85s over poster -> ends cleanly before S01_03!) + Room Tones + Music!
    s1_ms = int(round(s1_end * 1000))
    narr_delay_ms = int(round(max(200, (8.10 - narr_dur) * 1000)))
    run([
        "ffmpeg", "-y",
        "-i", str(TMP / "dx_stem.wav"),
        "-i", str(narr_d01),
        "-i", str(TMP / "amb_s1.wav"),
        "-i", str(TMP / "amb_s2.wav"),
        "-i", str(TMP / "mx_s1.wav"),
        "-i", str(TMP / "mx_s2.wav"),
        "-filter_complex", (
            f"[1:a]volume=1.18,adelay={narr_delay_ms}|{narr_delay_ms}[narr];"
            f"[3:a]adelay={s1_ms}|{s1_ms}[amb2];"
            f"[5:a]adelay={s1_ms}|{s1_ms}[mx2];"
            f"[0:a][narr][2:a][amb2][4:a][mx2]amix=inputs=6:duration=first:normalize=0,"
            f"atrim=0:{total_dur:.3f},afade=t=out:st={total_dur-0.75:.3f}:d=0.75:curve=qsin[mix]"
        ),
        "-map", "[mix]", "-ar", str(SR), "-ac", "2", str(TMP / "pre_master.wav")
    ])

    # Two-pass EBU R128 Auditorium Mastering (-14.0 LUFS, TP <= -1.6 dBTP)
    ln_stats = two_pass_loudnorm(TMP / "pre_master.wav", TMP / "final_audio.wav", target_i=-14.0, target_tp=-1.6, lra=8.0)

    # Exact millisecond-synced Russian SRT Subtitles
    tmap = {x["shot_id"]: x for x in timeline}
    srt_rows = [
        (narr_delay_ms / 1000.0, narr_delay_ms / 1000.0 + narr_dur, "Диктор: Каждый день Нина отправлялась на работу из Фабричного посёлка… Но ничто не могло остановить её!"),
        (tmap["S01_03"]["start"] + 0.2, tmap["S01_03"]["start"] + 6.4, "Нина: — Так… комиссии проверены, карточки и сейфы учтены, АИС ОИП работает! Едем на работу!"),
        (tmap["S01_04"]["start"] + 0.9, tmap["S01_04"]["start"] + 6.9, "Нина: — Да, коллеги, я уже в пути! Не могу согласовать заявку за рулём и закрыть тикет голосом!"),
        (tmap["S01_05"]["start"] + 0.2, tmap["S01_05"]["start"] + 7.1, "Бывалый: — Нина! Забираем тебя! Товарищ Сахов влюблён — реши его проблемы!"),
        (tmap["S01_06"]["start"] + 0.6, tmap["S01_06"]["start"] + 5.0, "Нина: — У вас что, своих нет? Без меня и так хватает своих людей!"),
        (tmap["S01_07"]["start"] + 0.1, tmap["S01_07"]["start"] + 6.4, "Балбес: — Есть… но они у нас процессы не запускают, а только пьют кофе и болтают целый день!"),
        (tmap["S02_01"]["start"] + 0.6, tmap["S02_01"]["start"] + 2.8, "Врач: — Шурик, что тебя беспокоит?"),
        (tmap["S02_01"]["start"] + 3.0, tmap["S02_01"]["start"] + 7.7, "Шурик: — Всё зависло, платежи задерживаются — и ситуация в самый конец года!"),
        (tmap["S02_02"]["start"] + 0.3, tmap["S02_02"]["start"] + 7.5, "Шурик: — Сначала пишут на почту, потом звонят, пишут в WhatsApp — а потом спрашивают, почему мы не ответили!"),
        (tmap["S02_03"]["start"] + 0.6, tmap["S02_03"]["start"] + 6.8, "Врач: — Ясно, случай тяжёлый! Главное, не нервничай — терпения тебе и сил, всё решится!"),
        (tmap["S02_07"]["start"] + 1.1, tmap["S02_07"]["start"] + 7.5, "Шурик: — Похищена?! Я должна её спасти! Работа подождёт — она мой лучший друг!"),
        (tmap["S02_08"]["start"] + 0.5, tmap["S02_08"]["start"] + 5.7, "Врач: — Тебе не стоит идти одной! У вас текучка — без тебя всё завалится!"),
        (tmap["S02_09"]["start"] + 0.2, tmap["S02_09"]["start"] + 4.9, "Врач: — Вернись! У вас ещё семьдесят восемь необработанных обращений!"),
    ]
    srt_path = OUT / "BCC_2026_SCENES_1_2_MASTER.srt"
    srt_path.write_text(
        "\n".join(f"{i}\n{format_srt_ts(s)} --> {format_srt_ts(e)}\n{txt}\n" for i, (s, e, txt) in enumerate(srt_rows, 1)),
        encoding="utf-8"
    )

    out_mp4 = OUT / "BCC_2026_SCENES_1_2_MASTER_1080P.mp4"
    run([
        "ffmpeg", "-y",
        "-i", str(TMP / "master_v.mp4"),
        "-i", str(TMP / "final_audio.wav"),
        "-i", str(srt_path),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
        "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
        "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=rus",
        "-movflags", "+faststart",
        str(out_mp4)
    ])
    shutil.copy2(out_mp4, ROOT / "output" / out_mp4.name)
    shutil.copy2(srt_path, ROOT / "output" / srt_path.name)

    summary = {
        "output_mp4": str(out_mp4),
        "duration_sec": round(total_dur, 2),
        "scene1_end_sec": round(s1_end, 2),
        "scene2_dur_sec": round(s2_dur, 2),
        "loudnorm_measured": ln_stats,
        "timeline": timeline,
    }
    (OUT / "scenes_1_2_build_report.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"BUILT MASTER: {out_mp4} | {total_dur:.2f}s (S1: 0-{s1_end:.2f}s, S2: {s1_end:.2f}-{total_dur:.2f}s) | Rec.709 1080p 24fps -14 LUFS!")

if __name__ == "__main__":
    main()
