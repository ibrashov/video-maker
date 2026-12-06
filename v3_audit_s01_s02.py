# -*- coding: utf-8 -*-
import json, re, shutil, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile

DL = Path(r"C:\Users\Ануар\.gemini\antigravity\brain\f0142baf-8108-45f6-9cab-70d50daf88fc\browser_sandbox\downloads")
RAW = Path(r"C:\dev\BCC Corporate Film 2026\v3_save_nina\08_video_raw")
TMP = Path(r"C:\dev\BCC Corporate Film 2026\v3_save_nina\11_editing\tmp_audit")
TMP.mkdir(parents=True, exist_ok=True)

MAP = [
    ("S01_02", RAW / "S01_02_raw.mp4"),
    ("S01_03", RAW / "S01_03_1080p.mp4"),
    ("S01_04", DL / "Woman_talking_on_phone_in_e4d14674.mp4"),
    ("S01_05", DL / "Man_speaking_on_mountain_road_25a8164d.mp4"),
    ("S01_06", DL / "Woman_speaking_near_vintage_car_d9f51216.mp4"),
    ("S01_07", DL / "Woman_speaking_on_mountain_road_c2d6d650.mp4"),
    ("S02_01", DL / "Two_women_discussing_office_paym__5008fa95.mp4"),
    ("S02_02", DL / "Woman_speaking_in_office_bf23ae40.mp4"),
    ("S02_03", DL / "Woman_in_lab_coat_nods_08dffcbd.mp4"),
    ("S02_07", DL / "Woman_reacting_and_grabbing_folder_a8db997f.mp4"),
    ("S02_08", DL / "Woman_warning_urgently_in_coat_8d43a303.mp4"),
    ("S02_09", DL / "Woman_running_past_office_desk_ffbc9811_1080p.mp4"),
]

report = {}
print(f"{'SHOT':7s} | {'RES':9s} | {'DUR':5s} | {'CS':9s} | {'YAVG':5s} | {'SAT':5s} | {'SPEECH_START':12s} | {'SPEECH_END':10s} | {'MEAN_DB'}")
print("-" * 92)
for sid, src in MAP:
    dst = RAW / f"{sid}_raw.mp4"
    if src != dst:
        shutil.copy2(src, dst)
    # ffprobe
    pr = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,color_space,r_frame_rate",
        "-show_entries", "format=duration", "-of", "json", str(dst)
    ]).decode()
    info = json.loads(pr)
    vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    dur = float(info["format"]["duration"])
    cs = vs.get("color_space", "unknown")

    # signalstats
    ss = subprocess.run([
        "ffmpeg", "-ss", "1.0", "-t", "1.5", "-i", str(dst),
        "-vf", "signalstats,metadata=print:file=-", "-f", "null", "-"
    ], capture_output=True, text=True)
    yvals = [float(x) for x in re.findall(r"lavfi\.signalstats\.YAVG=([0-9.]+)", ss.stdout + ss.stderr)]
    svals = [float(x) for x in re.findall(r"lavfi\.signalstats\.SATAVG=([0-9.]+)", ss.stdout + ss.stderr)]
    yavg = sum(yvals) / len(yvals) if yvals else 112.0
    satavg = sum(svals) / len(svals) if svals else 20.0

    # 100ms RMS audio profile
    wav_p = TMP / f"{sid}.wav"
    subprocess.run(["ffmpeg", "-y", "-i", str(dst), "-vn", "-ar", "48000", "-ac", "1", str(wav_p)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sr, data = wavfile.read(str(wav_p))
    arr = data.astype(np.float32) / 32768.0
    step = int(sr * 0.1)
    dbs = []
    for i in range(0, len(arr) - step, step):
        rms = float(np.sqrt(np.mean(arr[i:i+step] ** 2)) + 1e-9)
        dbs.append(20.0 * np.log10(rms))
    # Speech threshold: > -32 dB (or peak - 18 dB)
    peak_db = max(dbs) if dbs else -60.0
    thr = max(-34.0, peak_db - 18.0)
    active = [i * 0.1 for i, d in enumerate(dbs) if d >= thr]
    sp_start = active[0] if active else 0.0
    sp_end = (active[-1] + 0.1) if active else dur
    mean_db = float(np.mean(dbs)) if dbs else -60.0

    report[sid] = {
        "file": str(dst), "width": vs["width"], "height": vs["height"],
        "duration": round(dur, 3), "color_space": cs,
        "YAVG": round(yavg, 1), "SATAVG": round(satavg, 1),
        "speech_start": round(sp_start, 2), "speech_end": round(sp_end, 2),
        "peak_db": round(peak_db, 1), "mean_db": round(mean_db, 1)
    }
    print(f"{sid:7s} | {vs['width']}x{vs['height']:4d} | {dur:5.2f} | {cs:9s} | {yavg:5.1f} | {satavg:5.1f} | {sp_start:11.2f}s | {sp_end:9.2f}s | {mean_db:5.1f} dB")

(TMP / "s01_s02_audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
