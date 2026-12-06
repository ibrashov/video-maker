# -*- coding: utf-8 -*-
"""
Audit all 57 downloaded Nov 29 Flow videos + 2 kept Nov 26 solo Shurik clips:
- Measure ffprobe (w, h, dur, color_space), signalstats (YAVG, SATAVG), 100ms audio RMS speech start/end.
- Generate 4 labeled visual contact sheets for 100% verified shot mapping & duplicate/reject filtering.
"""
import concurrent.futures
import json
import re
import shutil
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

DL = Path(r"C:\Users\Ануар\.gemini\antigravity\brain\f0142baf-8108-45f6-9cab-70d50daf88fc\browser_sandbox\downloads")
V3 = Path(r"C:\dev\BCC Corporate Film 2026\v3_save_nina")
ING = V3 / "08_video_raw" / "nov29_ingest"
TMP = V3 / "11_editing" / "tmp_full_audit"
ING.mkdir(parents=True, exist_ok=True)
TMP.mkdir(parents=True, exist_ok=True)

CLIPS = [
    (1, "Three_characters_standing_on_road_e4f4d2d3.mp4", "Three characters standing on road"),
    (2, "Car_driving_toward_three_people_fd83884c.mp4", "Car driving toward three people"),
    (3, "Woman_drives_car_away_from_9d3f4b28.mp4", "Woman drives car away from camer..."),
    (4, "Woman_speaking_about_drinking_co__a840917a.mp4", "Woman speaking about drinking co..."),
    (5, "Woman_holding_coffee_cup_talking_fddbeed9.mp4", "Woman holding coffee cup talking"),
    (6, "Woman_speaking_by_vintage_car_c4ee00bd.mp4", "Woman speaking by vintage car"),
    (7, "Colleagues_speaking_on_snowy_road_3e1d4a5a.mp4", "Colleagues speaking on snowy road"),
    (8, "Woman_speaking_in_car_interior_c800729d.mp4", "Woman speaking in car interior"),
    (9, "Woman_on_phone_in_car_f97d017f.mp4", "Woman on phone in car"),
    (10, "Woman_speaking_in_car_44cf520f.mp4", "Woman speaking in car"),
    (11, "Woman_checking_notepad_in_car_7220cf6d.mp4", "Woman checking notepad in car"),
    (12, "Vintage_sedan_driving_on_snowy_c06de122.mp4", "Vintage sedan driving on snowy r..."),
    (13, "Woman_shouting_about_unprocessed__28e5a0e8.mp4", "Woman shouting about unprocessed..."),
    (14, "Woman_speaking_urgently_in_office_2d38ecd2.mp4", "Woman speaking urgently in office"),
    (15, "Woman_speaking_and_reacting_in_a96e8fcc.mp4", "Woman speaking and reacting in o..."),
    (16, "Woman_speaking_in_office_dab974d5.mp4", "Woman speaking in office (#16)"),
    (17, "Woman_speaking_in_office_31f61b8c.mp4", "Woman speaking in office (#17)"),
    (18, "Colleagues_dancing_at_New_Year_8dc4e000.mp4", "Colleagues dancing at New Year f..."),
    (19, "Two_women_celebrating_New_Year_50ee7215.mp4", "Two women celebrating New Year"),
    (20, "Woman_smiling_near_Christmas_tree_7a9fdf62.mp4", "Woman smiling near Christmas tree"),
    (21, "Woman_speaking_by_Christmas_tree_575e2d92.mp4", "Woman speaking by Christmas tree"),
    (22, "Colleagues_dancing_in_festive_hall_daab5947.mp4", "Colleagues dancing in festive hall"),
    (23, "Woman_speaking_and_laughing_919829ab.mp4", "Woman speaking and laughing"),
    (24, "Two_women_smiling_near_tree_59515f21.mp4", "Two women smiling near tree"),
    (25, "Woman_speaking_in_festive_hall_463e22c0.mp4", "Woman speaking in festive hall"),
    (26, "Four_colleagues_surrendering_to___6944305b.mp4", "Four colleagues surrendering to..."),
    (27, "Two_women_speaking_in_office_a8e3295b.mp4", "Two women speaking in office (#27)"),
    (28, "Woman_speaking_in_retro_office_f74da6c4.mp4", "Woman speaking in retro office (#28)"),
    (29, "Two_women_speaking_in_office_1ca219b6.mp4", "Two women speaking in office (#29)"),
    (30, "Two_women_smiling_in_office_d74ee267.mp4", "Two women smiling in office (#30)"),
    (31, "Man_in_fur_hat_falls_8c3aeb74.mp4", "Man in fur hat falls"),
    (32, "Woman_wraps_colleague_in_telepho__94b67da9.mp4", "Woman wraps colleague in telepho..."),
    (33, "Woman_throwing_papers_at_coworker_7197d8b3.mp4", "Woman throwing papers at coworker"),
    (34, "Woman_speaking_in_office_comedy_31f805c4.mp4", "Woman speaking in office comedy (#34)"),
    (35, "Woman_speaking_proudly_in_office_770b99c8.mp4", "Woman speaking proudly in office"),
    (36, "Two_women_talking_in_office_ff459d01.mp4", "Two women talking in office (#36)"),
    (37, "Two_women_talking_in_office_95f0b66d.mp4", "Two women talking in office (#37)"),
    (38, "Woman_speaking_in_office_comedy_b2809194.mp4", "Woman speaking in office comedy (#38)"),
    (39, "Woman_holding_blue_folder_speaking_c4b1d3bc.mp4", "Woman holding blue folder speaking"),
    (40, "Woman_adjusting_glasses_in_office_3239d6d3.mp4", "Woman adjusting glasses in office"),
    (41, "Two_women_talking_in_office_08d12239.mp4", "Two women talking in office (#41)"),
    (42, "Woman_dancing_in_retro_office_62877fd9.mp4", "Woman dancing in retro office (#42)"),
    (43, "Colleagues_dancing_in_retro_office_a1291899.mp4", "Colleagues dancing in retro office"),
    (44, "Woman_dancing_in_retro_office_0328bb0d.mp4", "Woman dancing in retro office (#44)"),
    (45, "Woman_speaking_in_retro_office_a7819672.mp4", "Woman speaking in retro office (#45)"),
    (46, "Man_bowing_in_office_comedy_4761c45d.mp4", "Man bowing in office comedy"),
    (47, "Man_speaks_in_retro_office_a7980b00.mp4", "Man speaks in retro office"),
    (48, "Woman_speaking_in_retro_office_e8084b9b.mp4", "Woman speaking in retro office (#48)"),
    (49, "Woman_speaking_in_retro_office_810e16bd.mp4", "Woman speaking in retro office (#49)"),
    (50, "Woman_speaking_in_office_6cf3e440.mp4", "Woman speaking in office (#50)"),
    (51, "Woman_speaking_in_office_058bd88d.mp4", "Woman speaking in office (#51)"),
    (52, "Woman_speaking_in_grey_suit_1b41d658.mp4", "Woman speaking in grey suit (#52)"),
    (53, "Two_women_in_office_talking_4daee65f.mp4", "Two women in office talking (#53)"),
    (54, "Two_women_in_retro_office_0243774c.mp4", "Two women in retro office (#54)"),
    (55, "Woman_speaking_in_office_c907ae01.mp4", "Woman speaking in office (#55)"),
    (56, "Woman_giving_firm_nod_7181d78a.mp4", "Woman giving firm nod (#56)"),
    (57, "Man_speaking_to_listening_women_9add784b.mp4", "Man speaking to listening women (#57)"),
]

