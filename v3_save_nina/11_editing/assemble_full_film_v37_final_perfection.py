# -*- coding: utf-8 -*-
"""
BCC Corporate Film V3.7 — FINAL CINEMA MASTER
Fixes:
1. ZERO EMPTY PAUSES / BROKEN INTONATION ON '-' DASHES:
   - All 11 dash-affected live clips (01:18, 02:00-02:05, 02:18-02:21, 02:23-02:25, 02:40-02:42,
     03:20-03:23, 03:35-03:42, 04:07-04:08, 04:20-04:27) have the extra '-' syllable REMOVED completely
     from BOTH video and audio together, joined with a natural 0.125s (3-frame) own-room-tone comma breath
     and clean A->B multi-camera framing (1.00x Medium -> 1.09x Close-Up) so every line flows as ONE
     unbroken, emotional human sentence with ZERO dead pause and 100% locked lip-sync!
2. "ЕСЛИ Б Я БЫЛ СУЛТАН" CONTINUATION IN FINALE DANCE (S06_06):
   - Scene 4 dance stops sultan.mp3 at 57.05s ("...ах, спаси Аллах!" right before SOS! card).
   - Scene 6 7-character dance (S06_06, extended cleanly to 7.20s) resumes sultan.mp3 at 57.05s with the
     FULL joyful chorus ("Неплохо очень иметь три жены! Но очень плохо с другой стороны!"), fading out
     smoothly (0.50s) right as Shurik begins speaking "Коллеги! Партнёры сопровождаются..."!
"""
import concurrent.futures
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
V37_DIR.mkdir(parents=True, exist_ok=True)
GFX = V3 / "06_graphics"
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

# 11 Spliced Multi-Cam Live Segments: (sid, idx, scene_tag, st, end_t, [(cut0, cut1), ...], donor_rt0, fade_out_v)
SPLICES_11 = {
    "S02_03B": (15, "S02", 0.00, 5.80, [(1.62, 2.66)], 3.60, 0.0),
    "S03_02B": (55, "S03", 0.00, 6.45, [(1.16, 1.84), (4.58, 5.24)], 6.50, 0.0),
    "S03_06B": (50, "S03", 0.10, 4.55, [(1.74, 2.70)], 4.70, 0.0),
    "S03_07A": (49, "S03", 0.10, 5.25, [(1.22, 1.96)], 5.35, 0.0),
    "S04_01A": (46, "S04", 0.00, 5.80, [(2.80, 3.72)], 4.60, 0.0),
    "S05_01B": (39, "S05", 0.20, 4.35, [(1.56, 2.46)], 6.50, 0.0),
    "S05_08A": (35, "S05", 0.00, 5.45, [(1.75, 2.46)], 5.50, 0.0),
    "S05_08B": (34, "S05", 0.10, 3.05, [(0.88, 2.04)], 3.20, 0.0),
    "S05_12B": (27, "S05", 0.36, 6.75, [(4.90, 5.63)], 7.00, 0.35),
    "S06_04A": (24, "S06", 0.10, 5.60, [(3.02, 4.06)], 5.80, 0.0),
    "S06_04B": (23, "S06", 0.25, 6.35, [(1.32, 2.22)], 6.70, 0.0),
}

