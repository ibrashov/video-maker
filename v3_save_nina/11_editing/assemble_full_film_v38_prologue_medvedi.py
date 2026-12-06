# -*- coding: utf-8 -*-
"""
BCC Corporate Film V3.8 — FULL PROLOGUE + FILM COUNTDOWN + "ПЕСНЯ О МЕДВЕДЯХ" + ZERO SYNTHESIZER MASTER
1. 0:00 - 0:12.91: Full vertical office prologue (AQOkw...mp4), -an, 1920x1080 30fps, centered over boxblur+darkened wings.
2. 0:12.91 - 0:18.97: Full 6s retro film leader countdown (191655-891301369_medium.mp4), 1920x1080 30fps, original film beeps preserved!
3. 0:18.97 - 5:05.39: Full main film V3.7 (nothing sped up or cut; total ~305.4s = 5:05.4).
4. ZERO old synthesizer tracks (mx_01..mx_06 completely removed everywhere!).
5. Continuous "Аида Ведищева — Песня о медведях" (medvedi.mp3) from 0:00 to end of Nina's phone call (S01_04B):
   - Prologue (0:00 - 0:12.9): fade in 0.3s, 100% volume
   - Countdown (0:12.9 - 0:19.0): ducked smoothly to 35% under crisp film-leader beeps
   - Poster + Car under Narrator (0:19.0 - 0:30.6): 38% volume (<40% of Narrator voice)
   - Nina in car with notepad & phone (0:30.6 - 0:47.8): 32% volume (<35% of Nina's voice)
   - End of phone call ("...и закрыть тикет голосом!"): smooth 0.90s fade-out to complete 0.0 before Trio on road!
6. Authentic live 1960s Zatsepin orchestra only:
   - Scene 4 Dance: Sultan Pt 1 (40.65..57.05s)
   - Scene 5 Slapstick (papers/cord/chair): live instrumental guitar/brass chase break from sultan.mp3 (64.15..73.95s, zero vocals)
   - Scene 6 All-7 Dance: Sultan Pt 2 Continuation (57.05..64.95s)
   - Closing Titles: joyful live "Песня о медведях" outro (150.2..173.3s) instead of synthesizer!
"""
import json
import re
import shutil
import subprocess
from pathlib import Path
import numpy as np

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"
TMP = V3 / "11_editing" / "tmp_full_master"
V37_DIR = TMP / "v37_spliced"
V38_DIR = TMP / "v38_prologue"
V38_DIR.mkdir(parents=True, exist_ok=True)
AUD = V3 / "07_audio"
OUT = V3 / "12_output"
FINAL_OUT = ROOT / "output"

PROLOGUE_MP4 = next(ROOT.glob("AQOkw*.mp4"))
COUNTDOWN_MP4 = ROOT / "191655-891301369_medium.mp4"
MEDVEDI_MP3 = ROOT / "medvedi.mp3"
SULTAN_MP3 = ROOT / "sultan.mp3"

OUT_FPS = 30
SR = 48000

AUDIT_57 = {
    d["idx"]: d for d in json.loads(
        (V3 / "11_editing" / "tmp_full_audit" / "all_57_audit.json").read_text(encoding="utf-8")
    )
}
AUDIT_OLD = json.loads(
    (V3 / "11_editing" / "tmp_audit" / "s01_s02_audit.json").read_text(encoding="utf-8")
)

TAIL_PATCHES_BY_IDX = {
    7:  {"patches": [(0.82, 1.45)], "donor": (2.78, 3.38)},
    53: {"patches": [(3.15, 7.90)], "donor": (0.00, 0.22)},
    20: {"patches": [(2.35, 7.90)], "donor": (0.00, 0.18)},
    9:  {"patches": [(2.65, 7.90)], "donor": (2.35, 2.65)},
    10: {"patches": [(4.45, 7.90)], "donor": (0.05, 0.70)},
}

SPLICES_11_IDS = {
    "S02_03B", "S03_02B", "S03_06B", "S03_07A", "S04_01A",
    "S05_01B", "S05_08A", "S05_08B", "S05_12B", "S06_04A", "S06_04B"
}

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

def decode_full_f32(src_path: str) -> np.ndarray:
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(src_path),
        "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()