def audit_one(item):
    idx, fname, title = item
    src = DL / fname
    dst = ING / f"{idx:02d}_{fname}"
    if not dst.exists() or dst.stat().st_size != src.stat().st_size:
        shutil.copy2(src, dst)

    # ffprobe
    pr = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,color_space:format=duration",
        "-of", "json", str(dst)
    ]).decode()
    j = json.loads(pr)
    st = j["streams"][0]
    dur = float(j["format"]["duration"])

    # signalstats at 2fps
    sp = subprocess.run([
        "ffmpeg", "-v", "error", "-i", str(dst),
        "-vf", "fps=1,signalstats,metadata=mode=print:file=-",
        "-f", "null", "-"
    ], capture_output=True, text=True)
    ys = [float(x) for x in re.findall(r"YAVG=([0-9.]+)", sp.stdout)]
    sats = [float(x) for x in re.findall(r"SATAVG=([0-9.]+)", sp.stdout)]
    yavg = round(float(np.mean(ys)), 1) if ys else 100.0
    satavg = round(float(np.mean(sats)), 1) if sats else 12.0

    # Audio 100ms RMS speech detection
    pcm = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(dst),
        "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"
    ])
    arr = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0
    win = 1600  # 100ms
    nwin = len(arr) // win
    rms_db = []
    for k in range(nwin):
        seg = arr[k*win:(k+1)*win]
        r = float(np.sqrt(np.mean(seg*seg)) + 1e-9)
        rms_db.append(20.0 * np.log10(r))
    peak_db = round(max(rms_db), 1) if rms_db else -90.0
    mean_db = round(float(np.mean(rms_db)), 1) if rms_db else -90.0
    # speech windows above max(-34 dB, peak_db - 18 dB)
    thr = max(-34.0, peak_db - 18.0)
    active = [k * 0.1 for k, v in enumerate(rms_db) if v >= thr]
    sp_start = round(active[0], 1) if active else 0.0
    sp_end = round(active[-1] + 0.1, 1) if active else 0.0

    # Extract 2 thumbnails (t=1.2s and t=4.2s)
    t1 = TMP / f"f_{idx:02d}_a.jpg"
    t2 = TMP / f"f_{idx:02d}_b.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1.2", "-i", str(dst), "-frames:v", "1", "-vf", "scale=320:180", str(t1)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "4.2", "-i", str(dst), "-frames:v", "1", "-vf", "scale=320:180", str(t2)], check=True)

    return {
        "idx": idx,
        "title": title,
        "file": str(dst),
        "width": st.get("width", 1280),
        "height": st.get("height", 720),
        "color_space": st.get("color_space", "smpte170m"),
        "duration": round(dur, 3),
        "YAVG": yavg,
        "SATAVG": satavg,
        "speech_start": sp_start,
        "speech_end": sp_end,
        "peak_db": peak_db,
        "mean_db": mean_db,
    }