# Remaining tail-only room-tone trims (at END of clip, never mid-sentence!)
TAIL_PATCHES_BY_IDX = {
    7:  {"patches": [(0.82, 1.45)], "donor": (2.78, 3.38)},  # background echo behind non-speaking trio
    53: {"patches": [(3.15, 7.90)], "donor": (0.00, 0.22)},
    20: {"patches": [(2.35, 7.90)], "donor": (0.00, 0.18)},
    9:  {"patches": [(2.65, 7.90)], "donor": (2.35, 2.65)},
    10: {"patches": [(4.45, 7.90)], "donor": (0.05, 0.70)},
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

def pre_grade_for(scene_tag: str, yavg: float, satavg: float) -> str:
    targets = {
        "S01_EXT": (138.0, 8.2), "S01_CAR": (103.0, 10.8), "S02": (85.0, 12.8),
        "S03": (92.0, 21.0), "S04": (94.0, 20.5), "S05": (91.0, 19.5), "S06": (91.0, 25.5),
    }
    ty, ts = targets.get(scene_tag, (95.0, 18.0))
    b_adj = max(-0.055, min(0.055, ((ty - yavg) / 255.0) * 0.72))
    sat_r = max(0.88, min(1.18, ts / max(5.5, satavg)))
    gam = 1.04 if b_adj > 0.025 else (0.96 if b_adj < -0.025 else 1.00)
    return f"eq=brightness={b_adj:.3f}:gamma={gam:.2f}:saturation={sat_r:.2f}"

def normalize_speech_slice(seg_arr: np.ndarray, sid: str, target_i: float = -16.2) -> np.ndarray:
    in_wav = V37_DIR / f"in_{sid}.wav"
    out_wav = V37_DIR / f"norm_{sid}.wav"
    p_w = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
        "-af", "highpass=f=80,acompressor=threshold=-21dB:ratio=2.4:attack=8:release=75",
        "-c:a", "pcm_s16le", str(in_wav)
    ], stdin=subprocess.PIPE)
    p_w.communicate(np.clip(seg_arr, -0.99, 0.99).tobytes())

    pr = subprocess.run([
        "ffmpeg", "-v", "info", "-i", str(in_wav),
        "-af", f"loudnorm=I={target_i}:TP=-1.8:LRA=7.0:print_format=json", "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    st = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", pr.stderr, re.S).group(0))
    dur_s = len(seg_arr) / SR
    af = (
        f"loudnorm=I={target_i}:TP=-1.8:LRA=7.0"
        f":measured_I={st['input_i']}:measured_TP={st['input_tp']}"
        f":measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}"
        f":offset={st['target_offset']}:linear=true,"
        f"afade=t=in:st=0:d=0.045,afade=t=out:st={max(0.06, dur_s - 0.055):.3f}:d=0.055"
    )
    run(["ffmpeg", "-y", "-i", str(in_wav), "-af", af, "-ar", str(SR), "-ac", "2", str(out_wav)])
    return decode_full_f32(str(out_wav))

