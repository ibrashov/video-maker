# -*- coding: utf-8 -*-
"""
BCC Corporate Film V3.3 — COMPLETE 6-SCENE CINEMA MASTER ASSEMBLY
«Кавказская пленница: операция "Закрытие года" / "Спасти Нину"»
Specs: <= 300.0s, 1920x1080, 24 FPS CFR, Rec.709 (bt709), H.264 High@L4.1,
       AAC 48 kHz Stereo 256 kbps, -14.0 LUFS EBU R128, Russian SRT + mov_text.
"""
import concurrent.futures
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"
RAW = V3 / "08_video_raw"
ING = RAW / "nov29_ingest"
APP = V3 / "09_video_approved"
REJ = V3 / "10_rejected"
GFX = V3 / "06_graphics"
AUD = V3 / "07_audio"
TMP = V3 / "11_editing" / "tmp_full_master"
OUT = V3 / "12_output"
FINAL_OUT = ROOT / "output"
for d in [APP, REJ, TMP, OUT, FINAL_OUT]:
    d.mkdir(parents=True, exist_ok=True)

W, H, FPS, SR = 1920, 1080, 24, 48000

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

def pre_grade_for(scene_tag: str, yavg: float, satavg: float) -> str:
    targets = {
        "S01_EXT": (138.0, 8.2),
        "S01_CAR": (103.0, 10.8),
        "S02":     (85.0, 12.8),
        "S03":     (92.0, 21.0),
        "S04":     (94.0, 20.5),
        "S05":     (91.0, 19.5),
        "S06":     (91.0, 25.5),
    }
    ty, ts = targets.get(scene_tag, (95.0, 18.0))
    b_adj = max(-0.055, min(0.055, ((ty - yavg) / 255.0) * 0.72))
    sat_r = max(0.88, min(1.18, ts / max(5.5, satavg)))
    gam = 1.04 if b_adj > 0.025 else (0.96 if b_adj < -0.025 else 1.00)
    return f"eq=brightness={b_adj:.3f}:gamma={gam:.2f}:saturation={sat_r:.2f}"