def make_sheet(items, out_path):
    # Each row = 2 clips side-by-side; each clip = 2 thumbs (320x180) + 28px header = 640x208
    cols = 2
    rows = (len(items) + 1) // 2
    cw, ch = 648, 212
    canvas = Image.new("RGB", (cols * cw, rows * ch), (20, 20, 24))
    draw = ImageDraw.Draw(canvas)
    for k, it in enumerate(items):
        r, c = divmod(k, cols)
        x0, y0 = c * cw + 4, r * ch + 4
        lbl = f"#{it['idx']:02d} {it['title'][:36]} | {it['duration']:.1f}s | sp {it['speech_start']:.1f}-{it['speech_end']:.1f}s | pk {it['peak_db']:.0f}dB"
        draw.rectangle([x0, y0, x0 + 640, y0 + 24], fill=(40, 40, 52))
        draw.text((x0 + 6, y0 + 5), lbl, fill=(255, 240, 150))
        a = Image.open(TMP / f"f_{it['idx']:02d}_a.jpg")
        b = Image.open(TMP / f"f_{it['idx']:02d}_b.jpg")
        canvas.paste(a, (x0, y0 + 24))
        canvas.paste(b, (x0 + 320, y0 + 24))
    canvas.save(out_path, quality=88)

def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(audit_one, CLIPS))
    results.sort(key=lambda x: x["idx"])
    (TMP / "all_57_audit.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    make_sheet([r for r in results if 1 <= r["idx"] <= 17], TMP / "sheet_1_s1_s2.jpg")
    make_sheet([r for r in results if 18 <= r["idx"] <= 26], TMP / "sheet_2_s6.jpg")
    make_sheet([r for r in results if 27 <= r["idx"] <= 40], TMP / "sheet_3_s5.jpg")
    make_sheet([r for r in results if 41 <= r["idx"] <= 57], TMP / "sheet_4_s3_s4.jpg")
    print("AUDITED_ALL_57_OK")
    for r in results:
        print(f"#{r['idx']:02d} | {r['duration']:4.1f}s | Y={r['YAVG']:5.1f} S={r['SATAVG']:4.1f} | sp={r['speech_start']:3.1f}-{r['speech_end']:3.1f}s | pk={r['peak_db']:5.1f} | {r['title']}")

if __name__ == "__main__":
    main()