def build_one_spliced_segment(sid: str):
    """Build both frame-accurate multi-cam video seg_{sid}_v37.mp4 AND sample-locked audio norm_{sid}.wav!"""
    idx, scene_tag, st, end_t, cuts, rt0, fade_out_v = SPLICES_11[sid]
    d = AUDIT_57[idx]
    src = d["file"]
    pg = pre_grade_for(scene_tag, d["YAVG"], d["SATAVG"])

    kept = []
    cur = st
    for c0, c1 in cuts:
        kept.append((cur, c0))
        cur = c1
    kept.append((cur, end_t))

    # 1. Build video sub-parts with alternating Cam A (1.00x) -> Cam B (1.09x Close-Up) framing + 3-frame (0.125s) comma hold!
    sub_v_paths = []
    for k_i, (a, b) in enumerate(kept):
        dur_k = round(b - a, 3)
        # Quantize to exact 24fps frame count so video and audio sub-parts match to the exact millisecond!
        n_frames = max(6, int(round(dur_k * FPS)))
        exact_dur_k = n_frames / FPS
        is_closeup = (k_i % 2 == 1)
        cam_f = (
            "crop=iw/1.09:ih/1.09:iw*0.045:ih*0.022,zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,unsharp=5:5:0.30:5:5:0.0"
            if is_closeup else
            "zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,unsharp=5:5:0.28:5:5:0.0"
        )
        # Add 3-frame (0.125s) natural comma hold on non-final clauses BEFORE film grain so grain stays alive!
        comma_pad = ",tpad=stop_mode=clone:stop_duration=0.125" if k_i < len(kept) - 1 else ""
        total_frames_out = n_frames + (3 if k_i < len(kept) - 1 else 0)
        vf = f"{cam_f}{comma_pad},{pg},{UNIFIED_GRADE}"
        if k_i == len(kept) - 1 and fade_out_v > 0:
            tot_s = total_frames_out / FPS
            vf += f",fade=t=out:st={max(0.1, tot_s - fade_out_v):.3f}:d={fade_out_v:.3f}"

        svp = V37_DIR / f"sub_{sid}_{k_i}.mp4"
        run([
            "ffmpeg", "-y", "-ss", f"{a:.3f}", "-t", f"{exact_dur_k:.4f}", "-i", src,
            "-frames:v", str(total_frames_out), "-vf", vf, "-an",
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(svp)
        ])
        sub_v_paths.append((svp, exact_dur_k, a))

    lst_p = V37_DIR / f"list_{sid}.txt"
    lst_p.write_text("\n".join(f"file '{p.as_posix()}'" for p, _, _ in sub_v_paths), encoding="utf-8")
    out_vp = TMP / f"seg_{sid}_v37.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst_p), "-c:v", "copy", str(out_vp)])

    # 2. Build exact matching sample-locked audio with 0.125s own-room-tone comma breath (40ms equal-power crossfades)!
    full_a = decode_full_f32(src)
    xf = int(round(0.040 * SR))
    # Net breath duration added per join = len(breath) - 2*xf = 0.125s * SR -> len(breath) = 0.205s * SR!
    b_start = int(round(rt0 * SR))
    b_need = int(round(0.205 * SR))
    breath = full_a[b_start : min(len(full_a), b_start + b_need)].copy()
    if len(breath) < b_need:
        breath = np.pad(breath, ((0, b_need - len(breath)), (0, 0)), mode="edge")

    def xjoin(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        k = min(xf, len(x)//3, len(y)//3)
        th = np.linspace(0.0, np.pi / 2.0, k, dtype=np.float32)[:, None]
        ov = x[-k:] * np.cos(th) + y[:k] * np.sin(th)
        return np.vstack([x[:-k], ov, y[k:]])

    _, dur0, a0 = sub_v_paths[0]
    acc = full_a[int(round(a0 * SR)) : int(round((a0 + dur0) * SR))].copy()
    for _, dur_k, a_k in sub_v_paths[1:]:
        acc = xjoin(acc, breath)
        part_a = full_a[int(round(a_k * SR)) : int(round((a_k + dur_k) * SR))].copy()
        acc = xjoin(acc, part_a)

    norm_arr = normalize_speech_slice(acc, sid, target_i=-16.2)
    np.save(V37_DIR / f"aud_{sid}.npy", norm_arr)
    return sid, ffprobe_dur(out_vp)

def build_extended_s06_06_72s():
    """Extend S06_06 (all 7 colleagues dancing) to 7.20s so the FULL Sultan chorus plays cleanly!"""
    d18 = AUDIT_57[18]
    pg = pre_grade_for("S06", d18["YAVG"], d18["SATAVG"])
    ov_png = GFX / "OV_S06_100pct_badge.png"
    fc = (
        f"[0:v]zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,unsharp=5:5:0.28:5:5:0.0,{pg},{UNIFIED_GRADE}[v0];"
        f"[1:v]format=rgba,fade=t=in:st=1.20:d=0.30:alpha=1,fade=t=out:st=6.55:d=0.30:alpha=1[ov];"
        f"[v0][ov]overlay=0:0:enable='between(t,1.20,6.85)',format=yuv420p[vout]"
    )
    run([
        "ffmpeg", "-y", "-ss", "0.20", "-t", "7.20", "-i", d18["file"],
        "-loop", "1", "-t", "7.20", "-i", str(ov_png),
        "-filter_complex", fc, "-map", "[vout]", "-an",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(TMP / "seg_S06_06_v37.mp4")
    ])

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

def main():
    print("1/4 Building 11 multi-cam spliced segments + 7.20s S06_06 Sultan finale dance in parallel...")
    build_extended_s06_06_72s()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(build_one_spliced_segment, list(SPLICES_11.keys())))

    # Complete 58-segment spec using seg_{sid}_v37.mp4 for the 11 spliced shots + S06_06_v37!
    def vname_for(sid):
        if sid in SPLICES_11 or sid == "S06_06":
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

    v_files = []
    timeline = []
    t_cur = 0.0
    for sid, idx, rsrc, rstart, amode, fvol in SEG_SPECS:
        vp = TMP / vname_for(sid)
        d = ffprobe_dur(vp)
        timeline.append({
            "shot_id": sid, "idx": idx, "raw_src": rsrc, "raw_start": rstart,
            "amode": amode, "foley_vol": fvol, "start": t_cur, "end": t_cur + d, "dur": d
        })
        t_cur += d
        v_files.append(vp)

    total_dur = t_cur
    tmap = {x["shot_id"]: x for x in timeline}
    (TMP / "vlist_v37.txt").write_text("\n".join(f"file '{p.as_posix()}'" for p in v_files), encoding="utf-8")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "vlist_v37.txt"), "-c:v", "copy", str(TMP / "master_v_v37.mp4")])

    print(f"2/4 Assembling {total_dur:.2f}s sample-locked master audio stem...")
    total_samples = int(round(total_dur * SR))
    dx_buf = np.zeros((total_samples, 2), dtype=np.float32)
    ACOUSTIC_SYNC_OFFSET_S = 0.035

    for seg in timeline:
        sid = seg["shot_id"]
        amode = seg["amode"]
        if amode == "mute":
            continue
        if amode == "spliced":
            sl = np.load(V37_DIR / f"aud_{sid}.npy")
        else:
            if not seg["raw_src"]:
                continue
            full_a = decode_full_f32(seg["raw_src"])
            idx = seg["idx"]
            if idx in TAIL_PATCHES_BY_IDX:
                spec = TAIL_PATCHES_BY_IDX[idx]
                rt0, rt1 = spec["donor"]
                for m0, m1 in spec["patches"]:
                    patch_with_own_room_tone(full_a, m0, m1, rt0, rt1, xfade_s=0.055)

            if amode == "speech_07a":
                n_pre, n_main = int(round(0.45 * SR)), int(round(3.90 * SR))
                pre_rt = full_a[int(round(5.80 * SR)) : int(round(5.80 * SR)) + n_pre].copy()
                main_sp = full_a[0 : n_main].copy()
                xf = int(0.010 * SR)
                th = np.linspace(0.0, np.pi / 2.0, xf, dtype=np.float32)[:, None]
                pre_rt[-xf:] = pre_rt[-xf:] * np.cos(th) + main_sp[:xf] * np.sin(th)
                sl = normalize_speech_slice(np.vstack([pre_rt, main_sp[xf:]]), sid, target_i=-16.2)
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
                sl = normalize_speech_slice(full_a[s0:s1].copy(), sid, target_i=(-15.2 if sid == "S06_07C" else -16.2))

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

    mix_wav_at(AUD / "sfx/sfx_brake_screech.wav",  tmap["S01_07D"]["end"] - 1.25, gain=0.85)
    mix_wav_at(AUD / "sfx/sfx_phone_ring.wav",     tmap["S01_08"]["start"] + 0.15, gain=0.40, max_dur=3.2)
    mix_wav_at(AUD / "sfx/sfx_whatsapp_ping.wav",  tmap["S02_06"]["start"] + 0.10, gain=0.72)
    mix_wav_at(AUD / "sfx/sfx_papers_scatter.wav", tmap["S05_09"]["start"] + 1.35, gain=0.68)
    mix_wav_at(AUD / "sfx/sfx_cord_tangle.wav",    tmap["S05_10A"]["start"] + 0.80, gain=0.52)
    mix_wav_at(AUD / "sfx/sfx_chair_thud.wav",     tmap["S05_10B"]["start"] + 2.15, gain=0.74)

    print("3/4 Mixing Sultan Pt 1 (Scene 4: 40.65..57.05s) + Sultan Pt 2 Continuation (Scene 6: 57.05..64.95s)...")
    s1_e = tmap["S01_08"]["end"]
    s2_e = tmap["S02_09"]["end"]
    s4_dance_s = tmap["S04_03"]["start"]
    s4_dance_e = tmap["S04_05"]["end"]
    s4_sos_s   = tmap["S04_08"]["start"]
    s5_e       = tmap["S05_12B"]["end"]
    s6_dance_s = tmap["S06_06"]["start"]
    s6_dance_e = tmap["S06_06"]["end"]
    s6_sp_s    = tmap["S06_07A"]["start"]

    def make_bed(src_wav, dur, vol, out_wav, fo=0.45):
        run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src_wav), "-t", f"{dur:.3f}",
            "-af", f"volume={vol:.3f},afade=t=in:st=0:d=0.35,afade=t=out:st={max(0.1, dur-fo):.3f}:d={fo:.2f}",
            "-ar", str(SR), "-ac", "2", str(out_wav)
        ])

    def make_mx(src_wav, dur, vol_expr, out_wav, fi=0.35, fo=0.50):
        run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src_wav), "-t", f"{dur:.3f}",
            "-af", f"highpass=f=70,lowpass=f=9500,volume='{vol_expr}':eval=frame,afade=t=in:st=0:d={fi:.2f},afade=t=out:st={max(0.1, dur-fo):.3f}:d={fo:.2f}",
            "-ar", str(SR), "-ac", "2", str(out_wav)
        ])

    make_bed(AUD / "ambience/amb_mountain_morning.wav", s1_e,        0.21, TMP / "amb37_s1.wav")
    make_bed(AUD / "ambience/amb_bcc_office.wav",       s2_e - s1_e, 0.25, TMP / "amb37_s2.wav")
    make_bed(AUD / "ambience/amb_kidnappers_hq.wav",    s5_e - s2_e, 0.25, TMP / "amb37_s345.wav")
    make_bed(AUD / "ambience/amb_festive_hall.wav",     total_dur - s5_e, 0.25, TMP / "amb37_s6.wav")

    s1_card_t = tmap["S01_08"]["start"]
    make_mx(AUD / "music/mx_01_morning_road.wav", s1_e,
            f"if(lt(t,5.8),0.22,if(gt(t,{s1_card_t-0.2:.2f}),0.22,0.065))", TMP / "mx37_s1.wav")
    make_mx(AUD / "music/mx_02_office_rush.wav", s2_e - s1_e, "0.060", TMP / "mx37_s2.wav")
    make_mx(AUD / "music/mx_03_kidnappers_hq.wav", s4_dance_s - s2_e, "0.070", TMP / "mx37_s3_to_dance.wav", fo=0.50)

    # Sultan Part 1 (Scene 4 office dance: 40.65s -> 57.05s, ends right after "Ах, спаси Аллах!")
    sultan_norm_1 = TMP / "live_v36_clips" / "sultan_norm.wav"

    # Suspenseful return on SOS! -> Scene 5 end
    sl_s = tmap["S05_09"]["start"] - s4_sos_s
    sl_e = tmap["S05_10B"]["end"] - s4_sos_s
    sos_end_rel = tmap["S04_08"]["end"] - s4_sos_s
    make_mx(AUD / "music/mx_05_rescue_chase.wav", s5_e - s4_sos_s,
            f"if(lt(t,{sos_end_rel:.2f}),0.22,if(between(t,{sl_s:.2f},{sl_e:.2f}),0.25,0.068))", TMP / "mx37_sos_s5.wav")

    # Scene 6A music (S06_01A .. S06_04B): fades out smoothly over 0.40s right before S06_06 7-person dance!
    make_mx(AUD / "music/mx_06_finale_celebration.wav", s6_dance_s - s5_e, "0.080", TMP / "mx37_s6a.wav", fo=0.40)

    # SULTAN PART 2 CONTINUATION (Scene 6 all-7 dance S06_06!):
    # Resumes sultan.mp3 at EXACT 57.05s ("Неплохо очень иметь три жены! Но очень плохо с другой стороны!"),
    # gently tempo-matched (atempo=1.055) across 7.45s so the ENTIRE chorus completes cleanly with a 0.50s fade-out right onto Shurik's S06_07A!
    sul2_dur = (s6_dance_e - s6_dance_s) + 0.30  # 7.20 + 0.30 = 7.50s
    sul2_raw = V37_DIR / "sultan_pt2_raw.wav"
    sul2_norm = V37_DIR / "sultan_pt2_norm.wav"
    run([
        "ffmpeg", "-y", "-ss", "57.05", "-t", "8.30", "-i", str(SULTAN_MP3),
        "-af", f"atempo=1.06,atrim=0:{sul2_dur:.3f},afade=t=in:st=0:d=0.25,afade=t=out:st={sul2_dur - 0.50:.3f}:d=0.50",
        "-ar", str(SR), "-ac", "2", str(sul2_raw)
    ])
    pr_s2 = subprocess.run(["ffmpeg","-v","info","-i",str(sul2_raw),"-af","loudnorm=I=-15.2:TP=-1.8:LRA=7.0:print_format=json","-f","null","-"], capture_output=True, text=True, check=True)
    st_s2 = json.loads(re.search(r"\{[^{}]*input_i[^{}]*\}", pr_s2.stderr, re.S).group(0))
    af_s2 = f"loudnorm=I=-15.2:TP=-1.8:LRA=7.0:measured_I={st_s2['input_i']}:measured_TP={st_s2['input_tp']}:measured_LRA={st_s2['input_lra']}:measured_thresh={st_s2['input_thresh']}:offset={st_s2['target_offset']}:linear=true"
    run(["ffmpeg", "-y", "-i", str(sul2_raw), "-af", af_s2, "-ar", str(SR), "-ac", "2", str(sul2_norm)])

    # Scene 6B festive background music returns smoothly at S06_07A ("Коллеги, партнёры...") and swells into closing titles!
    f6_swell_rel = (tmap["S06_07C"]["start"] + 5.2) - s6_sp_s
    make_mx(AUD / "music/mx_06_finale_celebration.wav", total_dur - s6_sp_s,
            f"if(gt(t,{f6_swell_rel:.2f}),0.33,0.080)", TMP / "mx37_s6b.wav", fi=0.50, fo=0.65)

    mix_buf = dx_buf.copy()
    for wp, st_s, gain in [
        (TMP / "amb37_s1.wav", 0.0, 1.0),
        (TMP / "amb37_s2.wav", s1_e, 1.0),
        (TMP / "amb37_s345.wav", s2_e, 1.0),
        (TMP / "amb37_s6.wav", s5_e, 1.0),
        (TMP / "mx37_s1.wav", 0.0, 1.0),
        (TMP / "mx37_s2.wav", s1_e, 1.0),
        (TMP / "mx37_s3_to_dance.wav", s2_e, 1.0),
        (sultan_norm_1, s4_dance_s - 0.30, 0.95),     # Sultan Pt 1 (40.65s..57.05s)
        (TMP / "mx37_sos_s5.wav", s4_sos_s, 1.0),
        (TMP / "mx37_s6a.wav", s5_e, 1.0),
        (sul2_norm, s6_dance_s - 0.15, 0.96),         # Sultan Pt 2 Continuation (57.05s..64.95s)!
        (TMP / "mx37_s6b.wav", s6_sp_s, 1.0),
    ]:
        b = decode_full_f32(str(wp)) * gain
        b0 = max(0, int(round(st_s * SR)))
        b1 = min(total_samples, b0 + len(b))
        if b1 > b0:
            mix_buf[b0:b1] += b[:b1 - b0]

    fade_n = int(0.85 * SR)
    mix_buf[-fade_n:] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)[:, None]

    pm = TMP / "pre_master_v37.wav"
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
    fa = TMP / "final_audio_v37.wav"
    run(["ffmpeg", "-y", "-i", str(pm), "-af", af2, "-ar", str(SR), "-ac", "2", str(fa)])

    # Clean Russian SRT Subtitles (natural commas, zero harsh breaks!)
    srt_rows = [
        (2.10, 2.10 + narr_dur, "Диктор: Каждый день Нина отправлялась на работу из Фабричного посёлка: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"),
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

    print("4/4 Encoding final H.264 High@L4.1 1080p MP4 (V3.7)...")
    out_mp4 = OUT / "BCC_2026_OPERATION_SAVE_NINA_FINAL_1080P.mp4"
    run([
        "ffmpeg", "-y",
        "-i", str(TMP / "master_v_v37.mp4"),
        "-i", str(fa),
        "-i", str(srt_path),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
        "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
        "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "fast", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=rus",
        "-movflags", "+faststart",
        str(out_mp4)
    ])
    shutil.copy2(out_mp4, FINAL_OUT / out_mp4.name)
    shutil.copy2(srt_path, FINAL_OUT / srt_path.name)

    # Extract 2 QC slices: Scene 6 Sultan Pt 2 continuation -> Shurik speech, and Scene 5 unbroken spliced Shurik lines!
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{s6_dance_s - 2.0:.2f}","-t","14.0","-i",str(out_mp4),"-vn","-c:a","libmp3lame","-b:a","128k",str(TMP/"qc_v37_sultan_pt2_finale.mp3")], check=True)
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{tmap['S05_08A']['start']:.2f}","-t","10.0","-i",str(out_mp4),"-vn","-c:a","libmp3lame","-b:a","128k",str(TMP/"qc_v37_s5_unbroken.mp3")], check=True)
    print(f"V3.7 FINAL MASTER READY! Duration={total_dur:.2f}s (<=300s: {total_dur<=300.0}) | Loudnorm={json.dumps(st2)}")

if __name__ == "__main__":
    main()