def build_segment(seg):
    sid = seg["id"]
    ov_v = TMP / f"seg_{sid}.mp4"
    ov_a = TMP / f"aud_{sid}.wav"
    dur_s = seg["dur"]
    if ov_v.exists() and ov_a.exists() and ov_v.stat().st_size > 10000 and ov_a.stat().st_size > 10000:
        return sid, ffprobe_dur(ov_v)

    if seg["type"] == "gfx":
        src_mp4 = seg["src"]
        vf = "fps=24,format=yuv420p"
        if seg.get("fade_out_v", 0) > 0:
            fo = seg["fade_out_v"]
            vf += f",fade=t=out:st={max(0.1, dur_s - fo):.3f}:d={fo:.3f}"
        run([
            "ffmpeg", "-y", "-i", str(src_mp4), "-t", f"{dur_s:.3f}",
            "-vf", vf, "-an",
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(ov_v)
        ])
        sfx = seg.get("sfx")
        if sfx and Path(sfx).exists():
            vol = seg.get("sfx_v", 0.70)
            run([
                "ffmpeg", "-y", "-i", str(sfx),
                "-af", f"volume={vol:.2f},apad=whole_dur={dur_s:.3f},atrim=0:{dur_s:.3f},afade=t=out:st={max(0.05, dur_s-0.10):.3f}:d=0.10",
                "-ar", str(SR), "-ac", "2", str(ov_a)
            ])
        else:
            run([
                "ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", f"{dur_s:.3f}",
                "-ar", str(SR), "-ac", "2", str(ov_a)
            ])
        return sid, ffprobe_dur(ov_v)

    # Live-action clip
    src = Path(seg["src"])
    start_s = seg["start"]
    shutil.copy2(src, APP / f"{sid}_approved.mp4")

    w = seg["w"]
    yavg, satavg = seg["yavg"], seg["satavg"]
    scale_f = (
        "zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,unsharp=5:5:0.28:5:5:0.0"
        if w != 1920 else
        "zscale=1920:1080:matrixin=170m:matrix=709"
    )
    vf_base = f"{scale_f},{pre_grade_for(seg['scene_tag'], yavg, satavg)},{UNIFIED_GRADE}"
    if seg.get("fade_in_v", 0) > 0:
        vf_base += f",fade=t=in:st=0:d={seg['fade_in_v']:.3f}"
    if seg.get("fade_out_v", 0) > 0:
        fo = seg["fade_out_v"]
        vf_base += f",fade=t=out:st={max(0.1, dur_s - fo):.3f}:d={fo:.3f}"

    overlays = seg.get("overlays", [])
    if overlays:
        inputs = ["-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src)]
        fc_parts = [f"[0:v]{vf_base}[v0]"]
        cur = "v0"
        for k, (ov_path, ov_s, ov_e) in enumerate(overlays, 1):
            inputs += ["-loop", "1", "-t", f"{dur_s:.3f}", "-i", str(ov_path)]
            fc_parts.append(
                f"[{k}:v]format=rgba,fade=t=in:st={ov_s:.2f}:d=0.25:alpha=1,"
                f"fade=t=out:st={max(ov_s+0.3, ov_e-0.25):.2f}:d=0.25:alpha=1[ov{k}]"
            )
            nxt = f"v{k}"
            fc_parts.append(f"[{cur}][ov{k}]overlay=0:0:enable='between(t,{ov_s:.2f},{ov_e:.2f})'[{nxt}]")
            cur = nxt
        fc_parts.append(f"[{cur}]format=yuv420p[vout]")
        run([
            "ffmpeg", "-y", *inputs,
            "-filter_complex", ";".join(fc_parts), "-map", "[vout]", "-an",
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(ov_v)
        ])
    else:
        run([
            "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
            "-vf", vf_base, "-an",
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            str(ov_v)
        ])

    # Audio handling per clip mode:
    # - "mute": pure dance/music shot where continuous original 1960s score takes over 100%
    # - "foley": action shot (car drive, living chain, slapstick) — keep gentle native foley bed
    # - "speech": dialogue shot — two-pass loudnorm to uniform -16.5 LUFS auditorium vocal presence!
    amode = seg.get("amode", "speech")
    if amode == "mute":
        run([
            "ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-t", f"{dur_s:.3f}",
            "-ar", str(SR), "-ac", "2", str(ov_a)
        ])
    elif amode == "foley":
        raw_a = TMP / f"{sid}_raw_a.wav"
        run([
            "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
            "-vn", "-af", "highpass=f=70", "-ar", str(SR), "-ac", "2", str(raw_a)
        ])
        fvol = seg.get("foley_vol", 0.45)
        run([
            "ffmpeg", "-y", "-i", str(raw_a),
            "-af", f"volume={fvol:.2f},afade=t=in:st=0:d=0.06,afade=t=out:st={max(0.05, dur_s-0.08):.3f}:d=0.08",
            "-ar", str(SR), "-ac", "2", str(ov_a)
        ])
    else:
        raw_a = TMP / f"{sid}_raw_a.wav"
        norm_a = TMP / f"{sid}_norm_a.wav"
        run([
            "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
            "-vn", "-af", "highpass=f=80,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=70",
            "-ar", str(SR), "-ac", "2", str(raw_a)
        ])
        two_pass_loudnorm(raw_a, norm_a, target_i=-16.5, target_tp=-2.0, lra=7.0)
        run([
            "ffmpeg", "-y", "-i", str(norm_a),
            "-af", f"afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.05, dur_s-0.07):.3f}:d=0.07",
            "-ar", str(SR), "-ac", "2", str(ov_a)
        ])

    return sid, ffprobe_dur(ov_v)

def clip_nov29(sid, idx, start, dur, scene_tag, amode="speech", **kw):
    d = AUDIT_57[idx]
    return {
        "id": sid, "type": "live", "src": d["file"], "start": start, "dur": dur,
        "w": d["width"], "yavg": d["YAVG"], "satavg": d["SATAVG"],
        "scene_tag": scene_tag, "amode": amode, **kw
    }

def clip_old(sid, old_key, start, dur, scene_tag, amode="speech", **kw):
    d = AUDIT_OLD[old_key]
    return {
        "id": sid, "type": "live", "src": d["file"], "start": start, "dur": dur,
        "w": d["width"], "yavg": d["YAVG"], "satavg": d["SATAVG"],
        "scene_tag": scene_tag, "amode": amode, **kw
    }

def main():
    # Archive the 6 rejected Nov 29 takes cleanly into 10_rejected/
    rejected_map = {
        3: "S01_07C_v1_REJECTED_car_drove_left.mp4",
        22: "S06_06_v1_REJECTED_old_doctor_labcoat.mp4",
        29: "S05_12A_v2_REJECTED_wrong_speaker.mp4",
        30: "S05_12A_v1_REJECTED_wrong_speaker.mp4",
        38: "S05_05A_v1_REJECTED_frozen_trus.mp4",
        52: "S03_06A_v1_REJECTED_sakhov_singing.mp4",
    }
    for idx, rname in rejected_map.items():
        dst = REJ / rname
        if not dst.exists():
            shutil.copy2(AUDIT_57[idx]["file"], dst)

    # COMPLETE 57-SEGMENT DIRECTOR'S CUT (Strictly <= 300.0s, ZERO cutoffs!)
    SEGMENTS = [
        # === SCENE 1: WINTER ROAD FROM FABRICHNY (61.2s) ===
        {"id": "S01_01", "type": "gfx", "src": GFX / "S01_01_opening_poster_winter.mp4", "dur": 6.00},
        clip_nov29("S01_02",  12, 0.00, 5.60, "S01_EXT", amode="foley", foley_vol=0.35),
        clip_nov29("S01_03A", 11, 0.00, 5.00, "S01_CAR", overlays=[(GFX / "OV_S01_nina_checklist.png", 0.5, 4.7)]),
        clip_nov29("S01_03B", 10, 0.80, 4.10, "S01_CAR"),
        clip_nov29("S01_04A",  9, 0.00, 2.80, "S01_CAR"),
        clip_nov29("S01_04B",  8, 0.00, 5.30, "S01_CAR"),
        clip_nov29("S01_05",   7, 0.00, 7.50, "S01_EXT"),
        clip_nov29("S01_06",   6, 0.20, 4.90, "S01_EXT"),
        clip_nov29("S01_07A",  5, 0.00, 3.90, "S01_EXT"),
        clip_nov29("S01_07B",  4, 0.25, 4.15, "S01_EXT"),
        clip_nov29("S01_07C",  2, 0.00, 5.00, "S01_EXT", amode="foley", foley_vol=0.55),
        clip_nov29("S01_07D",  1, 0.20, 3.80, "S01_EXT", amode="foley", foley_vol=0.35),
        {"id": "S01_08", "type": "gfx", "src": GFX / "S01_08_kidnapped_card_35s.mp4", "dur": 3.50,
         "sfx": AUD / "sfx/sfx_phone_ring.wav", "sfx_v": 0.42},

        # === SCENE 2: SHURIK & COLLEAGUE IN BCC DECEMBER OFFICE (47.5s) ===
        clip_nov29("S02_01A", 17, 0.00, 6.00, "S02", overlays=[(GFX / "OV_S02_office_alerts.png", 1.8, 5.6)]),
        clip_old(  "S02_02", "S02_02", 0.20, 8.40, "S02"),
        clip_nov29("S02_03A", 16, 0.10, 4.40, "S02"),
        clip_nov29("S02_03B", 15, 0.00, 5.80, "S02"),
        {"id": "S02_06", "type": "gfx", "src": GFX / "S02_06_whatsapp_alert_35s.mp4", "dur": 3.50,
         "sfx": AUD / "sfx/sfx_whatsapp_ping.wav", "sfx_v": 0.72},
        clip_old(  "S02_07", "S02_07", 0.30, 7.60, "S02"),
        clip_nov29("S02_08",  14, 0.25, 6.30, "S02"),
        clip_nov29("S02_09",  13, 0.00, 5.60, "S02", overlays=[(GFX / "OV_S02_78_requests.png", 1.5, 5.2)], fade_out_v=0.35),

        # === SCENE 3: KIDNAPPERS' HQ (47.6s) ===
        clip_nov29("S03_01",  57, 0.00, 5.60, "S03", fade_in_v=0.25),
        clip_nov29("S03_02A", 56, 0.10, 3.60, "S03"),
        clip_nov29("S03_02B", 55, 0.00, 6.50, "S03"),
        clip_nov29("S03_03A", 54, 0.00, 4.20, "S03"),
        clip_nov29("S03_03B", 53, 0.00, 3.70, "S03"),
        clip_nov29("S03_06A", 51, 0.20, 3.80, "S03"),
        clip_nov29("S03_06B", 50, 0.10, 4.60, "S03"),
        clip_nov29("S03_07A", 49, 0.10, 5.30, "S03"),
        clip_nov29("S03_07B", 48, 0.10, 3.10, "S03"),
        clip_nov29("S03_08",  47, 0.00, 7.30, "S03"),

        # === SCENE 4: NINA'S DANCE & SOS NOTE (35.5s) ===
        clip_nov29("S04_01A", 46, 0.00, 5.80, "S04"),
        clip_nov29("S04_01B", 45, 0.20, 4.60, "S04"),
        clip_nov29("S04_03",  44, 0.20, 5.20, "S04", amode="mute", overlays=[
            (GFX / "OV_S04_dance_01_create.png", 0.3, 2.5),
            (GFX / "OV_S04_dance_02_approve.png", 2.7, 4.9),
        ]),
        clip_nov29("S04_04",  43, 0.20, 4.60, "S04", amode="mute", overlays=[
            (GFX / "OV_S04_dance_05_meeting.png", 0.5, 4.2),
        ]),
        clip_nov29("S04_05",  42, 0.20, 6.40, "S04", amode="mute", overlays=[
            (GFX / "OV_S04_dance_03_return.png", 0.2, 2.0),
            (GFX / "OV_S04_dance_04_tariff.png", 2.2, 4.0),
            (GFX / "OV_S04_dance_06_error.png", 4.2, 6.0),
        ]),
        {"id": "S04_08", "type": "gfx", "src": GFX / "S04_08_sos_note_35s.mp4", "dur": 3.50},
        clip_nov29("S04_09",  41, 0.00, 5.10, "S04"),

        # === SCENE 5: SHURIK RESCUE & SLAPSTICK (54.8s) ===
        clip_nov29("S05_01A", 40, 0.60, 6.00, "S05"),
        clip_nov29("S05_01B", 39, 0.20, 6.10, "S05"),
        clip_nov29("S05_05A", 37, 0.10, 4.10, "S05"),
        clip_nov29("S05_05B", 36, 0.10, 4.40, "S05"),
        clip_nov29("S05_08A", 35, 0.00, 5.60, "S05"),
        clip_nov29("S05_08B", 34, 0.10, 3.20, "S05"),
        clip_nov29("S05_09",  33, 0.20, 4.60, "S05", amode="foley", foley_vol=0.45),
        clip_nov29("S05_10A", 32, 0.40, 5.00, "S05", amode="foley", foley_vol=0.40),
        clip_nov29("S05_10B", 31, 1.20, 5.20, "S05", amode="foley", foley_vol=0.50),
        clip_nov29("S05_12A", 28, 0.10, 4.50, "S05"),
        clip_nov29("S05_12B", 27, 0.18, 6.75, "S05", fade_out_v=0.35),

        # === SCENE 6: NEW YEAR FINALE — YEAR CLOSED! (45.8s) ===
        clip_nov29("S06_01A", 26, 0.00, 3.90, "S06", fade_in_v=0.25),
        clip_nov29("S06_01B", 25, 0.30, 3.30, "S06"),
        clip_nov29("S06_04A", 24, 0.10, 5.80, "S06"),
        clip_nov29("S06_04B", 23, 0.05, 5.70, "S06"),
        clip_nov29("S06_06",  18, 0.20, 5.20, "S06", amode="mute", overlays=[(GFX / "OV_S06_100pct_badge.png", 1.2, 4.9)]),
        clip_nov29("S06_07A", 21, 0.00, 6.10, "S06"),
        clip_nov29("S06_07B", 20, 0.10, 2.70, "S06"),
        clip_nov29("S06_07C", 19, 0.40, 5.80, "S06", fade_out_v=0.45),
        {"id": "S06_08", "type": "gfx", "src": GFX / "S06_08_closing_titles.mp4", "dur": 7.00, "fade_out_v": 0.65},
    ]

    planned_sum = sum(s["dur"] for s in SEGMENTS)
    print(f"Encoding {len(SEGMENTS)} segments (planned total: {planned_sum:.2f}s <= 300.0s)...")

    # Parallel segment encoding (4 workers)
    dur_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for sid, actual_d in ex.map(build_segment, SEGMENTS):
            dur_map[sid] = actual_d

    v_files, a_files = [], []
    timeline = []
    t_cur = 0.0
    for s in SEGMENTS:
        sid = s["id"]
        d = dur_map[sid]
        timeline.append({"shot_id": sid, "start": round(t_cur, 3), "end": round(t_cur + d, 3), "dur": round(d, 3)})
        t_cur += d
        v_files.append(TMP / f"seg_{sid}.mp4")
        a_files.append(TMP / f"aud_{sid}.wav")

    tmap = {x["shot_id"]: x for x in timeline}
    s1_e = tmap["S01_08"]["end"]
    s2_e = tmap["S02_09"]["end"]
    s3_e = tmap["S03_08"]["end"]
    s4_e = tmap["S04_09"]["end"]
    s5_e = tmap["S05_12B"]["end"]
    total_dur = t_cur

    # Concat video (stream-copy since ALL 57 segments share identical 1080p 24fps bt709 H.264 params!) & DX stem
    (TMP / "vlist.txt").write_text("\n".join(f"file '{p.as_posix()}'" for p in v_files), encoding="utf-8")
    (TMP / "alist.txt").write_text("\n".join(f"file '{p.as_posix()}'" for p in a_files), encoding="utf-8")

    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "vlist.txt"),
        "-c:v", "copy", str(TMP / "master_v_copy.mp4")
    ])
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "alist.txt"),
        "-ar", str(SR), "-ac", "2", str(TMP / "dx_stem.wav")
    ])

    # Build Continuous Room Tone Beds per Scene (ZERO dead silence windows anywhere!)
    def make_bed(src_wav, dur, vol, out_wav):
        run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src_wav), "-t", f"{dur:.3f}",
            "-af", f"volume={vol:.3f},afade=t=in:st=0:d=0.35,afade=t=out:st={max(0.1, dur-0.45):.3f}:d=0.45",
            "-ar", str(SR), "-ac", "2", str(out_wav)
        ])

    make_bed(AUD / "ambience/amb_mountain_morning.wav", s1_e,        0.20, TMP / "amb_s1.wav")
    make_bed(AUD / "ambience/amb_bcc_office.wav",       s2_e - s1_e, 0.24, TMP / "amb_s2.wav")
    make_bed(AUD / "ambience/amb_kidnappers_hq.wav",    s5_e - s2_e, 0.24, TMP / "amb_s345.wav")
    make_bed(AUD / "ambience/amb_festive_hall.wav",     total_dur - s5_e, 0.25, TMP / "amb_s6.wav")

    # Build Scene-Matched Original 1960s Music Cues (ducked under speech, fuller during poster/dance/slapstick/finale!)
    def make_mx(src_wav, dur, vol_expr, out_wav):
        run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src_wav), "-t", f"{dur:.3f}",
            "-af", f"highpass=f=70,lowpass=f=9500,volume='{vol_expr}':eval=frame,afade=t=in:st=0:d=0.35,afade=t=out:st={max(0.1, dur-0.65):.3f}:d=0.65",
            "-ar", str(SR), "-ac", "2", str(out_wav)
        ])

    s1_card_t = tmap["S01_08"]["start"]
    make_mx(AUD / "music/mx_01_morning_road.wav", s1_e,
            f"if(lt(t,5.8),0.22,if(gt(t,{s1_card_t-0.2:.2f}),0.22,0.060))", TMP / "mx_s1.wav")
    make_mx(AUD / "music/mx_02_office_rush.wav", s2_e - s1_e,
            "0.055", TMP / "mx_s2.wav")
    make_mx(AUD / "music/mx_03_kidnappers_hq.wav", s3_e - s2_e,
            "0.065", TMP / "mx_s3.wav")

    # Scene 4: 132-BPM original twist dance music swells FULL during S04_03..S04_05!
    d4_s = tmap["S04_03"]["start"] - s3_e
    d4_e = tmap["S04_05"]["end"] - s3_e
    make_mx(AUD / "music/mx_04_nina_dance_twist.wav", s4_e - s3_e,
            f"if(between(t,{d4_s:.2f},{d4_e:.2f}),0.38,0.070)", TMP / "mx_s4.wav")

    # Scene 5: Swells during slapstick S05_09..S05_10B!
    sl_s = tmap["S05_09"]["start"] - s4_e
    sl_e = tmap["S05_10B"]["end"] - s4_e
    make_mx(AUD / "music/mx_05_rescue_chase.wav", s5_e - s4_e,
            f"if(between(t,{sl_s:.2f},{sl_e:.2f}),0.24,0.065)", TMP / "mx_s5.wav")

    # Scene 6: Swells during 7-person dance S06_06 and closing titles S06_08!
    f6_d_s = tmap["S06_06"]["start"] - s5_e
    f6_d_e = tmap["S06_06"]["end"] - s5_e
    f6_t_s = tmap["S06_08"]["start"] - s5_e
    make_mx(AUD / "music/mx_06_finale_celebration.wav", total_dur - s5_e,
            f"if(between(t,{f6_d_s:.2f},{f6_d_e:.2f}),0.38,if(gt(t,{f6_t_s:.2f}),0.34,0.075))", TMP / "mx_s6.wav")

    # Narrator D01 (starts at 2.10s over 6.0s winter poster + 5.6s car drive -> finishes cleanly at 10.14s, 1.46s before S01_03A!)
    narr_d01 = V3 / "11_editing" / "tmp_s12" / "narrator_d01_crisp.wav"
    narr_dur = ffprobe_dur(narr_d01)
    narr_delay_ms = 2100

    # Punctual SFX timings (ms)
    brake_ms  = int(round((tmap["S01_07D"]["end"] - 1.25) * 1000))  # Sharp winter tire brake screech right into ПОХИЩЕНА!
    papers_ms = int(round((tmap["S05_09"]["start"] + 1.40) * 1000))
    cord_ms   = int(round((tmap["S05_10A"]["start"] + 0.80) * 1000))
    thud_ms   = int(round((tmap["S05_10B"]["start"] + 2.20) * 1000))

    s1_ms = int(round(s1_e * 1000))
    s2_ms = int(round(s2_e * 1000))
    s3_ms = int(round(s3_e * 1000))
    s4_ms = int(round(s4_e * 1000))
    s5_ms = int(round(s5_e * 1000))

    run([
        "ffmpeg", "-y",
        "-i", str(TMP / "dx_stem.wav"),                 # 0
        "-i", str(narr_d01),                            # 1
        "-i", str(TMP / "amb_s1.wav"),                  # 2
        "-i", str(TMP / "amb_s2.wav"),                  # 3
        "-i", str(TMP / "amb_s345.wav"),                # 4
        "-i", str(TMP / "amb_s6.wav"),                  # 5
        "-i", str(TMP / "mx_s1.wav"),                   # 6
        "-i", str(TMP / "mx_s2.wav"),                   # 7
        "-i", str(TMP / "mx_s3.wav"),                   # 8
        "-i", str(TMP / "mx_s4.wav"),                   # 9
        "-i", str(TMP / "mx_s5.wav"),                   # 10
        "-i", str(TMP / "mx_s6.wav"),                   # 11
        "-i", str(AUD / "sfx/sfx_brake_screech.wav"),   # 12
        "-i", str(AUD / "sfx/sfx_papers_scatter.wav"),  # 13
        "-i", str(AUD / "sfx/sfx_cord_tangle.wav"),     # 14
        "-i", str(AUD / "sfx/sfx_chair_thud.wav"),      # 15
        "-filter_complex", (
            f"[1:a]volume=1.18,adelay={narr_delay_ms}|{narr_delay_ms}[narr];"
            f"[3:a]adelay={s1_ms}|{s1_ms}[amb2];"
            f"[4:a]adelay={s2_ms}|{s2_ms}[amb345];"
            f"[5:a]adelay={s5_ms}|{s5_ms}[amb6];"
            f"[7:a]adelay={s1_ms}|{s1_ms}[mx2];"
            f"[8:a]adelay={s2_ms}|{s2_ms}[mx3];"
            f"[9:a]adelay={s3_ms}|{s3_ms}[mx4];"
            f"[10:a]adelay={s4_ms}|{s4_ms}[mx5];"
            f"[11:a]adelay={s5_ms}|{s5_ms}[mx6];"
            f"[12:a]volume=0.82,adelay={brake_ms}|{brake_ms}[fx_brk];"
            f"[13:a]volume=0.65,adelay={papers_ms}|{papers_ms}[fx_pap];"
            f"[14:a]volume=0.50,adelay={cord_ms}|{cord_ms}[fx_crd];"
            f"[15:a]volume=0.72,adelay={thud_ms}|{thud_ms}[fx_thd];"
            f"[0:a][narr][2:a][amb2][amb345][amb6][6:a][mx2][mx3][mx4][mx5][mx6][fx_brk][fx_pap][fx_crd][fx_thd]"
            f"amix=inputs=16:duration=first:normalize=0,"
            f"atrim=0:{total_dur:.3f},afade=t=out:st={total_dur-0.80:.3f}:d=0.80:curve=qsin[mix]"
        ),
        "-map", "[mix]", "-ar", str(SR), "-ac", "2", str(TMP / "pre_master.wav")
    ])

    # Two-Pass EBU R128 Auditorium Mastering (-14.0 LUFS, TP <= -1.6 dBTP)
    ln_stats = two_pass_loudnorm(TMP / "pre_master.wav", TMP / "final_audio.wav", target_i=-14.0, target_tp=-1.6, lra=8.0)

    # Complete Millisecond-Synced Russian SRT Subtitles (with Коллега instead of Врач!)
    srt_rows = [
        (narr_delay_ms/1000.0, narr_delay_ms/1000.0 + narr_dur, "Диктор: Каждый день Нина отправлялась на работу из Фабричного посёлка: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!"),
        (tmap["S01_03A"]["start"] + 0.1, tmap["S01_03A"]["start"] + 4.7, "Нина: — Так… комиссии проверены, карточки и сейфы учтены!"),
        (tmap["S01_03B"]["start"] + 0.2, tmap["S01_03B"]["start"] + 3.6, "Нина: — АИС ОИП работает! Едем на работу!"),
        (tmap["S01_04A"]["start"] + 0.1, tmap["S01_04A"]["start"] + 2.5, "Нина: — Да, коллеги, я уже в пути!"),
        (tmap["S01_04B"]["start"] + 0.2, tmap["S01_04B"]["start"] + 4.6, "Нина: — Не могу согласовать заявку за рулём и закрыть тикет голосом!"),
        (tmap["S01_05"]["start"] + 0.1,  tmap["S01_05"]["start"] + 7.2,  "Бывалый: — Нина! Забираем тебя! Товарищ Сахов влюблён — реши его проблемы!"),
        (tmap["S01_06"]["start"] + 0.2,  tmap["S01_06"]["start"] + 4.4,  "Нина: — У вас что, своих нет? Без меня и так хватает своих людей!"),
        (tmap["S01_07A"]["start"] + 0.1, tmap["S01_07A"]["start"] + 3.7, "Балбес: — Есть… но они у нас процессы не запускают…"),
        (tmap["S01_07B"]["start"] + 0.1, tmap["S01_07B"]["start"] + 3.6, "Балбес: — …а только пьют кофе и болтают целый день!"),

        (tmap["S02_01A"]["start"] + 0.1, tmap["S02_01A"]["start"] + 2.8, "Коллега: — Шурик, что тебя беспокоит?"),
        (tmap["S02_02"]["start"] + 0.3,  tmap["S02_02"]["start"] + 7.6,  "Шурик: — Сначала пишут на почту, потом звонят, пишут в WhatsApp — а потом спрашивают, почему мы не ответили!"),
        (tmap["S02_03A"]["start"] + 0.1, tmap["S02_03A"]["start"] + 4.1, "Коллега: — Ясно, случай тяжёлый! Главное, не нервничай!"),
        (tmap["S02_03B"]["start"] + 0.1, tmap["S02_03B"]["start"] + 3.4, "Коллега: — Терпения тебе и сил — всё решится!"),
        (tmap["S02_07"]["start"] + 0.8,  tmap["S02_07"]["start"] + 7.2,  "Шурик: — Нина?! Похищена?! Я должна её спасти! Работа подождёт — она мой лучший друг!"),
        (tmap["S02_08"]["start"] + 0.1,  tmap["S02_08"]["start"] + 6.0,  "Коллега: — Тебе не стоит идти одной! У вас текучка — без тебя всё завалится!"),
        (tmap["S02_09"]["start"] + 0.2,  tmap["S02_09"]["start"] + 4.8,  "Коллега: — Вернись! У вас ещё семьдесят восемь необработанных обращений!"),

        (tmap["S03_01"]["start"] + 0.1,  tmap["S03_01"]["start"] + 5.3,  "Бывалый: — Нина, переходите к нам! У нас перспективы и карьера!"),
        (tmap["S03_02A"]["start"] + 0.1, tmap["S03_02A"]["start"] + 3.3, "Нина: — Ни за что! Я своих не бросаю!"),
        (tmap["S03_02B"]["start"] + 0.1, tmap["S03_02B"]["start"] + 6.2, "Нина: — А мои процессы — счета, электронные каналы, РГУ — без меня встанут!"),
        (tmap["S03_03A"]["start"] + 0.1, tmap["S03_03A"]["start"] + 4.0, "Балбес: — Какие ещё свои? У нас лучше, чем у вас!"),
        (tmap["S03_03B"]["start"] + 0.2, tmap["S03_03B"]["start"] + 2.9, "Тупой: — Спросим у соседнего отдела!"),
        (tmap["S03_06A"]["start"] + 0.2, tmap["S03_06A"]["start"] + 3.4, "Товарищ Сахов: — Нина, я без тебя не могу жить!"),
        (tmap["S03_06B"]["start"] + 0.1, tmap["S03_06B"]["start"] + 4.3, "Товарищ Сахов: — Прошу, переходи ко мне — я тебе все условия сделаю!"),
        (tmap["S03_07A"]["start"] + 0.1, tmap["S03_07A"]["start"] + 5.0, "Нина: — Вы не банк — вы хитрецы! Смотрите только на выгоду!"),
        (tmap["S03_07B"]["start"] + 0.1, tmap["S03_07B"]["start"] + 2.8, "Нина: — Я ни за что к вам не перейду!"),
        (tmap["S03_08"]["start"] + 0.2,  tmap["S03_08"]["start"] + 7.0,  "Бывалый: — Вот поэтому мы вас и пригласили! Нам нужен ваш ум!"),

        (tmap["S04_01A"]["start"] + 0.2, tmap["S04_01A"]["start"] + 5.2, "Бывалый: — Нина, покажете способности — потанцуем?"),
        (tmap["S04_01B"]["start"] + 0.2, tmap["S04_01B"]["start"] + 4.4, "Нина: — С удовольствием! Это высшая операционная магия!"),
        (tmap["S04_09"]["start"] + 0.1,  tmap["S04_09"]["start"] + 4.8,  "Балбес: — Ох… мы не освоили, но заявку на обучение уже создали!"),

        (tmap["S05_01A"]["start"] + 0.7, tmap["S05_01A"]["start"] + 5.7, "Шурик: — Всем здравствуйте! Где Нина? Где ваш товарищ Сахов?"),
        (tmap["S05_01B"]["start"] + 0.2, tmap["S05_01B"]["start"] + 5.8, "Шурик: — Я Шурик — я пришла спасти Нину!"),
        (tmap["S05_05A"]["start"] + 0.1, tmap["S05_05A"]["start"] + 3.9, "Балбес: — Как ты её спасёшь одна, с одной папкой в руке?"),
        (tmap["S05_05B"]["start"] + 0.1, tmap["S05_05B"]["start"] + 4.1, "Тупой: — А как же твои процессы? Как ты их одних оставила?"),
        (tmap["S05_08A"]["start"] + 0.1, tmap["S05_08A"]["start"] + 5.3, "Шурик: — У меня целая команда — справится и с переводами, и с цифровым тенге!"),
        (tmap["S05_08B"]["start"] + 0.1, tmap["S05_08B"]["start"] + 2.9, "Шурик: — Главное — спасти друга!"),
        (tmap["S05_12A"]["start"] + 0.1, tmap["S05_12A"]["start"] + 4.2, "Нина: — Шурик! Ты пришла меня спасти?"),
        (tmap["S05_12B"]["start"] + 0.1, tmap["S05_12B"]["start"] + 6.5, "Шурик: — Конечно! Мы своих не бросаем! Мы — одна команда!"),

        (tmap["S06_01A"]["start"] + 0.1, tmap["S06_01A"]["start"] + 3.6, "Бывалый: — Всё, сдаёмся! Только не приводите аудит!"),
        (tmap["S06_01B"]["start"] + 0.2, tmap["S06_01B"]["start"] + 3.0, "Тупой: — Можно без замечаний и штрафов?"),
        (tmap["S06_04A"]["start"] + 0.1, tmap["S06_04A"]["start"] + 5.5, "Шурик: — Если всё исправите до конца года — штрафов не будет!"),
        (tmap["S06_04B"]["start"] + 0.1, tmap["S06_04B"]["start"] + 5.2, "Нина: — А не успеете — не получите тринадцатую зарплату и KPI!"),
        (tmap["S06_07A"]["start"] + 0.1, tmap["S06_07A"]["start"] + 5.9, "Шурик: — Коллеги! Партнёры сопровождаются, платежи и переводы прошли без зависаний!"),
        (tmap["S06_07B"]["start"] + 0.1, tmap["S06_07B"]["start"] + 2.3, "Нина: — Процессы работают!"),
        (tmap["S06_07C"]["start"] + 0.2, tmap["S06_07C"]["start"] + 5.2, "Шурик и Нина: — А год — закрыт! Ура! С Новым годом!"),
    ]

    srt_path = OUT / "BCC_2026_OPERATION_SAVE_NINA_FINAL.srt"
    srt_path.write_text(
        "\n".join(f"{i}\n{format_srt_ts(s)} --> {format_srt_ts(e)}\n{txt}\n" for i, (s, e, txt) in enumerate(srt_rows, 1)),
        encoding="utf-8"
    )

    out_mp4 = OUT / "BCC_2026_OPERATION_SAVE_NINA_FINAL_1080P.mp4"
    run([
        "ffmpeg", "-y",
        "-i", str(TMP / "master_v_copy.mp4"),
        "-i", str(TMP / "final_audio.wav"),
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

    report = {
        "output_mp4": str(out_mp4),
        "final_copy": str(FINAL_OUT / out_mp4.name),
        "srt_file": str(FINAL_OUT / srt_path.name),
        "total_duration_sec": round(total_dur, 2),
        "under_300s_spec": total_dur <= 300.0,
        "scene_boundaries": {
            "S01": [0.0, round(s1_e, 2)],
            "S02": [round(s1_e, 2), round(s2_e, 2)],
            "S03": [round(s2_e, 2), round(s3_e, 2)],
            "S04": [round(s3_e, 2), round(s4_e, 2)],
            "S05": [round(s4_e, 2), round(s5_e, 2)],
            "S06": [round(s5_e, 2), round(total_dur, 2)],
        },
        "loudnorm_measured": ln_stats,
        "segments_count": len(timeline),
        "timeline": timeline,
    }
    (OUT / "final_film_build_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"FINAL FILM BUILT: {out_mp4} | {total_dur:.2f}s (<=300s: {total_dur<=300.0}) | 1080p 24fps Rec.709 -14 LUFS!")

if __name__ == "__main__":
    main()
