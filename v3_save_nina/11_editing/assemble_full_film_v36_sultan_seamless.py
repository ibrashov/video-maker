# -*- coding: utf-8 -*-
"""
BCC Corporate Film V3.6 — SEAMLESS DIALOGUE ROOM-TONE + 0:41 FIX + BEAT-SYNCED "ЕСЛИ Б Я БЫЛ СУЛТАН" DANCE MASTER
Fixes:
1. ZERO DROPOUTS INSIDE DIALOGUES: Replaces zero-muting of '-' syllables with equal-power 60ms crossfaded
   ROOM-TONE PATCHES sampled from each clip's own natural room air BEFORE loudnorm + 45ms/55ms afades + unbroken background music!
2. 0:41 FIX (S01_07A): Removes jump-cut S01_07A_pre and builds a seamless 0.45s pre-roll directly into seg_S01_07A.mp4
   (before 35mm film grain so grain stays alive with ZERO head-snap!) + unclipped "Есть!" preceded by 0.45s natural air!
3. BEAT-SYNCED "ЕСЛИ Б Я БЫЛ СУЛТАН" (sultan.mp3) IN SCENE 4 DANCE (S04_03..S04_05):
   - Background music fades out smoothly (0.5s) before dance.
   - sultan.mp3 [39.85s..57.05s] beat-matched via atempo=1.052 so:
     * S04_03 (Nina starts): drum hit + "Если б я был султан, я б имел трёх жён!"
     * S04_04 (Trio bursts in!): "И тройной красотой был бы окружён!"
     * S04_05 (Nina slips SOS note!): "Но с другой стороны, при таких делах — столько бед и забот, ах, спаси Аллах!"
     * S04_08 (SOS! card): smooth 0.5s fade-out of Sultan & return of HQ suspense music!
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
LIVE_DIR = TMP / "live_v36_clips"
LIVE_DIR.mkdir(parents=True, exist_ok=True)
AUD = V3 / "07_audio"
OUT = V3 / "12_output"
FINAL_OUT = ROOT / "output"
SULTAN_MP3 = ROOT / "sultan.mp3"
FPS, SR = 24, 48000

AUDIT_57 = {
    d["idx"]: d for d in json.loads(
        (V3 / "11_editing" / "tmp_full_audit" / "all_57_audit.json").read_text(encoding="utf-8")
    )
}
AUDIT_OLD = json.loads(
    (V3 / "11_editing" / "tmp_audit" / "s01_s02_audit.json").read_text(encoding="utf-8")
)

UNIFIED_GRADE = (
    "colorbalance=rs=0.016:gs=0.005:bs=-0.014:rm=0.008:gm=0.003:bm=-0.008:rh=0.016:gh=0.005:bh=-0.012,"
    "eq=contrast=1.03:saturation=1.04,"
    "vignette=PI/8,"
    "noise=alls=3.0:allf=t+u,"
    "fps=24,format=yuv420p"
)

# Dash-gibberish windows (m0, m1) paired with clean own-clip room-tone donor window (rt0, rt1) from the SAME raw clip!
ROOM_TONE_PATCHES_BY_IDX = {
    7:  {"patches": [(0.82, 1.45)],                   "donor": (2.78, 3.38)},
    15: {"patches": [(1.76, 2.46)],                   "donor": (3.52, 4.05)},
    23: {"patches": [(1.28, 1.96)],                   "donor": (6.60, 7.60)},
    24: {"patches": [(3.30, 3.92)],                   "donor": (5.75, 6.75)},
    27: {"patches": [(0.00, 0.36), (4.89, 5.56)],     "donor": (6.95, 7.80)},
    34: {"patches": [(0.86, 1.52)],                   "donor": (3.10, 4.20)},
    35: {"patches": [(1.74, 2.46)],                   "donor": (5.45, 6.60)},
    39: {"patches": [(1.54, 2.25), (4.45, 7.90)],     "donor": (6.45, 7.80)},
    46: {"patches": [(2.76, 3.62)],                   "donor": (4.55, 5.10)},
    49: {"patches": [(1.22, 1.78)],                   "donor": (5.30, 6.50)},
    50: {"patches": [(1.72, 2.38)],                   "donor": (4.65, 5.85)},
    53: {"patches": [(3.15, 7.90)],                   "donor": (0.00, 0.22)},
    55: {"patches": [(1.12, 1.62), (4.56, 5.24)],     "donor": (6.40, 7.60)},
    20: {"patches": [(2.35, 7.90)],                   "donor": (0.00, 0.18)},
    9:  {"patches": [(2.65, 7.90)],                   "donor": (2.35, 2.65)},
    10: {"patches": [(4.45, 7.90)],                   "donor": (0.05, 0.70)},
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

def rebuild_seamless_s01_07a():
    """Rebuild seg_S01_07A.mp4 with 0.45s pre-roll BEFORE 35mm film grain — ZERO head-snap jump cut!"""
    d5 = AUDIT_57[5]
    ty, ts = 138.0, 8.2
    b_adj = max(-0.055, min(0.055, ((ty - d5["YAVG"]) / 255.0) * 0.72))
    sat_r = max(0.88, min(1.18, ts / max(5.5, d5["SATAVG"])))
    gam = 1.04 if b_adj > 0.025 else (0.96 if b_adj < -0.025 else 1.00)
    pre_g = f"eq=brightness={b_adj:.3f}:gamma={gam:.2f}:saturation={sat_r:.2f}"
    # tpad=start_duration=0.45:start_mode=clone BEFORE UNIFIED_GRADE keeps live 35mm grain moving on frame 0!
    vf = (
        f"zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,unsharp=5:5:0.28:5:5:0.0,"
        f"tpad=start_duration=0.45:start_mode=clone,{pre_g},{UNIFIED_GRADE}"
    )
    run([
        "ffmpeg", "-y", "-ss", "0.00", "-t", "3.90", "-i", d5["file"],
        "-vf", vf, "-an", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(TMP / "seg_S01_07A_v36.mp4")
    ])

def patch_with_own_room_tone(arr: np.ndarray, m0: float, m1: float, rt0: float, rt1: float, xfade_s: float = 0.055):
    """Replace [m0, m1] with tiled own-clip room tone [rt0, rt1] using smooth equal-power 55ms crossfades (ZERO dropout!)."""
    n = len(arr)
    i0 = max(0, min(n, int(round(m0 * SR))))
    i1 = max(0, min(n, int(round(m1 * SR))))
    if i1 <= i0:
        return
    r0 = max(0, min(n - 480, int(round(rt0 * SR))))
    r1 = max(r0 + 480, min(n, int(round(rt1 * SR))))
    donor = arr[r0:r1].copy()
    # Gentle smooth loop if donor is shorter than target patch
    need = i1 - i0
    if len(donor) < need:
        # Mirror-pingpong donor so loop has zero click!
        ping = np.vstack([donor, donor[::-1]])
        reps = (need // len(ping)) + 2
        fill = np.tile(ping, (reps, 1))[:need]
    else:
        fill = donor[:need].copy()

    xf = min(int(round(xfade_s * SR)), need // 3)
    if xf > 0:
        theta = np.linspace(0.0, np.pi / 2.0, xf, dtype=np.float32)[:, None]
        # Crossfade IN at i0..i0+xf
        if i0 > 0:
            arr[i0 : i0 + xf] = arr[i0 : i0 + xf] * np.cos(theta) + fill[:xf] * np.sin(theta)
        else:
            arr[i0 : i0 + xf] = fill[:xf]
        # Middle pure room-tone fill
        arr[i0 + xf : i1 - xf] = fill[xf : need - xf]
        # Crossfade OUT at i1-xf..i1
        if i1 < n:
            arr[i1 - xf : i1] = fill[need - xf:] * np.cos(theta) + arr[i1 - xf : i1] * np.sin(theta)
        else:
            arr[i1 - xf : i1] = fill[need - xf:]
    else:
        arr[i0:i1] = fill

def normalize_speech_slice(seg_arr: np.ndarray, sid: str, target_i: float = -16.2, skip_head_fade: bool = False) -> np.ndarray:
    in_wav = LIVE_DIR / f"in_{sid}.wav"
    out_wav = LIVE_DIR / f"norm_{sid}.wav"
    p_w = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
        "-af", "highpass=f=80,acompressor=threshold=-21dB:ratio=2.4:attack=8:release=75",
        "-c:a", "pcm_s16le", str(in_wav)
    ], stdin=subprocess.PIPE)
    p_w.communicate(np.clip(seg_arr, -0.99, 0.99).tobytes())

    pr = subprocess.run([
        "ffmpeg", "-v", "info", "-i", str(in_wav),
        "-af", f"loudnorm=I={target_i}:TP=-1.8:LRA=7.0:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    m = re.search(r"\{[^{}]*input_i[^{}]*\}", pr.stderr, re.S)
    st = json.loads(m.group(0))
    dur_s = len(seg_arr) / SR
    fade_chain = (
        f",afade=t=in:st=0:d=0.045,afade=t=out:st={max(0.06, dur_s - 0.055):.3f}:d=0.055"
        if not skip_head_fade else
        f",afade=t=in:st=0:d=0.040,afade=t=out:st={max(0.06, dur_s - 0.055):.3f}:d=0.055"
    )
    af = (
        f"loudnorm=I={target_i}:TP=-1.8:LRA=7.0"
        f":measured_I={st['input_i']}:measured_TP={st['input_tp']}"
        f":measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}"
        f":offset={st['target_offset']}:linear=true{fade_chain}"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(in_wav),
        "-af", af, "-ar", str(SR), "-ac", "2", str(out_wav)
    ], check=True)
    return decode_full_f32(str(out_wav))

def main():
    print("1/4 Reusing already-built seamless S01_07A...")
    if not (TMP / "seg_S01_07A_v36.mp4").exists():
        rebuild_seamless_s01_07a()

    # Clean 58-segment spec (S01_07A_pre merged seamlessly inside seg_S01_07A_v36.mp4!)
    SEG_SPECS = [
        ("S01_01",  "seg_S01_01.mp4",      None, None, 0.0, "mute", 0.0),
        ("S01_02",  "seg_S01_02.mp4",      12, AUDIT_57[12]["file"], 0.00, "foley", 0.35),
        ("S01_03A", "seg_S01_03A.mp4",     11, AUDIT_57[11]["file"], 0.00, "speech", 0.0),
        ("S01_03B", "seg_S01_03B.mp4",     10, AUDIT_57[10]["file"], 0.80, "speech", 0.0),
        ("S01_04A", "seg_S01_04A.mp4",      9, AUDIT_57[9]["file"],  0.00, "speech", 0.0),
        ("S01_04B", "seg_S01_04B.mp4",      8, AUDIT_57[8]["file"],  0.00, "speech", 0.0),
        ("S01_05",  "seg_S01_05.mp4",       7, AUDIT_57[7]["file"],  0.00, "speech", 0.0),
        ("S01_06",  "seg_S01_06.mp4",       6, AUDIT_57[6]["file"],  0.20, "speech", 0.0),
        ("S01_07A", "seg_S01_07A_v36.mp4",  5, AUDIT_57[5]["file"],  0.00, "speech_07a", 0.0),
        ("S01_07B", "seg_S01_07B.mp4",      4, AUDIT_57[4]["file"],  0.25, "speech", 0.0),
        ("S01_07C", "seg_S01_07C.mp4",      2, AUDIT_57[2]["file"],  0.00, "foley",  0.52),
        ("S01_07D", "seg_S01_07D.mp4",      1, AUDIT_57[1]["file"],  0.20, "foley",  0.32),
        ("S01_08",  "seg_S01_08.mp4",      None, None, 0.0, "mute", 0.0),

        ("S02_01A", "seg_S02_01A.mp4",     17, AUDIT_57[17]["file"], 0.00, "speech", 0.0),
        ("S02_02",  "seg_S02_02.mp4",      None, AUDIT_OLD["S02_02"]["file"], 0.20, "speech", 0.0),
        ("S02_03A", "seg_S02_03A.mp4",     16, AUDIT_57[16]["file"], 0.10, "speech", 0.0),
        ("S02_03B", "seg_S02_03B.mp4",     15, AUDIT_57[15]["file"], 0.00, "speech", 0.0),
        ("S02_06",  "seg_S02_06.mp4",      None, None, 0.0, "mute", 0.0),
        ("S02_07",  "seg_S02_07.mp4",      None, AUDIT_OLD["S02_07"]["file"], 0.30, "speech", 0.0),
        ("S02_08",  "seg_S02_08.mp4",      14, AUDIT_57[14]["file"], 0.25, "speech", 0.0),
        ("S02_09",  "seg_S02_09.mp4",      13, AUDIT_57[13]["file"], 0.00, "speech", 0.0),

        ("S03_01",  "seg_S03_01.mp4",      57, AUDIT_57[57]["file"], 0.00, "speech", 0.0),
        ("S03_02A", "seg_S03_02A.mp4",     56, AUDIT_57[56]["file"], 0.10, "speech", 0.0),
        ("S03_02B", "seg_S03_02B.mp4",     55, AUDIT_57[55]["file"], 0.00, "speech", 0.0),
        ("S03_03A", "seg_S03_03A.mp4",     54, AUDIT_57[54]["file"], 0.00, "speech", 0.0),
        ("S03_03B", "seg_S03_03B.mp4",     53, AUDIT_57[53]["file"], 0.00, "speech", 0.0),
        ("S03_06A", "seg_S03_06A.mp4",     51, AUDIT_57[51]["file"], 0.20, "speech", 0.0),
        ("S03_06B", "seg_S03_06B.mp4",     50, AUDIT_57[50]["file"], 0.10, "speech", 0.0),
        ("S03_07A", "seg_S03_07A.mp4",     49, AUDIT_57[49]["file"], 0.10, "speech", 0.0),
        ("S03_07B", "seg_S03_07B.mp4",     48, AUDIT_57[48]["file"], 0.10, "speech", 0.0),
        ("S03_08",  "seg_S03_08.mp4",      47, AUDIT_57[47]["file"], 0.00, "speech", 0.0),

        ("S04_01A", "seg_S04_01A.mp4",     46, AUDIT_57[46]["file"], 0.00, "speech", 0.0),
        ("S04_01B", "seg_S04_01B.mp4",     45, AUDIT_57[45]["file"], 0.20, "speech", 0.0),
        ("S04_03",  "seg_S04_03.mp4",      44, AUDIT_57[44]["file"], 0.20, "mute",   0.0),
        ("S04_04",  "seg_S04_04.mp4",      43, AUDIT_57[43]["file"], 0.20, "mute",   0.0),
        ("S04_05",  "seg_S04_05.mp4",      42, AUDIT_57[42]["file"], 0.20, "mute",   0.0),
        ("S04_08",  "seg_S04_08.mp4",      None, None, 0.0, "mute", 0.0),
        ("S04_09",  "seg_S04_09.mp4",      41, AUDIT_57[41]["file"], 0.00, "speech", 0.0),

        ("S05_01A", "seg_S05_01A.mp4",     40, AUDIT_57[40]["file"], 0.60, "speech", 0.0),
        ("S05_01B", "seg_S05_01B.mp4",     39, AUDIT_57[39]["file"], 0.20, "speech", 0.0),
        ("S05_05A", "seg_S05_05A.mp4",     37, AUDIT_57[37]["file"], 0.10, "speech", 0.0),
        ("S05_05B", "seg_S05_05B.mp4",     36, AUDIT_57[36]["file"], 0.10, "speech", 0.0),
        ("S05_08A", "seg_S05_08A.mp4",     35, AUDIT_57[35]["file"], 0.00, "speech", 0.0),
        ("S05_08B", "seg_S05_08B.mp4",     34, AUDIT_57[34]["file"], 0.10, "speech", 0.0),
        ("S05_09",  "seg_S05_09.mp4",      33, AUDIT_57[33]["file"], 0.20, "foley",  0.45),
        ("S05_10A", "seg_S05_10A.mp4",     32, AUDIT_57[32]["file"], 0.40, "foley",  0.40),
        ("S05_10B", "seg_S05_10B.mp4",     31, AUDIT_57[31]["file"], 1.20, "foley",  0.50),
        ("S05_12A", "seg_S05_12A.mp4",     28, AUDIT_57[28]["file"], 0.10, "speech", 0.0),
        ("S05_12B", "seg_S05_12B.mp4",     27, AUDIT_57[27]["file"], 0.18, "speech", 0.0),

        ("S06_01A", "seg_S06_01A.mp4",     26, AUDIT_57[26]["file"], 0.00, "speech", 0.0),
        ("S06_01B", "seg_S06_01B.mp4",     25, AUDIT_57[25]["file"], 0.30, "speech", 0.0),
        ("S06_04A", "seg_S06_04A.mp4",     24, AUDIT_57[24]["file"], 0.10, "speech", 0.0),
        ("S06_04B", "seg_S06_04B.mp4",     23, AUDIT_57[23]["file"], 0.05, "speech", 0.0),
        ("S06_06",  "seg_S06_06.mp4",      18, AUDIT_57[18]["file"], 0.20, "mute",   0.0),
        ("S06_07A", "seg_S06_07A.mp4",     21, AUDIT_57[21]["file"], 0.00, "speech", 0.0),
        ("S06_07B", "seg_S06_07B.mp4",     20, AUDIT_57[20]["file"], 0.10, "speech", 0.0),
        ("S06_07C", "seg_S06_07C.mp4",     19, AUDIT_57[19]["file"], 0.20, "speech", 0.0),
        ("S06_08",  "seg_S06_08.mp4",      None, None, 0.0, "mute", 0.0),
    ]

    v_files = []
    timeline = []
    t_cur = 0.0
    for sid, vname, idx, rsrc, rstart, amode, fvol in SEG_SPECS:
        vp = TMP / vname
        d = ffprobe_dur(vp)
        timeline.append({
            "shot_id": sid, "idx": idx, "raw_src": rsrc, "raw_start": rstart,
            "amode": amode, "foley_vol": fvol, "start": t_cur, "end": t_cur + d, "dur": d
        })
        t_cur += d
        v_files.append(vp)

    total_dur = t_cur
    tmap = {x["shot_id"]: x for x in timeline}
    (TMP / "vlist_v36.txt").write_text("\n".join(f"file '{p.as_posix()}'" for p in v_files), encoding="utf-8")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "vlist_v36.txt"), "-c:v", "copy", str(TMP / "master_v_v36.mp4")])

    print(f"2/4 Room-tone patching all dialogue clips & building {total_dur:.3f}s sample-locked stem...")
    total_samples = int(round(total_dur * SR))
    dx_buf = np.zeros((total_samples, 2), dtype=np.float32)
    ACOUSTIC_SYNC_OFFSET_S = 0.035

    for seg in timeline:
        sid = seg["shot_id"]
        amode = seg["amode"]
        if amode == "mute" or not seg["raw_src"]:
            continue

        full_a = decode_full_f32(seg["raw_src"])
        idx = seg["idx"]
        if idx in ROOM_TONE_PATCHES_BY_IDX:
            spec = ROOM_TONE_PATCHES_BY_IDX[idx]
            rt0, rt1 = spec["donor"]
            for m0, m1 in spec["patches"]:
                patch_with_own_room_tone(full_a, m0, m1, rt0, rt1, xfade_s=0.055)

        if amode == "speech_07a":
            # Prepend 0.45s of #05's own calm tail room tone (5.80..6.25s) smoothly ahead of 0.00s so "Есть!" is 100% unclipped!
            n_pre = int(round(0.45 * SR))
            n_main = int(round(3.90 * SR))
            r_start = int(round(5.80 * SR))
            pre_rt = full_a[r_start : r_start + n_pre].copy()
            main_sp = full_a[0 : n_main].copy()
            # Tiny 10ms crossfade at the seam so "Йесть!" at sample 0 starts with 100% full consonant clarity!
            xf = int(0.010 * SR)
            th = np.linspace(0.0, np.pi / 2.0, xf, dtype=np.float32)[:, None]
            pre_rt[-xf:] = pre_rt[-xf:] * np.cos(th) + main_sp[:xf] * np.sin(th)
            sl = np.vstack([pre_rt, main_sp[xf:]])
            sl = normalize_speech_slice(sl, sid, target_i=-16.2, skip_head_fade=True)
        elif amode == "foley":
            s0 = int(round(seg["raw_start"] * SR))
            s1 = min(len(full_a), s0 + int(round(seg["dur"] * SR)))
            sl = full_a[s0:s1].copy() * seg["foley_vol"]
            rf_i, rf_o = min(int(0.045 * SR), len(sl)//4), min(int(0.055 * SR), len(sl)//4)
            sl[:rf_i] *= np.linspace(0.0, 1.0, rf_i, dtype=np.float32)[:, None]
            sl[-rf_o:] *= np.linspace(1.0, 0.0, rf_o, dtype=np.float32)[:, None]
        else:
            s0 = int(round(seg["raw_start"] * SR))
            s1 = min(len(full_a), s0 + int(round(seg["dur"] * SR)))
            sl = full_a[s0:s1].copy()
            target_lufs = -15.2 if sid == "S06_07C" else -16.2
            sl = normalize_speech_slice(sl, sid, target_i=target_lufs)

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

    narr_d01 = V3 / "11_editing" / "tmp_s12" / "narrator_d01_crisp.wav"
    narr_dur = ffprobe_dur(narr_d01)
    mix_wav_at(narr_d01, 2.10, gain=1.15)

    # Punctual SFX
    mix_wav_at(AUD / "sfx/sfx_brake_screech.wav",  tmap["S01_07D"]["end"] - 1.25, gain=0.85)
    mix_wav_at(AUD / "sfx/sfx_phone_ring.wav",     tmap["S01_08"]["start"] + 0.15, gain=0.40, max_dur=3.2)
    mix_wav_at(AUD / "sfx/sfx_whatsapp_ping.wav",  tmap["S02_06"]["start"] + 0.10, gain=0.72)
    mix_wav_at(AUD / "sfx/sfx_papers_scatter.wav", tmap["S05_09"]["start"] + 1.35, gain=0.68)
    mix_wav_at(AUD / "sfx/sfx_cord_tangle.wav",    tmap["S05_10A"]["start"] + 0.80, gain=0.52)
    mix_wav_at(AUD / "sfx/sfx_chair_thud.wav",     tmap["S05_10B"]["start"] + 2.15, gain=0.74)

    print("3/4 Building unbroken continuous music beds + Beat-Synced 'Если б я был султан' in Scene 4...")
    s1_e = tmap["S01_08"]["end"]
    s2_e = tmap["S02_09"]["end"]
    s3_e = tmap["S03_08"]["end"]
    s4_dance_s = tmap["S04_03"]["start"]
    s4_dance_e = tmap["S04_05"]["end"]
    s4_sos_s   = tmap["S04_08"]["start"]
    s4_e       = tmap["S04_09"]["end"]
    s5_e       = tmap["S05_12B"]["end"]

    print(f"   Dance window: {s4_dance_s:.2f}s .. {s4_dance_e:.2f}s (Trio cut at {tmap['S04_04']['start']:.2f}s, Nina SOS dance at {tmap['S04_05']['start']:.2f}s, SOS card at {s4_sos_s:.2f}s)")

    def make_bed(src_wav, dur, vol, out_wav, fo=0.45):
        run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src_wav), "-t", f"{dur:.3f}",
            "-af", f"volume={vol:.3f},afade=t=in:st=0:d=0.35,afade=t=out:st={max(0.1, dur-fo):.3f}:d={fo:.2f}",
            "-ar", str(SR), "-ac", "2", str(out_wav)
        ])

    def make_mx(src_wav, dur, vol_expr, out_wav, fo=0.55):
        run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src_wav), "-t", f"{dur:.3f}",
            "-af", f"highpass=f=70,lowpass=f=9500,volume='{vol_expr}':eval=frame,afade=t=in:st=0:d=0.35,afade=t=out:st={max(0.1, dur-fo):.3f}:d={fo:.2f}",
            "-ar", str(SR), "-ac", "2", str(out_wav)
        ])

    # Continuous room ambience beds
    make_bed(AUD / "ambience/amb_mountain_morning.wav", s1_e,        0.21, TMP / "amb36_s1.wav")
    make_bed(AUD / "ambience/amb_bcc_office.wav",       s2_e - s1_e, 0.25, TMP / "amb36_s2.wav")
    make_bed(AUD / "ambience/amb_kidnappers_hq.wav",    s5_e - s2_e, 0.25, TMP / "amb36_s345.wav")
    make_bed(AUD / "ambience/amb_festive_hall.wav",     total_dur - s5_e, 0.25, TMP / "amb36_s6.wav")

    # Continuous music beds (with smooth 0.5s fade-out right at s4_dance_s - 0.5s before Sultan enters, and tense return at SOS card!)
    s1_card_t = tmap["S01_08"]["start"]
    make_mx(AUD / "music/mx_01_morning_road.wav", s1_e,
            f"if(lt(t,5.8),0.22,if(gt(t,{s1_card_t-0.2:.2f}),0.22,0.065))", TMP / "mx36_s1.wav")
    make_mx(AUD / "music/mx_02_office_rush.wav", s2_e - s1_e, "0.060", TMP / "mx36_s2.wav")
    # Continuous HQ music spanning S03_01 .. S04_01B, fading out smoothly over 0.50s right before S04_03 dance!
    make_mx(AUD / "music/mx_03_kidnappers_hq.wav", s4_dance_s - s2_e, "0.070", TMP / "mx36_s3_to_dance.wav", fo=0.50)

    # BEAT-SYNCED "ЕСЛИ Б Я БЫЛ СУЛТАН" (sultan.mp3 [40.10s .. 57.60s], atempo=1.052):
    # Starts at s4_dance_s - 0.30s (drum pickup), hits vocal "Если б я был султан..." on S04_03,
    # hits "И тройной красотой был бы окружён!" right as the Trio bursts in on S04_04 (+5.20s!),
    # hits "Но с другой стороны, при таких делах — столько бед и забот, ах, спаси Аллах!" on S04_05 (+9.80s!),
    # and fades out smoothly over 0.50s right onto S04_08 SOS! card (+16.20s..+16.65s)!
    sultan_dur_target = (s4_dance_e - s4_dance_s) + 0.25  # Ends cleanly right after 'Ах, спаси Аллах!' BEFORE 'Неплохо'!
    sultan_wav = TMP / "sultan_dance_synced.wav"
    run([
        "ffmpeg", "-y", "-ss", "40.65", "-t", "16.50", "-i", str(SULTAN_MP3),
        "-af", (
            f"atempo=1.002,atrim=0:{sultan_dur_target:.3f},"
            f"afade=t=in:st=0:d=0.28,afade=t=out:st={sultan_dur_target - 0.48:.3f}:d=0.48"
        ),
        "-ar", str(SR), "-ac", "2", str(sultan_wav)
    ])
    sultan_norm = LIVE_DIR / "sultan_norm.wav"
    pr_s = subprocess.run(["ffmpeg","-v","info","-i",str(sultan_wav),"-af","loudnorm=I=-15.4:TP=-1.8:LRA=7.0:print_format=json","-f","null","-"], capture_output=True, text=True, check=True)
    st_s = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", pr_s.stderr, re.S).group(0))
    af_s = f"loudnorm=I=-15.4:TP=-1.8:LRA=7.0:measured_I={st_s['input_i']}:measured_TP={st_s['input_tp']}:measured_LRA={st_s['input_lra']}:measured_thresh={st_s['input_thresh']}:offset={st_s['target_offset']}:linear=true"
    run(["ffmpeg", "-y", "-i", str(sultan_wav), "-af", af_s, "-ar", str(SR), "-ac", "2", str(sultan_norm)])

    # Return suspenseful HQ / rescue music right on SOS! card (s4_sos_s -> s5_e)!
    sl_s = tmap["S05_09"]["start"] - s4_sos_s
    sl_e = tmap["S05_10B"]["end"] - s4_sos_s
    sos_end_rel = tmap["S04_08"]["end"] - s4_sos_s
    make_mx(AUD / "music/mx_05_rescue_chase.wav", s5_e - s4_sos_s,
            f"if(lt(t,{sos_end_rel:.2f}),0.22,if(between(t,{sl_s:.2f},{sl_e:.2f}),0.25,0.068))", TMP / "mx36_sos_s5.wav")

    f6_d_s, f6_d_e = tmap["S06_06"]["start"] - s5_e, tmap["S06_06"]["end"] - s5_e
    f6_t_s = tmap["S06_07C"]["start"] + 5.2 - s5_e
    make_mx(AUD / "music/mx_06_finale_celebration.wav", total_dur - s5_e,
            f"if(between(t,{f6_d_s:.2f},{f6_d_e:.2f}),0.38,if(gt(t,{f6_t_s:.2f}),0.32,0.080))", TMP / "mx36_s6.wav")

    mix_buf = dx_buf.copy()
    for wp, st_s, gain in [
        (TMP / "amb36_s1.wav", 0.0, 1.0),
        (TMP / "amb36_s2.wav", s1_e, 1.0),
        (TMP / "amb36_s345.wav", s2_e, 1.0),
        (TMP / "amb36_s6.wav", s5_e, 1.0),
        (TMP / "mx36_s1.wav", 0.0, 1.0),
        (TMP / "mx36_s2.wav", s1_e, 1.0),
        (TMP / "mx36_s3_to_dance.wav", s2_e, 1.0),
        (sultan_norm, s4_dance_s - 0.30, 0.95),     # <-- ICONIC SULTAN DANCE SEQUENCE!
        (TMP / "mx36_sos_s5.wav", s4_sos_s, 1.0),   # <-- Suspenseful return on SOS! card!
        (TMP / "mx36_s6.wav", s5_e, 1.0),
    ]:
        b = decode_full_f32(str(wp)) * gain
        b0 = max(0, int(round(st_s * SR)))
        b1 = min(total_samples, b0 + len(b))
        if b1 > b0:
            mix_buf[b0:b1] += b[:b1 - b0]

    fade_n = int(0.85 * SR)
    mix_buf[-fade_n:] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)[:, None]

    pm = TMP / "pre_master_v36.wav"
    pf = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
        "-c:a", "pcm_s16le", str(pm)
    ], stdin=subprocess.PIPE)
    pf.communicate(np.clip(mix_buf, -0.99, 0.99).tobytes())

    pr2 = subprocess.run([
        "ffmpeg", "-v", "info", "-i", str(pm),
        "-af", "loudnorm=I=-14.0:TP=-1.6:LRA=8.0:print_format=json", "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    st2 = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", pr2.stderr, re.S).group(0))
    af2 = (
        f"loudnorm=I=-14.0:TP=-1.6:LRA=8.0"
        f":measured_I={st2['input_i']}:measured_TP={st2['input_tp']}"
        f":measured_LRA={st2['input_lra']}:measured_thresh={st2['input_thresh']}"
        f":offset={st2['target_offset']}:linear=true"
    )
    fa = TMP / "final_audio_v36.wav"
    run(["ffmpeg", "-y", "-i", str(pm), "-af", af2, "-ar", str(SR), "-ac", "2", str(fa)])

    # Synced SRT subtitles
    srt_rows = [
        (2.10, 2.10 + narr_dur, "Диктор: Каждый день Нина отправлялась на работу из Фабричного посёлка: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"),
        (tmap["S01_03A"]["start"] + 0.1, tmap["S01_03A"]["start"] + 4.7, "Нина: — Так… комиссии проверены, карточки и сейфы учтены!"),
        (tmap["S01_03B"]["start"] + 0.2, tmap["S01_03B"]["start"] + 3.6, "Нина: — АИС ОИП работает! Едем на работу!"),
        (tmap["S01_04A"]["start"] + 0.1, tmap["S01_04A"]["start"] + 2.5, "Нина: — Да, коллеги, я уже в пути!"),
        (tmap["S01_04B"]["start"] + 0.2, tmap["S01_04B"]["start"] + 4.6, "Нина: — Не могу согласовать заявку за рулём и закрыть тикет голосом!"),
        (tmap["S01_05"]["start"] + 0.1,  tmap["S01_05"]["start"] + 7.2,  "Бывалый: — Нина! Забираем тебя! Товарищ Сахов влюблён — реши его проблемы!"),
        (tmap["S01_06"]["start"] + 0.2,  tmap["S01_06"]["start"] + 4.5,  "Нина: — У вас что, своих нет? Без меня и так хватает своих людей!"),
        (tmap["S01_07A"]["start"] + 0.45, tmap["S01_07A"]["start"] + 4.1, "Балбес: — Есть… но они у нас процессы не запускают…"),
        (tmap["S01_07B"]["start"] + 0.1, tmap["S01_07B"]["start"] + 3.6, "Балбес: — …а только пьют кофе и болтают целый день!"),

        (tmap["S02_01A"]["start"] + 0.1, tmap["S02_01A"]["start"] + 2.8, "Коллега: — Шурик, что тебя беспокоит?"),
        (tmap["S02_02"]["start"] + 0.3,  tmap["S02_02"]["start"] + 7.8,  "Шурик: — Сначала пишут на почту, потом звонят, пишут в WhatsApp — а потом спрашивают, почему мы не ответили!"),
        (tmap["S02_03A"]["start"] + 0.1, tmap["S02_03A"]["start"] + 4.1, "Коллега: — Ясно, случай тяжёлый! Главное, не нервничай!"),
        (tmap["S02_03B"]["start"] + 0.1, tmap["S02_03B"]["start"] + 3.6, "Коллега: — Терпения тебе и сил… всё решится!"),
        (tmap["S02_07"]["start"] + 0.8,  tmap["S02_07"]["start"] + 7.2,  "Шурик: — Нина?! Похищена?! Я должна её спасти! Работа подождёт — она мой лучший друг!"),
        (tmap["S02_08"]["start"] + 0.1,  tmap["S02_08"]["start"] + 6.0,  "Коллега: — Тебе не стоит идти одной! У вас текучка — без тебя всё завалится!"),
        (tmap["S02_09"]["start"] + 0.2,  tmap["S02_09"]["start"] + 4.8,  "Коллега: — Вернись! У вас ещё семьдесят восемь необработанных обращений!"),

        (tmap["S03_01"]["start"] + 0.1,  tmap["S03_01"]["start"] + 5.3,  "Бывалый: — Нина, переходите к нам! У нас перспективы и карьера!"),
        (tmap["S03_02A"]["start"] + 0.1, tmap["S03_02A"]["start"] + 3.3, "Нина: — Ни за что! Я своих не бросаю!"),
        (tmap["S03_02B"]["start"] + 0.1, tmap["S03_02B"]["start"] + 6.3, "Нина: — А мои процессы: счета, электронные каналы, РГУ… без меня встанут!"),
        (tmap["S03_03A"]["start"] + 0.1, tmap["S03_03A"]["start"] + 4.0, "Балбес: — Какие ещё свои? У нас лучше, чем у вас!"),
        (tmap["S03_03B"]["start"] + 0.2, tmap["S03_03B"]["start"] + 2.9, "Тупой: — Спросим у соседнего отдела!"),
        (tmap["S03_06A"]["start"] + 0.2, tmap["S03_06A"]["start"] + 3.5, "Товарищ Сахов: — Нина, я без тебя не могу жить!"),
        (tmap["S03_06B"]["start"] + 0.1, tmap["S03_06B"]["start"] + 4.4, "Товарищ Сахов: — Прошу, переходи ко мне… я тебе все условия сделаю!"),
        (tmap["S03_07A"]["start"] + 0.2, tmap["S03_07A"]["start"] + 5.1, "Нина: — Вы не банк… вы хитрецы! Смотрите только на выгоду!"),
        (tmap["S03_07B"]["start"] + 0.1, tmap["S03_07B"]["start"] + 2.8, "Нина: — Я ни за что к вам не перейду!"),
        (tmap["S03_08"]["start"] + 0.2,  tmap["S03_08"]["start"] + 7.0,  "Бывалый: — Вот поэтому мы вас и пригласили! Нам нужен ваш ум!"),

        (tmap["S04_01A"]["start"] + 0.2, tmap["S04_01A"]["start"] + 4.6, "Бывалый: — Нина, покажете способности… потанцуем?"),
        (tmap["S04_01B"]["start"] + 0.2, tmap["S04_01B"]["start"] + 4.4, "Нина: — С удовольствием! Это высшая операционная магия!"),
        (tmap["S04_09"]["start"] + 0.1,  tmap["S04_09"]["start"] + 4.8,  "Балбес: — Ох… мы не освоили, но заявку на обучение уже создали!"),

        (tmap["S05_01A"]["start"] + 0.7, tmap["S05_01A"]["start"] + 5.8, "Шурик: — Всем здравствуйте! Где Нина? Где ваш товарищ Сахов?"),
        (tmap["S05_01B"]["start"] + 0.3, tmap["S05_01B"]["start"] + 4.1, "Шурик: — Я Шурик… я пришла спасти Нину!"),
        (tmap["S05_05A"]["start"] + 0.1, tmap["S05_05A"]["start"] + 3.9, "Балбес: — Как ты её спасёшь одна, с одной папкой в руке?"),
        (tmap["S05_05B"]["start"] + 0.1, tmap["S05_05B"]["start"] + 4.1, "Тупой: — А как же твои процессы? Как ты их одних оставила?"),
        (tmap["S05_08A"]["start"] + 0.1, tmap["S05_08A"]["start"] + 5.3, "Шурик: — У меня целая команда… справится и с переводами, и с цифровым тенге!"),
        (tmap["S05_08B"]["start"] + 0.2, tmap["S05_08B"]["start"] + 2.9, "Шурик: — Главное… спасти друга!"),
        (tmap["S05_12A"]["start"] + 0.1, tmap["S05_12A"]["start"] + 4.2, "Нина: — Шурик! Ты пришла меня спасти?"),
        (tmap["S05_12B"]["start"] + 0.3, tmap["S05_12B"]["start"] + 6.5, "Шурик: — Конечно! Мы своих не бросаем! Мы… одна команда!"),

        (tmap["S06_01A"]["start"] + 0.1, tmap["S06_01A"]["start"] + 3.6, "Бывалый: — Всё, сдаёмся! Только не приводите аудит!"),
        (tmap["S06_01B"]["start"] + 0.2, tmap["S06_01B"]["start"] + 3.0, "Тупой: — Можно без замечаний и штрафов?"),
        (tmap["S06_04A"]["start"] + 0.3, tmap["S06_04A"]["start"] + 5.4, "Шурик: — Если всё исправите до конца года… штрафов не будет!"),
        (tmap["S06_04B"]["start"] + 0.4, tmap["S06_04B"]["start"] + 5.6, "Нина: — А не успеете… не получите тринадцатую зарплату и KPI!"),
        (tmap["S06_07A"]["start"] + 0.1, tmap["S06_07A"]["start"] + 5.9, "Шурик: — Коллеги! Партнёры сопровождаются, платежи и переводы прошли без зависаний!"),
        (tmap["S06_07B"]["start"] + 0.1, tmap["S06_07B"]["start"] + 2.3, "Нина: — Процессы работают!"),
        (tmap["S06_07C"]["start"] + 0.3, tmap["S06_07C"]["start"] + 5.6, "Шурик и Нина: — А год — закрыт! Ура! С Новым годом!"),
    ]
    srt_path = OUT / "BCC_2026_OPERATION_SAVE_NINA_FINAL.srt"
    srt_path.write_text(
        "\n".join(f"{i}\n{format_srt_ts(s)} --> {format_srt_ts(e)}\n{txt}\n" for i, (s, e, txt) in enumerate(srt_rows, 1)),
        encoding="utf-8"
    )

    print("4/4 Fast lossless video stream-copy mux with polished Sultan & seamless dialogues...")
    out_mp4 = OUT / "BCC_2026_OPERATION_SAVE_NINA_FINAL_1080P.mp4"
    tmp_mux = TMP / "remux_v36b.mp4"
    run([
        "ffmpeg", "-y",
        "-i", str(out_mp4),
        "-i", str(fa),
        "-i", str(srt_path),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=rus",
        "-movflags", "+faststart",
        str(tmp_mux)
    ])
    shutil.copy2(tmp_mux, out_mp4)
    shutil.copy2(out_mp4, FINAL_OUT / out_mp4.name)
    shutil.copy2(srt_path, FINAL_OUT / srt_path.name)

    # Extract 3 QC verification MP3s: 0:41 Balbes, 02:00+02:18 seamless room-tone dialogue, and 02:47..03:09 Sultan dance!
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{tmap['S01_06']['end']-1.0:.2f}","-t","7.0","-i",str(out_mp4),"-vn","-c:a","libmp3lame","-b:a","128k",str(TMP/"qc_v36_041_balbes.mp3")], check=True)
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{tmap['S03_02B']['start']:.2f}","-t","24.0","-i",str(out_mp4),"-vn","-c:a","libmp3lame","-b:a","128k",str(TMP/"qc_v36_seamless_dialog.mp3")], check=True)
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{s4_dance_s-2.0:.2f}","-t","21.0","-i",str(out_mp4),"-vn","-c:a","libmp3lame","-b:a","128k",str(TMP/"qc_v36_sultan_dance.mp3")], check=True)
    print(f"V3.6 SULTAN SEAMLESS MASTER READY! Duration={total_dur:.2f}s | Loudnorm={json.dumps(st2)}")

if __name__ == "__main__":
    main()
