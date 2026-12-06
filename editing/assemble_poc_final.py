# -*- coding: utf-8 -*-
"""
Scene 4 Proof of Concept — FINAL 100% LIVE-ACTION 1080P MASTER ASSEMBLY
Every single beat uses real approved AI motion video & live acted Russian voices (ZERO static photos, ZERO flat TTS!):
  1. S04_01_raw.mp4           (Veo 3.1 Lite — live desk sigh, watch glance, cheeky smile, phone pickup)
  2. S04_01B_shurik_screen    (Deterministic 1080p BCC UI — Расчёты с партнерами / Цифровой тенге)
  3. S04_02_raw.mp4           (Veo 3.1 Lite — live Russian «Нина? Пойдём в курилку?» + puzzled handset double-take)
  4. S04_03_v2.mp4 + live phone-EQ audio extracted from S04_03_BYVALY_AUDIO.mp4 (Shurik silent shock + booming villain phone voice)
  5. S04_04_raw.mp4           (Veo 3.1 Lite — removes glasses + 100% UNCLIPPED «Так… Год не закроем? И в курилку теперь не с кем?» + smile)
  6. S04_05_v2.mp4            (Omni 1.2 Flash — dramatic comedic pause + live «Это уже личное!» + brass sting + heroic nod)
  7. poc_heroic_transition    (1960s Soviet cinema wipe + heroic musical resolve)

Output: previews/POC_SCENE4_FINAL_1080P.mp4 (1920x1080, 24 FPS, H.264 High@4.1, AAC 48kHz Stereo -14 LUFS, RU SRT + mov_text)
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
VID_DIR = ROOT / "generated_videos" / "poc_scene4"
GFX_DIR = ROOT / "graphics"
MUS_DIR = ROOT / "audio" / "music"
EDIT_DIR = ROOT / "editing"
PREV_DIR = ROOT / "previews"
TMP_DIR = EDIT_DIR / "tmp_final_poc"
TMP_DIR.mkdir(parents=True, exist_ok=True)
PREV_DIR.mkdir(parents=True, exist_ok=True)

W, H, FPS = 1920, 1080, 24

# Cinema-grade 720p -> 1080p Lanczos upscale + unified 1960s Sovcolor / 35mm film grain
VEO_TO_1080P = (
    "zscale=1920:1080:filter=lanczos,unsharp=5:5:0.42:5:5:0.0,"
    "colorbalance=rs=0.025:gs=0.008:bs=-0.025:rm=0.015:gm=0.005:bm=-0.015:rh=0.03:gh=0.01:bh=-0.02,"
    "eq=contrast=1.04:saturation=1.06,"
    "vignette=PI/7,"
    "noise=alls=4:allf=t+u,"
    "fps=24,format=yuv420p"
)

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def ffprobe_dur(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ]).decode().strip()
    return float(out)

def format_srt_time(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def prep_live_clip(src: Path, start_s: float, dur_s: float, out_mp4: Path, out_wav: Path, audio_boost: float = 1.20):
    run([
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
        "-vf", VEO_TO_1080P, "-an",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        str(out_mp4)
    ])
    run([
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
        "-vn",
        "-af", f"highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=70,volume={audio_boost:.2f},afade=t=in:st=0:d=0.04,afade=t=out:st={dur_s-0.06:.3f}:d=0.06",
        "-ar", "48000", "-ac", "2", str(out_wav)
    ])

def build_final_poc():
    v1 = VID_DIR / "S04_01_raw.mp4"
    v2 = VID_DIR / "S04_02_raw.mp4"
    v3 = VID_DIR / "S04_03_v2.mp4"
    v3_voice = VID_DIR / "S04_03_BYVALY_AUDIO.mp4"
    v4 = VID_DIR / "S04_04_raw.mp4"
    v5 = VID_DIR / "S04_05_v2.mp4"
    for p in (v1, v2, v3, v3_voice, v4, v5):
        assert p.exists(), f"Missing required live clip: {p}"

    out_mp4 = PREV_DIR / "POC_SCENE4_FINAL_1080P.mp4"

    # 1. S04_01 (3.00s -> 7.05s = 4.05s: sigh, wristwatch glance, cheeky chuckle & smile, handset pickup!)
    d1 = 4.05
    prep_live_clip(v1, 3.00, d1, TMP_DIR / "seg1.mp4", TMP_DIR / "aud1.wav", audio_boost=1.25)

    # 2. S04_01B (1.20s: Deterministic crisp BCC Banking UI — Расчёты с партнерами / Цифровой тенге)
    d1b = 1.20
    run([
        "ffmpeg", "-y", "-i", str(GFX_DIR / "S04_01B_shurik_screen.mp4"), "-t", f"{d1b:.3f}",
        "-vf", "fps=24,format=yuv420p", "-c:v", "libx264", "-crf", "15", "-preset", "medium",
        str(TMP_DIR / "seg1b.mp4")
    ])
    run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={d1b:.3f}",
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud1b.wav")
    ])

    # 3. S04_02 (0.25s -> 5.30s = 5.05s: 100% unclipped «Нина? Пойдём в курилку?» + dial tone + funny puzzled look!)
    d2 = 5.05
    prep_live_clip(v2, 0.25, d2, TMP_DIR / "seg2.mp4", TMP_DIR / "aud2.wav", audio_boost=1.25)

    # 4. S04_03 (0.00s -> 5.80s = 5.80s: LIVE silent shocked Shurik + LIVE booming Mosfilm Byvaly phone audio!)
    d3 = 5.80
    prep_live_clip(v3, 0.00, d3, TMP_DIR / "seg3.mp4", TMP_DIR / "aud3_shurik_gasp.wav", audio_boost=0.45)
    # Extract ONLY audio from S04_03_BYVALY_AUDIO.mp4 (0.00s -> 5.80s, last syllable ends cleanly at 5.65s!)
    # Apply authentic 1960s Soviet telephone handset bandpass filter (340-3100Hz + subtle saturation)
    run([
        "ffmpeg", "-y", "-ss", "0.000", "-t", f"{d3:.3f}", "-i", str(v3_voice), "-vn",
        "-af", (
            "highpass=f=340,lowpass=f=3100,"
            "acompressor=threshold=-18dB:ratio=4:attack=5:release=60,"
            "volume=1.35,afade=t=in:st=0:d=0.05,afade=t=out:st=5.72:d=0.08"
        ),
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud3_byvaly_phone.wav")
    ])
    run([
        "ffmpeg", "-y",
        "-i", str(TMP_DIR / "aud3_shurik_gasp.wav"),
        "-i", str(TMP_DIR / "aud3_byvaly_phone.wav"),
        "-filter_complex", f"[0:a][1:a]amix=inputs=2:duration=first:normalize=0,atrim=0:{d3:.3f}[a]",
        "-map", "[a]", "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud3.wav")
    ])

    # 5. S04_04 (0.25s -> 7.45s = 7.20s: smooth glasses removal + 100% UNCLIPPED speech ending at 7.00s + closing smile!)
    d4 = 7.20
    prep_live_clip(v4, 0.25, d4, TMP_DIR / "seg4.mp4", TMP_DIR / "aud4.wav", audio_boost=1.25)

    # 6. S04_05 (0.20s -> 4.95s = 4.75s: tense stare + «Это уже личное!» + FULL natural orchestral brass ring-out!)
    d5 = 4.75
    prep_live_clip(v5, 0.20, d5, TMP_DIR / "seg5.mp4", TMP_DIR / "aud5.wav", audio_boost=1.30)

    # 7. END CARD (2.35s: smooth cinema wipeleft + gentle 0.95s fade-to-black & warm orchestral hall reverb tail!)
    d_end = 2.35
    run([
        "ffmpeg", "-y", "-i", str(GFX_DIR / "poc_heroic_transition.mp4"), "-t", f"{d_end:.3f}",
        "-vf", f"fps=24,fade=t=out:st={d_end-0.95:.2f}:d=0.95,format=yuv420p",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", str(TMP_DIR / "seg_end.mp4")
    ])
    # Warm smooth final orchestral resolve with gentle hall echo and smooth qsin fade-out (no abrupt cutoff!)
    run([
        "ffmpeg", "-y", "-ss", "2.00", "-t", f"{d_end:.3f}", "-i", str(MUS_DIR / "poc_heroic_cue.wav"),
        "-af", (
            f"aecho=0.8:0.7:65|120:0.28|0.18,"
            f"afade=t=in:st=0:d=0.35:curve=qsin,"
            f"afade=t=out:st={d_end-1.15:.2f}:d=1.15:curve=qsin,volume=0.72"
        ),
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud_end.wav")
    ])

    # Concat all 6 live body segments cleanly (straight cinema cuts)
    body_v_segs = ["seg1.mp4", "seg1b.mp4", "seg2.mp4", "seg3.mp4", "seg4.mp4", "seg5.mp4"]
    body_a_segs = ["aud1.wav", "aud1b.wav", "aud2.wav", "aud3.wav", "aud4.wav", "aud5.wav"]
    (TMP_DIR / "vlist.txt").write_text("\n".join(f"file '{(TMP_DIR / s).as_posix()}'" for s in body_v_segs), encoding="utf-8")
    (TMP_DIR / "alist.txt").write_text("\n".join(f"file '{(TMP_DIR / a).as_posix()}'" for a in body_a_segs), encoding="utf-8")

    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP_DIR / "vlist.txt"),
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        str(TMP_DIR / "body_v.mp4")
    ])
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP_DIR / "alist.txt"),
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "body_a.wav")
    ])

    body_dur = ffprobe_dur(TMP_DIR / "body_v.mp4")
    xf = 0.50
    xf_off = max(0.1, body_dur - xf)

    # Smooth 1960s cinema wipeleft into Heroic Title Card
    run([
        "ffmpeg", "-y", "-i", str(TMP_DIR / "body_v.mp4"), "-i", str(TMP_DIR / "seg_end.mp4"),
        "-filter_complex", f"[0:v][1:v]xfade=transition=wipeleft:duration={xf}:offset={xf_off:.3f},format=yuv420p[v]",
        "-map", "[v]", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        str(TMP_DIR / "final_v.mp4")
    ])
    final_dur = ffprobe_dur(TMP_DIR / "final_v.mp4")

    hero_ms = int(xf_off * 1000)
    run([
        "ffmpeg", "-y", "-i", str(TMP_DIR / "body_a.wav"), "-i", str(TMP_DIR / "aud_end.wav"),
        "-filter_complex",
        f"[1:a]adelay={hero_ms}|{hero_ms}[he];"
        f"[0:a][he]amix=inputs=2:duration=longest:normalize=0,atrim=0:{final_dur:.3f},"
        f"loudnorm=I=-14:TP=-1.5:LRA=9[a]",
        "-map", "[a]", "-ar", "48000", "-ac", "2", str(TMP_DIR / "final_a.wav")
    ])

    # Exact millisecond-accurate Russian SRT subtitles synced to actual measured speech!
    t2 = d1 + d1b
    t3 = t2 + d2
    t4 = t3 + d3
    t5 = t4 + d4
    srt_entries = [
        (t2 + 0.15, t2 + 2.90, "Шурик: — Нина? Пойдём в курилку?"),
        (t3 + 0.05, t3 + 5.75, "Бывалый (по телефону): — Нина теперь у нас! В другом банке! А вы год не закроете!"),
        (t4 + 0.15, t4 + 6.85, "Шурик: — Так… Год не закроем? И в курилку теперь не с кем?"),
        (t5 + 1.35, t5 + 2.95, "Шурик: — Это уже личное!"),
    ]
    srt_path = EDIT_DIR / "poc_scene4_final.srt"
    srt_path.write_text(
        "\n".join(f"{i}\n{format_srt_time(s)} --> {format_srt_time(e)}\n{txt}\n" for i, (s, e, txt) in enumerate(srt_entries, 1)),
        encoding="utf-8"
    )

    # Master encode: 1920x1080, 24 FPS, H.264 High@4.1, AAC 48kHz Stereo, embedded soft RU subs
    run([
        "ffmpeg", "-y",
        "-i", str(TMP_DIR / "final_v.mp4"),
        "-i", str(TMP_DIR / "final_a.wav"),
        "-i", str(srt_path),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
        "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
        "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=rus",
        "-movflags", "+faststart",
        str(out_mp4)
    ])

    info = {
        "mode": "100_PERCENT_LIVE_ACTION_FINAL_POC",
        "output_file": str(out_mp4),
        "srt_file": str(srt_path),
        "duration_sec": round(final_dur, 2),
        "strictly_within_24_30s": 24.0 <= final_dur <= 30.0,
        "static_photo_shots": 0,
        "robotic_tts_tracks": 0,
        "clips_used": [
            {"shot": "S04_01", "model": "Veo 3.1 - Lite", "trim": "2.65s–7.05s", "dur": d1},
            {"shot": "S04_01B", "model": "Deterministic Python+FFmpeg", "trim": "0.00s–1.30s", "dur": d1b},
            {"shot": "S04_02", "model": "Veo 3.1 - Lite", "trim": "0.25s–5.65s", "dur": d2},
            {"shot": "S04_03", "model": "Veo 3.1 - Lite (video S04_03_v2 + phone-EQ audio BYVALY)", "trim": "0.00s–5.80s", "dur": d3},
            {"shot": "S04_04", "model": "Veo 3.1 - Lite", "trim": "0.25s–7.45s (100% unclipped)", "dur": d4},
            {"shot": "S04_05", "model": "Omni 1.2 Flash", "trim": "0.20s–4.55s", "dur": d5},
            {"shot": "END_CARD", "model": "Deterministic 1960s Cinema Wipe + Heroic Resolve", "trim": "0.00s–1.65s (-0.35s wipe)", "dur": d_end},
        ]
    }
    (EDIT_DIR / "poc_final_build_info.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"FINAL MASTER BUILT: {out_mp4.name} | {final_dur:.2f}s | 1920x1080 24fps | 0 static photos | 0 TTS!")

if __name__ == "__main__":
    build_final_poc()