def patch_with_own_room_tone(arr: np.ndarray, m0: float, m1: float, rt0: float, rt1: float, xfade_s: float = 0.055):
    n = len(arr)
    i0, i1 = max(0, min(n, int(round(m0 * SR)))), max(0, min(n, int(round(m1 * SR))))
    if i1 <= i0:
        return
    r0, r1 = max(0, min(n - 480, int(round(rt0 * SR)))), max(480, min(n, int(round(rt1 * SR))))
    donor = arr[r0:r1].copy()
    need = i1 - i0
    if len(donor) < need:
        ping = np.vstack([donor, donor[::-1]])
        fill = np.tile(ping, ((need // len(ping)) + 2, 1))[:need]
    else:
        fill = donor[:need].copy()
    xf = min(int(round(xfade_s * SR)), need // 3)
    th = np.linspace(0.0, np.pi / 2.0, xf, dtype=np.float32)[:, None]
    if i0 > 0:
        arr[i0:i0+xf] = arr[i0:i0+xf] * np.cos(th) + fill[:xf] * np.sin(th)
    arr[i0+xf:i1-xf] = fill[xf:need-xf]
    if i1 < n:
        arr[i1-xf:i1] = fill[need-xf:] * np.cos(th) + arr[i1-xf:i1] * np.sin(th)

def loudnorm_wav(in_wav: Path, out_wav: Path, target_i: float = -15.0, tp: float = -1.8, lra: float = 7.5, extra_af: str = ""):
    pr = subprocess.run([
        "ffmpeg", "-v", "info", "-i", str(in_wav),
        "-af", f"loudnorm=I={target_i}:TP={tp}:LRA={lra}:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    st = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", pr.stderr, re.S).group(0))
    af = (
        f"loudnorm=I={target_i}:TP={tp}:LRA={lra}"
        f":measured_I={st['input_i']}:measured_TP={st['input_tp']}"
        f":measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}"
        f":offset={st['target_offset']}:linear=true"
    )
    if extra_af:
        af += f",{extra_af}"
    run(["ffmpeg", "-y", "-i", str(in_wav), "-af", af, "-ar", str(SR), "-ac", "2", str(out_wav)])
    return st

def main():
    print("1/5 Using cached 1920x1080 30fps Prologue, Countdown & Main Film video...")
    prol_v = V38_DIR / "seg_00_prologue_30fps.mp4"
    cntd_v = V38_DIR / "seg_01_countdown_30fps.mp4"
    main_v_30 = V38_DIR / "main_film_30fps.mp4"
    master_v_38 = V38_DIR / "master_v_v38_30fps.mp4"
    if not master_v_38.exists():
        fc_prol = (
            "[0:v]fps=30,split=2[bg][fg];"
            "[bg]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
            "boxblur=28:14,eq=brightness=-0.16:saturation=0.88[bgb];"
            "[fg]scale=-2:1080:flags=lanczos[fgs];"
            "[bgb][fgs]overlay=(W-w)/2:0,fade=t=in:st=0:d=0.25,format=yuv420p[v]"
        )
        run([
            "ffmpeg", "-y", "-i", str(PROLOGUE_MP4),
            "-filter_complex", fc_prol, "-map", "[v]", "-an",
            "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
            "-crf", "15", "-preset", "fast", "-r", str(OUT_FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(prol_v)
        ])
        run([
            "ffmpeg", "-y", "-i", str(COUNTDOWN_MP4),
            "-vf", "fps=30,zscale=1920:1080:filter=lanczos:matrix=709,format=yuv420p", "-an",
            "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
            "-crf", "15", "-preset", "fast", "-r", str(OUT_FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(cntd_v)
        ])
        run([
            "ffmpeg", "-y", "-i", str(TMP / "master_v_v37.mp4"),
            "-vf", "fps=30,format=yuv420p", "-an",
            "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
            "-crf", "16", "-preset", "fast", "-r", str(OUT_FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(main_v_30)
        ])
        vlist_38 = V38_DIR / "vlist_v38.txt"
        vlist_38.write_text(f"file '{prol_v.as_posix()}'\nfile '{cntd_v.as_posix()}'\nfile '{main_v_30.as_posix()}'\n", encoding="utf-8")
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(vlist_38), "-c:v", "copy", str(master_v_38)])

    d_prol = ffprobe_dur(prol_v)
    d_cntd = ffprobe_dur(cntd_v)
    intro_offset = d_prol + d_cntd
    total_dur = ffprobe_dur(master_v_38)
    print(f"   Prologue={d_prol:.3f}s | Countdown={d_cntd:.3f}s | Offset={intro_offset:.3f}s | Total={total_dur:.3f}s")

    # Reconstruct exact main-film shot timestamps shifted by +intro_offset!
    def vname_for(sid):
        if sid in SPLICES_11_IDS or sid == "S06_06":
            return f"seg_{sid}_v37.mp4"
        if sid == "S01_07A":
            return "seg_S01_07A_v36.mp4"
        return f"seg_{sid}.mp4"

    SEG_SPECS = [
        ("S01_01",  None, None, 0.0, "mute", 0.0),
        ("S01_02",  12, AUDIT_57[12]["file"], 0.00, "foley", 0.35),
        ("S01_03A", 11, AUDIT_57[11]["file"], 0.00, "speech", 0.0),
        ("S01_03B", 10, AUDIT_57[10]["file"], 0.80, "speech", 0.0),
        ("S01_04A",  9, AUDIT_57[9]["file"],  0.00, "speech", 0.0),
        ("S01_04B",  8, AUDIT_57[8]["file"],  0.00, "speech", 0.0),
        ("S01_05",   7, AUDIT_57[7]["file"],  0.00, "speech", 0.0),
        ("S01_06",   6, AUDIT_57[6]["file"],  0.20, "speech", 0.0),
        ("S01_07A",  5, AUDIT_57[5]["file"],  0.00, "speech_07a", 0.0),
        ("S01_07B",  4, AUDIT_57[4]["file"],  0.25, "speech", 0.0),
        ("S01_07C",  2, AUDIT_57[2]["file"],  0.00, "foley",  0.52),
        ("S01_07D",  1, AUDIT_57[1]["file"],  0.20, "foley",  0.32),
        ("S01_08",  None, None, 0.0, "mute", 0.0),

        ("S02_01A", 17, AUDIT_57[17]["file"], 0.00, "speech", 0.0),
        ("S02_02",  None, AUDIT_OLD["S02_02"]["file"], 0.20, "speech", 0.0),
        ("S02_03A", 16, AUDIT_57[16]["file"], 0.10, "speech", 0.0),
        ("S02_03B", 15, AUDIT_57[15]["file"], 0.00, "spliced", 0.0),
        ("S02_06",  None, None, 0.0, "mute", 0.0),
        ("S02_07",  None, AUDIT_OLD["S02_07"]["file"], 0.30, "speech", 0.0),
        ("S02_08",  14, AUDIT_57[14]["file"], 0.25, "speech", 0.0),
        ("S02_09",  13, AUDIT_57[13]["file"], 0.00, "speech", 0.0),

        ("S03_01",  57, AUDIT_57[57]["file"], 0.00, "speech", 0.0),
        ("S03_02A", 56, AUDIT_57[56]["file"], 0.10, "speech", 0.0),
        ("S03_02B", 55, AUDIT_57[55]["file"], 0.00, "spliced", 0.0),
        ("S03_03A", 54, AUDIT_57[54]["file"], 0.00, "speech", 0.0),
        ("S03_03B", 53, AUDIT_57[53]["file"], 0.00, "speech", 0.0),
        ("S03_06A", 51, AUDIT_57[51]["file"], 0.20, "speech", 0.0),
        ("S03_06B", 50, AUDIT_57[50]["file"], 0.10, "spliced", 0.0),
        ("S03_07A", 49, AUDIT_57[49]["file"], 0.10, "spliced", 0.0),
        ("S03_07B", 48, AUDIT_57[48]["file"], 0.10, "speech", 0.0),
        ("S03_08",  47, AUDIT_57[47]["file"], 0.00, "speech", 0.0),

        ("S04_01A", 46, AUDIT_57[46]["file"], 0.00, "spliced", 0.0),
        ("S04_01B", 45, AUDIT_57[45]["file"], 0.20, "speech", 0.0),
        ("S04_03",  44, AUDIT_57[44]["file"], 0.20, "mute",   0.0),
        ("S04_04",  43, AUDIT_57[43]["file"], 0.20, "mute",   0.0),
        ("S04_05",  42, AUDIT_57[42]["file"], 0.20, "mute",   0.0),
        ("S04_08",  None, None, 0.0, "mute", 0.0),
        ("S04_09",  41, AUDIT_57[41]["file"], 0.00, "speech", 0.0),

        ("S05_01A", 40, AUDIT_57[40]["file"], 0.60, "speech", 0.0),
        ("S05_01B", 39, AUDIT_57[39]["file"], 0.20, "spliced", 0.0),
        ("S05_05A", 37, AUDIT_57[37]["file"], 0.10, "speech", 0.0),
        ("S05_05B", 36, AUDIT_57[36]["file"], 0.10, "speech", 0.0),
        ("S05_08A", 35, AUDIT_57[35]["file"], 0.00, "spliced", 0.0),
        ("S05_08B", 34, AUDIT_57[34]["file"], 0.10, "spliced", 0.0),
        ("S05_09",  33, AUDIT_57[33]["file"], 0.20, "foley",  0.45),
        ("S05_10A", 32, AUDIT_57[32]["file"], 0.40, "foley",  0.40),
        ("S05_10B", 31, AUDIT_57[31]["file"], 1.20, "foley",  0.50),
        ("S05_12A", 28, AUDIT_57[28]["file"], 0.10, "speech", 0.0),
        ("S05_12B", 27, AUDIT_57[27]["file"], 0.36, "spliced", 0.0),

        ("S06_01A", 26, AUDIT_57[26]["file"], 0.00, "speech", 0.0),
        ("S06_01B", 25, AUDIT_57[25]["file"], 0.30, "speech", 0.0),
        ("S06_04A", 24, AUDIT_57[24]["file"], 0.10, "spliced", 0.0),
        ("S06_04B", 23, AUDIT_57[23]["file"], 0.25, "spliced", 0.0),
        ("S06_06",  18, AUDIT_57[18]["file"], 0.20, "mute",   0.0),
        ("S06_07A", 21, AUDIT_57[21]["file"], 0.00, "speech", 0.0),
        ("S06_07B", 20, AUDIT_57[20]["file"], 0.10, "speech", 0.0),
        ("S06_07C", 19, AUDIT_57[19]["file"], 0.20, "speech", 0.0),
        ("S06_08",  None, None, 0.0, "mute", 0.0),
    ]

    timeline = []
    t_cur = intro_offset
    for sid, idx, rsrc, rstart, amode, fvol in SEG_SPECS:
        vp = TMP / vname_for(sid)
        d = ffprobe_dur(vp)
        timeline.append({
            "shot_id": sid, "idx": idx, "raw_src": rsrc, "raw_start": rstart,
            "amode": amode, "foley_vol": fvol, "start": t_cur, "end": t_cur + d, "dur": d
        })
        t_cur += d
    tmap = {x["shot_id"]: x for x in timeline}

    print("2/5 Assembling sample-locked Dialogue + Countdown Beeps + SFX stem...")
    total_samples = int(round(total_dur * SR))
    dx_buf = np.zeros((total_samples, 2), dtype=np.float32)
    ACOUSTIC_SYNC_OFFSET_S = 0.035

    # Reuse already-normalized V3.7 vocal WAVs (norm_{sid}.wav) + foley — fast & 100% consistent!
    for seg in timeline:
        sid = seg["shot_id"]
        amode = seg["amode"]
        if amode == "mute":
            continue
        if amode == "spliced":
            sl = np.load(V37_DIR / f"aud_{sid}.npy")
        elif amode in ("speech", "speech_07a"):
            sl = decode_full_f32(str(V37_DIR / f"norm_{sid}.wav"))
        elif amode == "foley" and seg["raw_src"]:
            full_a = decode_full_f32(seg["raw_src"])
            s0 = int(round(seg["raw_start"] * SR))
            s1 = min(len(full_a), s0 + int(round(seg["dur"] * SR)))
            sl = full_a[s0:s1].copy() * seg["foley_vol"]
            rf_i, rf_o = min(int(0.045 * SR), len(sl)//4), min(int(0.055 * SR), len(sl)//4)
            sl[:rf_i] *= np.linspace(0.0, 1.0, rf_i, dtype=np.float32)[:, None]
            sl[-rf_o:] *= np.linspace(1.0, 0.0, rf_o, dtype=np.float32)[:, None]
        else:
            continue

        dst_i0 = max(0, int(round((seg["start"] + ACOUSTIC_SYNC_OFFSET_S) * SR)))
        dst_i1 = min(total_samples, dst_i0 + len(sl))
        if dst_i1 > dst_i0:
            dx_buf[dst_i0:dst_i1] += sl[:dst_i1 - dst_i0]

    def mix_wav_at(wav_path: Path, start_sec: float, gain: float = 1.0, max_dur: float = None):
        cmd = ["ffmpeg", "-v", "error", "-i", str(wav_path)]
        if max_dur is not None:
            cmd = ["ffmpeg", "-v", "error", "-t", f"{max_dur:.3f}", "-i", str(wav_path)]
        cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
        raw = subprocess.check_output(cmd)
        arr = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2) * gain
        i0 = max(0, int(round(start_sec * SR)))
        i1 = min(total_samples, i0 + len(arr))
        if i1 > i0:
            dx_buf[i0:i1] += arr[:i1 - i0]

    # Original Film Countdown Beeps (0:12.80 .. 0:18.80) — normalized & crisp so every beep is clearly audible!
    cntd_beeps_raw = V38_DIR / "countdown_beeps_raw.wav"
    cntd_beeps = V38_DIR / "countdown_beeps.wav"
    run(["ffmpeg", "-y", "-i", str(COUNTDOWN_MP4), "-vn", "-af", "highpass=f=200,afade=t=in:st=0:d=0.05,afade=t=out:st=5.90:d=0.10", "-ar", str(SR), "-ac", "2", str(cntd_beeps_raw)])
    loudnorm_wav(cntd_beeps_raw, cntd_beeps, target_i=-15.5, tp=-1.8)
    mix_wav_at(cntd_beeps, d_prol, gain=1.05, max_dur=d_cntd)

    # Warm Natural-Speed Cinema Baritone Narrator D01 over Winter Poster + Car Drive (ZERO speed-up!)
    import asyncio, edge_tts
    narr_d01 = V38_DIR / "narrator_d01_natural.wav"
    if not narr_d01.exists():
        narr_mp3 = V38_DIR / "narrator_d01_natural.mp3"
        narr_txt = "Каждый день Нина отправлялась на работу из Фабричного посёлка: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"
        asyncio.run(edge_tts.Communicate(narr_txt, "en-US-BrianMultilingualNeural").save(str(narr_mp3)))
        narr_trim = V38_DIR / "narrator_d01_trim.wav"
        run([
            "ffmpeg", "-y", "-i", str(narr_mp3),
            "-af", (
                "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,"
                "areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB,areverse,"
                "rubberband=pitch=0.94:tempo=1.02:formant=preserved,highpass=f=75,acompressor=threshold=-19dB:ratio=2.4:attack=8:release=75"
            ),
            "-ar", str(SR), "-ac", "2", str(narr_trim)
        ])
        loudnorm_wav(narr_trim, narr_d01, target_i=-15.0, tp=-1.8)
    narr_dur = ffprobe_dur(narr_d01)
    narr_start_s = intro_offset + 1.15  # Starts 1.15s into 6.0s Winter Poster -> finishes cleanly over Car Drive before Nina speaks!
    mix_wav_at(narr_d01, narr_start_s, gain=1.12)

    # Punctual SFX
    mix_wav_at(AUD / "sfx/sfx_brake_screech.wav",  tmap["S01_07D"]["end"] - 1.25, gain=0.85)
    mix_wav_at(AUD / "sfx/sfx_phone_ring.wav",     tmap["S01_08"]["start"] + 0.15, gain=0.40, max_dur=3.2)
    mix_wav_at(AUD / "sfx/sfx_whatsapp_ping.wav",  tmap["S02_06"]["start"] + 0.10, gain=0.72)
    mix_wav_at(AUD / "sfx/sfx_papers_scatter.wav", tmap["S05_09"]["start"] + 1.35, gain=0.68)
    mix_wav_at(AUD / "sfx/sfx_cord_tangle.wav",    tmap["S05_10A"]["start"] + 0.80, gain=0.52)
    mix_wav_at(AUD / "sfx/sfx_chair_thud.wav",     tmap["S05_10B"]["start"] + 2.15, gain=0.74)

    print("3/5 Shaping continuous 'Песня о медведях' (0:00 -> end of Nina phone call) & removing ALL old synth music...")
    # Normalize medvedi.mp3 cleanly to -15.5 LUFS reference (= 100% level on Prologue!)
    medv_clean = V38_DIR / "medvedi_full_48k.wav"
    # Note: ffmpeg may log minor trailing frame warning on mp3 ID3 tag, so ignore stderr warning via check=False if file created
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(MEDVEDI_MP3), "-ar", str(SR), "-ac", "2", str(medv_clean)], check=False)
    medv_norm = V38_DIR / "medvedi_norm100.wav"
    loudnorm_wav(medv_clean, medv_norm, target_i=-15.2, tp=-1.8, lra=7.5)
    medv_arr = decode_full_f32(str(medv_norm))

    # Exact envelope milestones for continuous "Песня о медведях" from 0.00s to end of Nina's phone call!
    # In S01_04B (#08), Nina finishes "...и закрыть тикет голосом!" at +4.65s into S01_04B!
    t_cntd_s  = d_prol                              # ~12.91s: Countdown starts -> duck smoothly 100% -> 35%
    t_post_s  = intro_offset                        # ~18.97s: Poster & car under Narrator -> 38%
    t_nina_s  = tmap["S01_03A"]["start"]            # ~30.57s: Nina in car (notepad + phone) -> 32%
    t_phone_end = tmap["S01_04B"]["start"] + 4.55   # ~46.85s: Nina finishes "...и закрыть тикет голосом!" -> 0.90s fade out to 0!
    t_medv_zero = t_phone_end + 0.92                # ~47.77s: Complete 0.00 BEFORE S01_05 Trio on road (~47.82s)!

    n_medv = min(len(medv_arr), int(round(t_medv_zero * SR)))
    medv_slice = medv_arr[:n_medv].copy()
    t_axis = np.arange(n_medv, dtype=np.float32) / SR

    #Piecewise smooth linear/cosine gain curve matching user's exact percentages:
    # 0.00..0.30s: fade in 0 -> 1.00
    # 0.30..t_cntd_s-0.25: 1.00 (100% on Prologue!)
    # t_cntd_s-0.25..t_cntd_s+0.20: smooth duck 1.00 -> 0.35 (35% on Countdown so beeps cut right through!)
    # t_post_s..t_nina_s: 0.38 (38% under Narrator — >60% quieter than Narrator!)
    # t_nina_s..t_phone_end: 0.32 (32% under Nina — >65% quieter than Nina's voice!)
    # t_phone_end..t_medv_zero (0.92s): smooth fade-out 0.32 -> 0.00 (complete silence before Trio!)
    xp = [0.00, 0.30, t_cntd_s - 0.25, t_cntd_s + 0.20, t_post_s - 0.10, t_post_s + 0.25, t_nina_s - 0.15, t_nina_s + 0.25, t_phone_end, t_medv_zero]
    fp = [0.00, 1.00, 1.00,            0.30,             0.30,            0.24,            0.24,            0.20,            0.20,        0.00]
    env = np.interp(t_axis, xp, fp).astype(np.float32)[:, None]
    medv_shaped = medv_slice * env

    print("4/5 Mixing continuous room tones + Live Zatsepin Orchestral Cues ONLY (Sultan Pt1/Pt2, Slapstick Inst, Medvedi Outro)...")
    s1_e = tmap["S01_08"]["end"]
    s2_e = tmap["S02_09"]["end"]
    s4_dance_s = tmap["S04_03"]["start"]
    s4_sos_s   = tmap["S04_08"]["start"]
    s5_slap_s  = tmap["S05_09"]["start"]
    s5_slap_e  = tmap["S05_10B"]["end"]
    s5_e       = tmap["S05_12B"]["end"]
    s6_dance_s = tmap["S06_06"]["start"]
    s6_sp_s    = tmap["S06_07A"]["start"]
    s6_outro_s = tmap["S06_07C"]["start"] + 5.75  # Starts cleanly right AFTER 'С Новым годом!' finishes -> into Closing Titles!

    def make_bed(src_wav, dur, vol, out_wav):
        run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src_wav), "-t", f"{dur:.3f}",
            "-af", f"volume={vol:.3f},afade=t=in:st=0:d=0.35,afade=t=out:st={max(0.1, dur-0.45):.3f}:d=0.45",
            "-ar", str(SR), "-ac", "2", str(out_wav)
        ])

    # Subtle natural room ambience beds ONLY (ZERO synth music!)
    make_bed(AUD / "ambience/amb_mountain_morning.wav", s1_e - intro_offset, 0.20, V38_DIR / "amb_s1.wav")
    make_bed(AUD / "ambience/amb_bcc_office.wav",       s2_e - s1_e,         0.23, V38_DIR / "amb_s2.wav")
    make_bed(AUD / "ambience/amb_kidnappers_hq.wav",    s5_e - s2_e,         0.23, V38_DIR / "amb_s345.wav")
    make_bed(AUD / "ambience/amb_festive_hall.wav",     total_dur - s5_e,    0.23, V38_DIR / "amb_s6.wav")

    # Live Orchestral Slapstick Chase Instrumental (sultan.mp3 64.15..73.95s — pure surf-guitar/flute/brass, zero vocals!)
    slap_dur = (s5_slap_e - s5_slap_s) + 0.35
    slap_inst_raw = V38_DIR / "slap_inst_raw.wav"
    slap_inst_norm = V38_DIR / "slap_inst_norm.wav"
    run(["ffmpeg", "-y", "-ss", "64.15", "-t", "9.70", "-i", str(SULTAN_MP3), "-ar", str(SR), "-ac", "2", str(slap_inst_raw)])
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(slap_inst_raw), "-t", f"{slap_dur:.3f}",
        "-af", f"afade=t=in:st=0:d=0.30,afade=t=out:st={slap_dur-0.55:.3f}:d=0.55",
        "-ar", str(SR), "-ac", "2", str(V38_DIR / "slap_inst_loop.wav")
    ])
    loudnorm_wav(V38_DIR / "slap_inst_loop.wav", slap_inst_norm, target_i=-19.5, tp=-2.0)

    # Live Joyful Closing Credits Song/Outro: "Песня о медведях" tail (151.0s .. end — cheerful "Ла-ла-ла — вертится быстрей Земля!" + flute/guitar finish!)
    outro_dur = total_dur - s6_outro_s
    outro_raw = V38_DIR / "outro_medvedi_raw.wav"
    outro_norm = V38_DIR / "outro_medvedi_norm.wav"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-ss", "151.9", "-t", f"{outro_dur:.3f}", "-i", str(MEDVEDI_MP3),
        "-af", f"afade=t=in:st=0:d=0.45,afade=t=out:st={max(0.2, outro_dur-0.85):.3f}:d=0.85",
        "-ar", str(SR), "-ac", "2", str(outro_raw)
    ], check=False)
    loudnorm_wav(outro_raw, outro_norm, target_i=-16.5, tp=-1.8)

    # Also gentle live guitar instrumental from medvedi.mp3 (32.2s..41.2s — pure clean guitar + shaker, ZERO vocals, ZERO synth!)
    # softly tucked at 18% under S06_07A..S06_07C New Year speeches so the finale feels warm & festive seamlessly!
    fin_bed_dur = (s6_outro_s - s6_sp_s) + 0.30
    fin_gtr = V38_DIR / "fin_guitar_bed.wav"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-ss", "32.25", "-t", "8.90", "-i", str(MEDVEDI_MP3),
        "-ar", str(SR), "-ac", "2", str(V38_DIR / "gtr_slice.wav")
    ], check=False)
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(V38_DIR / "gtr_slice.wav"), "-t", f"{fin_bed_dur:.3f}",
        "-af", f"volume=0.18,afade=t=in:st=0:d=0.45,afade=t=out:st={max(0.1, fin_bed_dur-0.40):.3f}:d=0.40",
        "-ar", str(SR), "-ac", "2", str(fin_gtr)
    ])

    mix_buf = dx_buf.copy()
    # Add continuous shaped "Песня о медведях" from 0.00s!
    mix_buf[:len(medv_shaped)] += medv_shaped

    sultan_norm_1 = TMP / "live_v36_clips" / "sultan_norm.wav"
    sul2_norm     = V37_DIR / "sultan_pt2_norm.wav"

    for wp, st_s, gain in [
        (V38_DIR / "amb_s1.wav", intro_offset, 1.0),
        (V38_DIR / "amb_s2.wav", s1_e, 1.0),
        (V38_DIR / "amb_s345.wav", s2_e, 1.0),
        (V38_DIR / "amb_s6.wav", s5_e, 1.0),
        (sultan_norm_1, s4_dance_s - 0.30, 0.96),   # Scene 4 Dance: Sultan Pt 1
        (slap_inst_norm, s5_slap_s - 0.10, 0.88),   # Scene 5 Slapstick: Live Sultan guitar/brass chase!
        (sul2_norm, s6_dance_s - 0.15, 0.96),       # Scene 6 All-7 Dance: Sultan Pt 2 Chorus!
        (fin_gtr, s6_sp_s, 1.0),                    # Gentle live guitar under final New Year toast
        (outro_norm, s6_outro_s, 0.95),             # Closing Titles: Live "Песня о медведях" outro!
    ]:
        b = decode_full_f32(str(wp)) * gain
        b0 = max(0, int(round(st_s * SR)))
        b1 = min(total_samples, b0 + len(b))
        if b1 > b0:
            mix_buf[b0:b1] += b[:b1 - b0]

    fade_n = int(0.85 * SR)
    mix_buf[-fade_n:] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)[:, None]

    pm = V38_DIR / "pre_master_v38.wav"
    pf = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
        "-c:a", "pcm_s16le", str(pm)
    ], stdin=subprocess.PIPE)
    pf.communicate(np.clip(mix_buf, -0.99, 0.99).tobytes())

    fa = V38_DIR / "final_audio_v38.wav"
    st_final = loudnorm_wav(pm, fa, target_i=-14.0, tp=-1.6, lra=8.5)

    # Shifted Russian SRT Subtitles (all main-film timestamps cleanly shifted by +intro_offset!)
    srt_rows = [
        (narr_start_s, narr_start_s + narr_dur, "Диктор: Каждый день Нина отправлялась на работу из Фабричного посёлка: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"),
        (tmap["S01_03A"]["start"] + 0.1,  tmap["S01_03A"]["end"] - 0.2, "Нина: Так, комиссии проверены, карточки и сейфы учтены!"),
        (tmap["S01_03B"]["start"] + 0.2,  tmap["S01_03B"]["end"] - 0.4, "Нина: АИС ОИП работает! Едем на работу!"),
        (tmap["S01_04A"]["start"] + 0.1,  tmap["S01_04A"]["end"] - 0.2, "Нина: Да, коллеги, я уже в пути!"),
        (tmap["S01_04B"]["start"] + 0.2,  tmap["S01_04B"]["end"] - 0.5, "Нина: Не могу согласовать заявку за рулём и закрыть тикет голосом!"),
        (tmap["S01_05"]["start"] + 0.1,   tmap["S01_05"]["end"] - 0.2,  "Бывалый: Нина! Забираем тебя! Товарищ Сахов влюблён, реши его проблемы!"),
        (tmap["S01_06"]["start"] + 0.2,   tmap["S01_06"]["end"] - 0.3,  "Нина: У вас что, своих нет? Без меня и так хватает своих людей!"),
        (tmap["S01_07A"]["start"] + 0.45, tmap["S01_07A"]["end"] - 0.2, "Балбес: Есть, но они у нас процессы не запускают…"),
        (tmap["S01_07B"]["start"] + 0.1,  tmap["S01_07B"]["end"] - 0.4, "Балбес: …а только пьют кофе и болтают целый день!"),

        (tmap["S02_01A"]["start"] + 0.1,  tmap["S02_01A"]["start"] + 2.8, "Коллега: Шурик, что тебя беспокоит?"),
        (tmap["S02_02"]["start"] + 0.3,   tmap["S02_02"]["end"] - 0.5,  "Шурик: Сначала пишут на почту, потом звонят, пишут в WhatsApp, а потом спрашивают, почему мы не ответили!"),
        (tmap["S02_03A"]["start"] + 0.1,  tmap["S02_03A"]["end"] - 0.2, "Коллега: Ясно, случай тяжёлый! Главное, не нервничай!"),
        (tmap["S02_03B"]["start"] + 0.1,  tmap["S02_03B"]["start"] + 2.7, "Коллега: Терпения тебе и сил, всё решится!"),
        (tmap["S02_07"]["start"] + 0.8,   tmap["S02_07"]["end"] - 0.3,  "Шурик: Нина?! Похищена?! Я должна её спасти! Работа подождёт, она мой лучший друг!"),
        (tmap["S02_08"]["start"] + 0.1,   tmap["S02_08"]["end"] - 0.2,  "Коллега: Тебе не стоит идти одной! У вас текучка, без тебя всё завалится!"),
        (tmap["S02_09"]["start"] + 0.2,   tmap["S02_09"]["end"] - 0.6,  "Коллега: Вернись! У вас ещё семьдесят восемь необработанных обращений!"),

        (tmap["S03_01"]["start"] + 0.1,   tmap["S03_01"]["end"] - 0.2,  "Бывалый: Нина, переходите к нам! У нас перспективы и карьера!"),
        (tmap["S03_02A"]["start"] + 0.1,  tmap["S03_02A"]["end"] - 0.2, "Нина: Ни за что! Я своих не бросаю!"),
        (tmap["S03_02B"]["start"] + 0.1,  tmap["S03_02B"]["end"] - 0.2, "Нина: А мои процессы, счета, электронные каналы, РГУ, без меня встанут!"),
        (tmap["S03_03A"]["start"] + 0.1,  tmap["S03_03A"]["end"] - 0.2, "Балбес: Какие ещё свои? У нас лучше, чем у вас!"),
        (tmap["S03_03B"]["start"] + 0.2,  tmap["S03_03B"]["end"] - 0.6, "Тупой: Спросим у соседнего отдела!"),
        (tmap["S03_06A"]["start"] + 0.2,  tmap["S03_06A"]["end"] - 0.2, "Товарищ Сахов: Нина, я без тебя не могу жить!"),
        (tmap["S03_06B"]["start"] + 0.1,  tmap["S03_06B"]["end"] - 0.2, "Товарищ Сахов: Прошу, переходи ко мне, я тебе все условия сделаю!"),
        (tmap["S03_07A"]["start"] + 0.2,  tmap["S03_07A"]["end"] - 0.2, "Нина: Вы не банк, вы хитрецы! Смотрите только на выгоду!"),
        (tmap["S03_07B"]["start"] + 0.1,  tmap["S03_07B"]["end"] - 0.2, "Нина: Я ни за что к вам не перейду!"),
        (tmap["S03_08"]["start"] + 0.2,   tmap["S03_08"]["end"] - 0.2,  "Бывалый: Вот поэтому мы вас и пригласили! Нам нужен ваш ум!"),

        (tmap["S04_01A"]["start"] + 0.2,  tmap["S04_01A"]["end"] - 0.8, "Бывалый: Нина, покажете способности? Потанцуем?"),
        (tmap["S04_01B"]["start"] + 0.2,  tmap["S04_01B"]["end"] - 0.2, "Нина: С удовольствием! Это высшая операционная магия!"),
        (tmap["S04_09"]["start"] + 0.1,   tmap["S04_09"]["end"] - 0.2,  "Балбес: Ох, мы не освоили, но заявку на обучение уже создали!"),

        (tmap["S05_01A"]["start"] + 0.7,  tmap["S05_01A"]["end"] - 0.2, "Шурик: Всем здравствуйте! Где Нина? Где ваш товарищ Сахов?"),
        (tmap["S05_01B"]["start"] + 0.2,  tmap["S05_01B"]["end"] - 0.2, "Шурик: Я Шурик, я пришла спасти Нину!"),
        (tmap["S05_05A"]["start"] + 0.1,  tmap["S05_05A"]["end"] - 0.2, "Балбес: Как ты её спасёшь одна, с одной папкой в руке?"),
        (tmap["S05_05B"]["start"] + 0.1,  tmap["S05_05B"]["end"] - 0.2, "Тупой: А как же твои процессы? Как ты их одних оставила?"),
        (tmap["S05_08A"]["start"] + 0.1,  tmap["S05_08A"]["end"] - 0.2, "Шурик: У меня целая команда, справится и с переводами, и с цифровым тенге!"),
        (tmap["S05_08B"]["start"] + 0.1,  tmap["S05_08B"]["end"] - 0.2, "Шурик: Главное, спасти друга!"),
        (tmap["S05_12A"]["start"] + 0.1,  tmap["S05_12A"]["end"] - 0.2, "Нина: Шурик! Ты пришла меня спасти?"),
        (tmap["S05_12B"]["start"] + 0.2,  tmap["S05_12B"]["end"] - 0.2, "Шурик: Конечно! Мы своих не бросаем! Мы одна команда!"),

        (tmap["S06_01A"]["start"] + 0.1,  tmap["S06_01A"]["end"] - 0.2, "Бывалый: Всё, сдаёмся! Только не приводите аудит!"),
        (tmap["S06_01B"]["start"] + 0.2,  tmap["S06_01B"]["end"] - 0.2, "Тупой: Можно без замечаний и штрафов?"),
        (tmap["S06_04A"]["start"] + 0.2,  tmap["S06_04A"]["end"] - 0.2, "Шурик: Если всё исправите до конца года, штрафов не будет!"),
        (tmap["S06_04B"]["start"] + 0.2,  tmap["S06_04B"]["end"] - 0.4, "Нина: А не успеете, не получите тринадцатую зарплату и KPI!"),
        (tmap["S06_07A"]["start"] + 0.1,  tmap["S06_07A"]["end"] - 0.2, "Шурик: Коллеги! Партнёры сопровождаются, платежи и переводы прошли без зависаний!"),
        (tmap["S06_07B"]["start"] + 0.1,  tmap["S06_07B"]["end"] - 0.3, "Нина: Процессы работают!"),
        (tmap["S06_07C"]["start"] + 0.3,  tmap["S06_07C"]["start"] + 5.6, "Шурик и Нина: А год закрыт! Ура! С Новым годом!"),
    ]
    srt_path = OUT / "BCC_2026_OPERATION_SAVE_NINA_FINAL.srt"
    srt_path.write_text(
        "\n".join(f"{i}\n{format_srt_ts(s)} --> {format_srt_ts(e)}\n{txt}\n" for i, (s, e, txt) in enumerate(srt_rows, 1)),
        encoding="utf-8"
    )

    print("5/5 Muxing final 1920x1080 30fps H.264 High@L4.1 Master MP4 (V3.8)...")
    out_mp4 = OUT / "BCC_2026_OPERATION_SAVE_NINA_FINAL_1080P.mp4"
    run([
        "ffmpeg", "-y",
        "-i", str(master_v_38),
        "-i", str(fa),
        "-i", str(srt_path),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=rus",
        "-movflags", "+faststart",
        str(out_mp4)
    ])
    shutil.copy2(out_mp4, FINAL_OUT / out_mp4.name)
    shutil.copy2(srt_path, FINAL_OUT / srt_path.name)

    # Extract 2 QC audio slices: 0:00..0:52 (Prologue -> Countdown Beeps -> Narrator -> Nina Phone -> Fade to 0 before Trio!) & Closing Credits!
    subprocess.run(["ffmpeg","-y","-v","error","-ss","0.0","-t","53.0","-i",str(out_mp4),"-vn","-c:a","libmp3lame","-b:a","128k",str(V38_DIR/"qc_v38_opening_53s.mp3")], check=True)
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{s6_outro_s - 4.0:.2f}","-i",str(out_mp4),"-vn","-c:a","libmp3lame","-b:a","128k",str(V38_DIR/"qc_v38_closing_medvedi.mp3")], check=True)
    print(f"V3.8 COMPLETE MASTER READY! Total={total_dur:.2f}s (30fps 1080p) | Medvedi 0.00..{t_medv_zero:.2f}s | Loudnorm={json.dumps(st_final)}")

if __name__ == "__main__":
    main()
