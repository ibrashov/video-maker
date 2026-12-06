# -*- coding: utf-8 -*-
"""
Scene 4 Proof of Concept — Master FFmpeg Assembly (Live Veo 3.1 Native Audio + 1080p Upscale & 1960s Film Grade)
Automatically detects which Veo 3.1 Lite clips exist in generated_videos/poc_scene4/:
  - S04_01_raw.mp4 (LIVE Veo 3.1 approved!)
  - S04_02_raw.mp4 (LIVE Veo 3.1 approved — lively Russian speech «Нина? Пойдём в курилку?»)
  - S04_03_v2.mp4  (LIVE silent shock reaction — falls back cleanly to S04_03_fixed_keyframe.jpg if not yet generated)
  - S04_03_BYVALY_AUDIO.mp4 (LIVE Russian male villain voice — extracts & applies 1960s phone EQ; falls back to temp audio if missing)
  - S04_04_raw.mp4 (LIVE Veo 3.1 approved — removes glasses + lively Russian speech «Так… Год не закроем? И в курилку теперь не с кем?»)
  - S04_05_v2.mp4  (LIVE pause + «Это уже личное!» — falls back cleanly to S04_05_keyframe.png if not yet generated)

Outputs:
  - previews/POC_SCENE4_FINAL_1080P.mp4       (when all 5 live Veo clips are present)
  - previews/POC_SCENE4_HYBRID_LIVE_1080P.mp4 (when 3-4 live Veo clips are present; clearly labels pending shots)
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
KF_DIR = ROOT / "generated_images" / "poc_scene4"
VID_DIR = ROOT / "generated_videos" / "poc_scene4"
GFX_DIR = ROOT / "graphics"
DLG_DIR = ROOT / "audio" / "dialogue"
MUS_DIR = ROOT / "audio" / "music"
EDIT_DIR = ROOT / "editing"
PREV_DIR = ROOT / "previews"
TMP_DIR = EDIT_DIR / "tmp_live"
TMP_DIR.mkdir(parents=True, exist_ok=True)
PREV_DIR.mkdir(parents=True, exist_ok=True)

W, H, FPS = 1920, 1080, 24

# Cinema-grade 720p -> 1080p Lanczos upscale + unified 1960s Sovcolor / 35mm grain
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

def prep_live_veo(src: Path, start_s: float, dur_s: float, out_mp4: Path, out_wav: Path, audio_boost: float = 1.15):
    run([
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
        "-vf", VEO_TO_1080P, "-an",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", str(FPS),
        str(out_mp4)
    ])
    run([
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
        "-vn", "-af", f"highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=70,volume={audio_boost:.2f}",
        "-ar", "48000", "-ac", "2", str(out_wav)
    ])

def prep_still_placeholder(img: Path, dur_s: float, out_mp4: Path, zs: float, ze: float, badge: str):
    frames = max(1, int(round(dur_s * FPS)))
    z_step = (ze - zs) / max(1, frames - 1)
    safe = badge.replace(":", r"\:").replace("'", "")
    vf = (
        f"scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,"
        f"zoompan=z='{zs:.4f}+on*{z_step:.6f}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
        f"d={frames}:s={W}x{H}:fps={FPS},"
        f"colorbalance=rs=0.025:gs=0.008:bs=-0.025:rh=0.03:gh=0.01:bh=-0.02,"
        f"eq=contrast=1.04:saturation=1.06,vignette=PI/7,noise=alls=4:allf=t+u,"
        f"drawbox=x=36:y=28:w=490:h=44:color=black@0.55:t=fill,"
        f"drawtext=fontfile='C\\:/Windows/Fonts/consolab.ttf':text='{safe}':"
        f"x=52:y=40:fontsize=20:fontcolor=0xFFE082,format=yuv420p"
    )
    run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(img), "-t", f"{dur_s:.3f}",
        "-vf", vf, "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", str(FPS),
        str(out_mp4)
    ])

def build_live_poc():
    v1 = VID_DIR / "S04_01_raw.mp4"
    v2 = VID_DIR / "S04_02_raw.mp4"
    v3 = VID_DIR / "S04_03_v2.mp4"
    v3_voice = VID_DIR / "S04_03_BYVALY_AUDIO.mp4"
    v4 = VID_DIR / "S04_04_raw.mp4"
    v5 = VID_DIR / "S04_05_v2.mp4"

    all_live = all(p.exists() and p.stat().st_size > 100000 for p in (v1, v2, v3, v4, v5))
    out_mp4 = PREV_DIR / ("POC_SCENE4_FINAL_1080P.mp4" if all_live else "POC_SCENE4_HYBRID_LIVE_1080P.mp4")

    # 1. S04_01 (LIVE Veo 3.1: 2.40s -> 7.15s = 4.75s: funny sigh -> watch glance -> cheeky smile -> full phone pickup!)
    d_s1 = 4.75
    prep_live_veo(v1, 2.40, d_s1, TMP_DIR / "seg1.mp4", TMP_DIR / "aud1.wav", audio_boost=1.20)

    # 2. S04_01B (Deterministic BCC Banking Screen: 1.50s — clean cutaway covering handset pickup)
    d_s1b = 1.50
    run([
        "ffmpeg", "-y", "-i", str(GFX_DIR / "S04_01B_shurik_screen.mp4"), "-t", f"{d_s1b:.3f}",
        "-vf", "fps=24,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
        str(TMP_DIR / "seg1b.mp4")
    ])
    run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={d_s1b:.3f}",
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud1b.wav")
    ])

    # 3. S04_02 (LIVE Veo 3.1: 0.10s -> 5.85s = 5.75s: full «Нина? Пойдём в курилку?» + dial tone + funny puzzled double-take!)
    d_s2 = 5.75
    prep_live_veo(v2, 0.10, d_s2, TMP_DIR / "seg2.mp4", TMP_DIR / "aud2.wav", audio_boost=1.25)

    # 4. S04_03 (Competitor's voice from phone + Shurik shocked reaction)
    if v3_voice.exists() and v3_voice.stat().st_size > 100000:
        # Extract live Veo Byvaly male voice + apply authentic retro telephone EQ!
        run([
            "ffmpeg", "-y", "-i", str(v3_voice), "-vn",
            "-af", "highpass=f=340,lowpass=f=3100,acompressor=threshold=-18dB:ratio=4:attack=5:release=60,volume=1.40",
            "-ar", "48000", "-ac", "2", str(TMP_DIR / "byvaly_phone.wav")
        ])
        byvaly_wav = TMP_DIR / "byvaly_phone.wav"
        d_s3 = min(5.6, max(4.2, ffprobe_dur(byvaly_wav)))
    else:
        byvaly_wav = DLG_DIR / "poc_02_byvaly_phone.wav"
        # Speed slightly by 1.08x so it stays punchy (~5.0s)
        run([
            "ffmpeg", "-y", "-i", str(byvaly_wav),
            "-af", "rubberband=tempo=1.10,volume=1.15",
            "-ar", "48000", "-ac", "2", str(TMP_DIR / "byvaly_phone.wav")
        ])
        byvaly_wav = TMP_DIR / "byvaly_phone.wav"
        d_s3 = round(ffprobe_dur(byvaly_wav) + 0.35, 2)

    if v3.exists() and v3.stat().st_size > 100000:
        prep_live_veo(v3, 0.0, d_s3, TMP_DIR / "seg3.mp4", TMP_DIR / "aud3_bg.wav", audio_boost=0.35)
        run([
            "ffmpeg", "-y", "-i", str(TMP_DIR / "aud3_bg.wav"), "-i", str(byvaly_wav),
            "-filter_complex", f"[0:a][1:a]amix=inputs=2:duration=first:normalize=0,atrim=0:{d_s3:.3f}[a]",
            "-map", "[a]", "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud3.wav")
        ])
    else:
        img3 = KF_DIR / "S04_03_fixed_keyframe.jpg"
        prep_still_placeholder(img3, d_s3, TMP_DIR / "seg3.mp4", 1.00, 1.08, "PENDING FLOW CLIP: S04_03 (SHOCK)")
        run([
            "ffmpeg", "-y", "-i", str(byvaly_wav),
            "-af", f"adelay=150|150,apad,atrim=0:{d_s3:.3f}",
            "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud3.wav")
        ])

    # 5. S04_04 (LIVE Veo 3.1: 0.15s -> 7.70s = 7.55s — 100% UNCLIPPED speech ending at 7.0s + closing cheeky smile!)
    d_s4 = 7.55
    prep_live_veo(v4, 0.15, d_s4, TMP_DIR / "seg4.mp4", TMP_DIR / "aud4.wav", audio_boost=1.25)

    # 6. S04_05 (Dramatic 1.6s pause + «Это уже личное!»)
    if v5.exists() and v5.stat().st_size > 100000:
        d_s5 = 3.8
        prep_live_veo(v5, 0.0, d_s5, TMP_DIR / "seg5.mp4", TMP_DIR / "aud5.wav", audio_boost=1.30)
        c_personal_offset = 1.6
    else:
        d_s5 = 3.6
        prep_still_placeholder(KF_DIR / "S04_05_keyframe.png", d_s5, TMP_DIR / "seg5.mp4", 1.01, 1.11, "PENDING FLOW CLIP: S04_05 (FINAL LINE)")
        # Dramatic low pause + line at 1.65s
        run([
            "ffmpeg", "-y", "-i", str(MUS_DIR / "poc_tension_underscore.wav"),
            "-i", str(DLG_DIR / "poc_04_shurik_personal.wav"),
            "-filter_complex",
            f"[0:a]atrim=4.9:8.5,asetpts=PTS-STARTPTS,volume=0.45[bg];"
            f"[1:a]adelay=1650|1650,volume=1.30[vo];"
            f"[bg][vo]amix=inputs=2:duration=longest:normalize=0,atrim=0:{d_s5:.3f}[a]",
            "-map", "[a]", "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud5.wav")
        ])
        c_personal_offset = 1.65

    # 7. END CARD (Heroic retro 1960s fanfare + cinema wipe: 2.15s)
    d_end = 2.15
    run([
        "ffmpeg", "-y", "-i", str(GFX_DIR / "poc_heroic_transition.mp4"), "-t", f"{d_end:.3f}",
        "-vf", f"fps=24,fade=t=out:st={d_end-0.5:.2f}:d=0.5,format=yuv420p",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", str(TMP_DIR / "seg_end.mp4")
    ])
    run([
        "ffmpeg", "-y", "-i", str(MUS_DIR / "poc_heroic_cue.wav"),
        "-af", f"atrim=0:{d_end:.3f},afade=t=out:st={d_end-0.45:.2f}:d=0.45,volume=0.95",
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud_end.wav")
    ])

    # Concat main body (seg1 -> seg1b -> seg2 -> seg3 -> seg4 -> seg5), then cinema wipeleft into seg_end!
    body_segs = ["seg1.mp4", "seg1b.mp4", "seg2.mp4", "seg3.mp4", "seg4.mp4", "seg5.mp4"]
    body_auds = ["aud1.wav", "aud1b.wav", "aud2.wav", "aud3.wav", "aud4.wav", "aud5.wav"]

    (TMP_DIR / "vlist.txt").write_text("\n".join(f"file '{(TMP_DIR / s).as_posix()}'" for s in body_segs), encoding="utf-8")
    (TMP_DIR / "alist.txt").write_text("\n".join(f"file '{(TMP_DIR / a).as_posix()}'" for a in body_auds), encoding="utf-8")

    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP_DIR / "vlist.txt"),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", str(FPS),
        str(TMP_DIR / "body_v.mp4")
    ])
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP_DIR / "alist.txt"),
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "body_a.wav")
    ])

    body_dur = ffprobe_dur(TMP_DIR / "body_v.mp4")
    xf = 0.30
    xf_off = max(0.1, body_dur - xf)

    run([
        "ffmpeg", "-y", "-i", str(TMP_DIR / "body_v.mp4"), "-i", str(TMP_DIR / "seg_end.mp4"),
        "-filter_complex", f"[0:v][1:v]xfade=transition=wipeleft:duration={xf}:offset={xf_off:.3f},format=yuv420p[v]",
        "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", str(FPS),
        str(TMP_DIR / "final_v.mp4")
    ])
    final_dur = ffprobe_dur(TMP_DIR / "final_v.mp4")

    # Join audio so heroic musical cue punches RIGHT on the wipe transition!
    hero_ms = int(xf_off * 1000)
    run([
        "ffmpeg", "-y", "-i", str(TMP_DIR / "body_a.wav"), "-i", str(TMP_DIR / "aud_end.wav"),
        "-filter_complex",
        f"[1:a]adelay={hero_ms}|{hero_ms}[he];"
        f"[0:a][he]amix=inputs=2:duration=longest:normalize=0,atrim=0:{final_dur:.3f},"
        f"loudnorm=I=-14:TP=-1.5:LRA=9[a]",
        "-map", "[a]", "-ar", "48000", "-ac", "2", str(TMP_DIR / "final_a.wav")
    ])

    # Build accurate Russian SRT matched to actual live Veo speech timing!
    t2 = d_s1 + d_s1b
    t3 = t2 + d_s2
    t4 = t3 + d_s3
    t5 = t4 + d_s4
    srt_entries = [
        (t2 + 0.15, t2 + 3.45, "Шурик: — Нина? Пойдём в курилку?"),
        (t3 + 0.15, t3 + d_s3 - 0.15, "Бывалый (по телефону): — Нина теперь у нас! В другом банке! А вы год не закроете!"),
        (t4 + 0.25, t4 + 6.45, "Шурик: — Так… Год не закроем? И в курилку теперь не с кем?"),
        (t5 + c_personal_offset, t5 + d_s5 - 0.15, "Шурик: — Это уже личное!"),
    ]
    srt_path = EDIT_DIR / ("poc_scene4_final.srt" if all_live else "poc_scene4_hybrid.srt")
    srt_path.write_text(
        "\n".join(f"{i}\n{format_srt_time(s)} --> {format_srt_time(e)}\n{txt}\n" for i, (s, e, txt) in enumerate(srt_entries, 1)),
        encoding="utf-8"
    )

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
        "mode": "ALL_5_LIVE_VEO_FINAL" if all_live else "HYBRID_3_LIVE_VEO_PLUS_2_PENDING",
        "output": str(out_mp4),
        "srt": str(srt_path),
        "duration_sec": round(final_dur, 2),
        "in_24_30s_window": 24.0 <= final_dur <= 30.0,
        "live_veo_clips_included": [name for name, p in [("S04_01", v1), ("S04_02", v2), ("S04_03", v3), ("S04_04", v4), ("S04_05", v5)] if p.exists() and p.stat().st_size > 100000],
    }
    (EDIT_DIR / "poc_live_build_info.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"BUILT {out_mp4.name} | {final_dur:.2f}s | Mode: {info['mode']}")

if __name__ == "__main__":
    build_live_poc()
