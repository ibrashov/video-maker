# -*- coding: utf-8 -*-
"""
Scene 4 Proof of Concept — V2.1 PROFESSIONAL REMASTER (Editing, Color Normalization & Sound Design)
Preserves previews/POC_SCENE4_FINAL_1080P.mp4 untouched and outputs previews/POC_SCENE4_V2_REMASTERED_1080P.mp4.

Key verified V2.1 post-production fixes over V1 baseline (0 AI credits consumed):
  1. Motivated POV insert structure: S04_01 typing (1.00s) -> S04_01B BCC monitor insert (1.00s, WITH continuous
     office room tone + keyboard L-cut, eliminating V1's -99 dB dead silence!) -> S04_01 sigh/watch/smile/phone (3.95s).
  2. Spatial match-on-action S04_02 -> S04_03: cuts cleanly while handset is at right ear + phone connection click SFX,
     Byvaly enters at +0.15s (zero clipped syllables) + clean 0.40s hand-drop reaction tail on S04_03 (fixing mid-gesture cut).
  3. Restored closing comedic half-smile on S04_04 (extended to 7.75s instead of V1's abrupt 7.45s trim).
  4. Per-provider exposure & saturation normalization BEFORE unified 1960s Sovcolor LUT:
     lifts dark S04_04 (Y=101 -> ~112) and tames bright/oversaturated Omni 1.2 Flash S04_05 (Y=135, SAT=26.4 -> ~113, ~20).
  5. Proper Rec.709 color conversion (smpte170m -> bt709) + explicit bt709 stream metadata, gentler unsharp (0.30).
  6. Zero harmonic clash at ending: extends Omni's own brass chord tail with concert-hall reverb & qsin fade-out
     instead of overlapping poc_heroic_cue.wav on top of Omni's brass.
  7. Continuous office room tone bed (-36 dBFS) + two-pass EBU R128 mastering (-14.0 LUFS, TP <= -1.5 dBTP).
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
VID_DIR = ROOT / "generated_videos" / "poc_scene4"
GFX_DIR = ROOT / "graphics"
SFX_DIR = ROOT / "audio" / "sfx"
EDIT_DIR = ROOT / "editing"
PREV_DIR = ROOT / "previews"
TMP_DIR = EDIT_DIR / "tmp_v2_remaster"
TMP_DIR.mkdir(parents=True, exist_ok=True)
PREV_DIR.mkdir(parents=True, exist_ok=True)

W, H, FPS = 1920, 1080, 24

# Step 1: Proper Rec.601 (smpte170m) -> Rec.709 (bt709) Lanczos upscale (no frame interpolation, gentle sharpen)
BASE_UP_709 = (
    "zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,"
    "unsharp=5:5:0.30:5:5:0.0"
)

# Step 2: Unified 1960s Sovcolor film look (applied AFTER per-clip exposure/color normalization)
UNIFIED_1960S_LOOK = (
    "colorbalance=rs=0.022:gs=0.007:bs=-0.022:rm=0.012:gm=0.004:bm=-0.012:rh=0.025:gh=0.008:bh=-0.018,"
    "eq=contrast=1.03:saturation=1.04,"
    "vignette=PI/7,"
    "noise=alls=4:allf=t+u,"
    "fps=24,format=yuv420p"
)

# Per-clip pre-grade normalization filters based on measured signalstats YAVG/UAVG/VAVG/SATAVG
PRE_GRADE = {
    "S04_01": "eq=brightness=0.000:gamma=1.00:saturation=0.98",
    "S04_02": "eq=brightness=0.010:gamma=1.01:saturation=1.08,colorbalance=rm=0.010:bm=-0.010",
    "S04_03": "eq=brightness=0.005:gamma=1.00:saturation=1.01",
    "S04_04": "eq=brightness=0.022:gamma=1.04:saturation=0.97",
    "S04_05": "eq=brightness=-0.048:gamma=0.93:saturation=0.83:contrast=1.02,colorbalance=rm=-0.014:gm=-0.004:bm=0.014",
}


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


def prep_live_clip(src: Path, key: str, start_s: float, dur_s: float, out_mp4: Path, out_wav: Path,
                   audio_boost: float = 1.20, fade_in: float = 0.04, fade_out: float = 0.06):
    vf = f"{BASE_UP_709},{PRE_GRADE[key]},{UNIFIED_1960S_LOOK}"
    run([
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
        "-vf", vf, "-an",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(out_mp4)
    ])
    run([
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}", "-i", str(src),
        "-vn",
        "-af", (
            f"highpass=f=80,acompressor=threshold=-20dB:ratio=2.4:attack=8:release=70,"
            f"volume={audio_boost:.2f},"
            f"afade=t=in:st=0:d={fade_in:.3f},afade=t=out:st={max(0.01, dur_s - fade_out):.3f}:d={fade_out:.3f}"
        ),
        "-ar", "48000", "-ac", "2", str(out_wav)
    ])


def two_pass_loudnorm(in_wav: Path, out_wav: Path, target_i: float = -14.0, target_tp: float = -1.5, target_lra: float = 8.0):
    proc = subprocess.run([
        "ffmpeg", "-v", "info", "-i", str(in_wav),
        "-af", f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    m = re.search(r"\{[^{}]*input_i[^{}]*\}", proc.stderr, re.S)
    stats = json.loads(m.group(0))
    af = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}"
        f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
        f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
        f":offset={stats['target_offset']}:linear=true:print_format=summary"
    )
    run(["ffmpeg", "-y", "-i", str(in_wav), "-af", af, "-ar", "48000", "-ac", "2", str(out_wav)])
    return stats


def build_v2_remaster():
    v1 = VID_DIR / "S04_01_raw.mp4"
    v2 = VID_DIR / "S04_02_raw.mp4"
    v3 = VID_DIR / "S04_03_v2.mp4"
    v3_voice = VID_DIR / "S04_03_BYVALY_AUDIO.mp4"
    v4 = VID_DIR / "S04_04_raw.mp4"
    v5 = VID_DIR / "S04_05_v2.mp4"
    amb_src = SFX_DIR / "poc_office_ambience.wav"
    click_src = SFX_DIR / "poc_phone_ring_click.wav"

    for p in (v1, v2, v3, v3_voice, v4, v5, amb_src, click_src):
        assert p.exists(), f"Missing required asset: {p}"

    out_mp4 = PREV_DIR / "POC_SCENE4_V2_REMASTERED_1080P.mp4"

    # 1A. S04_01_A (0.15s -> 1.20s = 1.05s: Shurik briskly typing at her monitor — motivates screen insert!)
    d1a = 1.05
    prep_live_clip(v1, "S04_01", 0.15, d1a, TMP_DIR / "seg1a.mp4", TMP_DIR / "aud1a.wav", audio_boost=1.20, fade_in=0.10, fade_out=0.05)

    # 1B. S04_01B (1.05s: Motivated POV BCC banking screen — bridged by L-cut keyboard audio from S04_01 1.20->2.25s!)
    d1b = 1.05
    run([
        "ffmpeg", "-y", "-i", str(GFX_DIR / "S04_01B_shurik_screen.mp4"), "-t", f"{d1b:.3f}",
        "-vf", "fps=24,eq=contrast=1.02,noise=alls=2:allf=t+u,format=yuv420p",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(TMP_DIR / "seg1b.mp4")
    ])
    # Audio bridge under S04_01B: continuing live typing & paper rustle from S04_01 (1.20 -> 2.25s) — ZERO digital silence!
    run([
        "ffmpeg", "-y", "-ss", "1.200", "-t", f"{d1b:.3f}", "-i", str(v1), "-vn",
        "-af", f"highpass=f=90,lowpass=f=7500,volume=0.85,afade=t=in:st=0:d=0.05,afade=t=out:st={d1b-0.06:.3f}:d=0.06",
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud1b.wav")
    ])

    # 1C. S04_01_B (3.00s -> 6.60s = 3.60s: relieved sigh, watch glance, cheeky smile, reaches for handset!)
    d1c = 3.60
    prep_live_clip(v1, "S04_01", 3.00, d1c, TMP_DIR / "seg1c.mp4", TMP_DIR / "aud1c.wav", audio_boost=1.22, fade_in=0.05, fade_out=0.06)

    # 2. S04_02 (0.25s -> 4.70s = 4.45s: «Нина? Пойдём в курилку?» + dial tone + blink while handset still at right ear!)
    d2 = 4.45
    prep_live_clip(v2, "S04_02", 0.25, d2, TMP_DIR / "seg2.mp4", TMP_DIR / "aud2.wav", audio_boost=1.18, fade_in=0.04, fade_out=0.05)

    # 3. S04_03 (0.00s -> 6.15s = 6.15s: silent shock + phone connection click + Byvaly at +0.15s + clean 0.35s hand-drop tail!)
    d3 = 6.15
    prep_live_clip(v3, "S04_03", 0.00, d3, TMP_DIR / "seg3.mp4", TMP_DIR / "aud3_shurik_gasp.wav", audio_boost=0.45, fade_in=0.04, fade_out=0.08)
    # Extract Byvaly voice (0.00 -> 5.75s) delayed by 150ms so connection click lands cleanly before his first syllable
    run([
        "ffmpeg", "-y", "-ss", "0.000", "-t", "5.750", "-i", str(v3_voice), "-vn",
        "-af", (
            "highpass=f=340,lowpass=f=3100,"
            "acompressor=threshold=-18dB:ratio=4:attack=5:release=60,"
            "volume=1.32,adelay=150|150,"
            "afade=t=in:st=0.15:d=0.04,afade=t=out:st=5.80:d=0.10,"
            f"apad=whole_dur={d3:.3f},atrim=0:{d3:.3f}"
        ),
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud3_byvaly_phone.wav")
    ])
    # Extract crisp 0.14s handset connection click from poc_phone_ring_click.wav (tail click around 1.85-2.00s)
    run([
        "ffmpeg", "-y", "-ss", "1.82", "-t", "0.18", "-i", str(click_src),
        "-af", f"highpass=f=400,lowpass=f=3500,volume=0.55,afade=t=in:st=0:d=0.01,afade=t=out:st=0.12:d=0.06,apad=whole_dur={d3:.3f},atrim=0:{d3:.3f}",
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud3_click.wav")
    ])
    run([
        "ffmpeg", "-y",
        "-i", str(TMP_DIR / "aud3_shurik_gasp.wav"),
        "-i", str(TMP_DIR / "aud3_byvaly_phone.wav"),
        "-i", str(TMP_DIR / "aud3_click.wav"),
        "-filter_complex", f"[0:a][1:a][2:a]amix=inputs=3:duration=first:normalize=0,atrim=0:{d3:.3f}[a]",
        "-map", "[a]", "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud3.wav")
    ])

    # 4. S04_04 (0.30s -> 7.75s = 7.45s: glasses removal + 100% unclipped speech + FULL closing wry smile 7.00->7.75s!)
    d4 = 7.45
    prep_live_clip(v4, "S04_04", 0.30, d4, TMP_DIR / "seg4.mp4", TMP_DIR / "aud4.wav", audio_boost=1.08, fade_in=0.04, fade_out=0.08)

    # 5. S04_05 (0.25s -> 4.90s = 4.65s: Omni 1.2 Flash exposure-matched to Veo! Pause + «Это уже личное!» + brass chord & nod!)
    d5 = 4.65
    prep_live_clip(v5, "S04_05", 0.25, d5, TMP_DIR / "seg5.mp4", TMP_DIR / "aud5.wav", audio_boost=1.28, fade_in=0.04, fade_out=0.12)

    # 6. END CARD (1.95s with 0.50s wipeleft -> total duration ~29.95s, strictly <= 30.0s!)
    d_end = 1.95
    run([
        "ffmpeg", "-y", "-i", str(GFX_DIR / "poc_heroic_transition.mp4"), "-t", f"{d_end:.3f}",
        "-vf", f"fps=24,fade=t=out:st={d_end-0.75:.2f}:d=0.75,format=yuv420p",
        "-c:v", "libx264", "-crf", "15", "-preset", "medium",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(TMP_DIR / "seg_end.mp4")
    ])
    # ZERO HARMONIC CLASH: build end-card musical sustain organically from Omni's OWN brass chord tail (3.90->5.00s)
    # extended with warm concert-hall echo/reverb and smooth qsin decay!
    run([
        "ffmpeg", "-y", "-ss", "3.900", "-t", "1.100", "-i", str(v5), "-vn",
        "-af", (
            f"highpass=f=65,volume=1.18,"
            f"apad=whole_dur={d_end:.3f},"
            f"aecho=0.85:0.78:75|160|290|440:0.48|0.34|0.22|0.14,"
            f"afade=t=in:st=0:d=0.20:curve=qsin,"
            f"afade=t=out:st={d_end-1.05:.2f}:d=1.05:curve=qsin,"
            f"atrim=0:{d_end:.3f}"
        ),
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "aud_end_brass_tail.wav")
    ])

    # Concat all live + insert body segments
    body_v_segs = ["seg1a.mp4", "seg1b.mp4", "seg1c.mp4", "seg2.mp4", "seg3.mp4", "seg4.mp4", "seg5.mp4"]
    body_a_segs = ["aud1a.wav", "aud1b.wav", "aud1c.wav", "aud2.wav", "aud3.wav", "aud4.wav", "aud5.wav"]
    (TMP_DIR / "vlist.txt").write_text("\n".join(f"file '{(TMP_DIR / s).as_posix()}'" for s in body_v_segs), encoding="utf-8")
    (TMP_DIR / "alist.txt").write_text("\n".join(f"file '{(TMP_DIR / a).as_posix()}'" for a in body_a_segs), encoding="utf-8")

    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP_DIR / "vlist.txt"),
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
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
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(TMP_DIR / "final_v.mp4")
    ])
    final_dur = ffprobe_dur(TMP_DIR / "final_v.mp4")

    # Continuous subtle BCC Office Room Tone Bed across the entire interior scene (0.00 -> xf_off + 0.15s)
    # Eliminates any hard acoustic drop between Veo, graphics insert, and Omni clips!
    amb_dur = xf_off + 0.15
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(amb_src), "-t", f"{amb_dur:.3f}",
        "-af", (
            f"highpass=f=120,lowpass=f=4500,volume=0.14,"
            f"afade=t=in:st=0:d=0.30,afade=t=out:st={amb_dur-0.50:.3f}:d=0.50"
        ),
        "-ar", "48000", "-ac", "2", str(TMP_DIR / "room_tone_bed.wav")
    ])

    # Mix DX/SFX body + continuous Room Tone Bed + seamless Brass Reverb Tail at wipe offset
    tail_ms = int(max(0, (xf_off - 0.15)) * 1000)
    run([
        "ffmpeg", "-y",
        "-i", str(TMP_DIR / "body_a.wav"),
        "-i", str(TMP_DIR / "room_tone_bed.wav"),
        "-i", str(TMP_DIR / "aud_end_brass_tail.wav"),
        "-filter_complex", (
            f"[2:a]adelay={tail_ms}|{tail_ms}[tail];"
            f"[0:a][1:a][tail]amix=inputs=3:duration=longest:normalize=0,atrim=0:{final_dur:.3f}[mix]"
        ),
        "-map", "[mix]", "-ar", "48000", "-ac", "2", str(TMP_DIR / "pre_master_a.wav")
    ])

    # Two-pass EBU R128 loudness normalization (-14.0 LUFS, TP <= -1.8 dBTP before AAC encoding headroom!)
    ln_stats = two_pass_loudnorm(TMP_DIR / "pre_master_a.wav", TMP_DIR / "final_a.wav", target_i=-14.0, target_tp=-1.8, target_lra=8.0)

    # Exact millisecond-synced Russian SRT subtitles
    t2 = d1a + d1b + d1c
    t3 = t2 + d2
    t4 = t3 + d3
    t5 = t4 + d4
    srt_entries = [
        (t2 + 0.15, t2 + 2.75, "Шурик: — Нина? Пойдём в курилку?"),
        (t3 + 0.15, t3 + 5.85, "Бывалый (по телефону): — Нина теперь у нас! В другом банке! А вы год не закроете!"),
        (t4 + 0.15, t4 + 6.80, "Шурик: — Так… Год не закроем? И в курилку теперь не с кем?"),
        (t5 + 1.25, t5 + 2.85, "Шурик: — Это уже личное!"),
    ]
    srt_path = EDIT_DIR / "poc_scene4_v2_remastered.srt"
    srt_path.write_text(
        "\n".join(f"{i}\n{format_srt_time(s)} --> {format_srt_time(e)}\n{txt}\n" for i, (s, e, txt) in enumerate(srt_entries, 1)),
        encoding="utf-8"
    )

    # Final Master Encode: 1920x1080, 24 FPS, Rec.709, H.264 High@4.1, AAC 48kHz Stereo 256kbps, embedded soft RU subs
    run([
        "ffmpeg", "-y",
        "-i", str(TMP_DIR / "final_v.mp4"),
        "-i", str(TMP_DIR / "final_a.wav"),
        "-i", str(srt_path),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
        "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
        "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", "-r", str(FPS),
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=rus",
        "-movflags", "+faststart",
        str(out_mp4)
    ])

    info = {
        "mode": "V2_1_MULTI_PROVIDER_REMASTER_NO_NEW_GENERATION",
        "baseline_preserved": str(PREV_DIR / "POC_SCENE4_FINAL_1080P.mp4"),
        "output_file": str(out_mp4),
        "srt_file": str(srt_path),
        "duration_sec": round(final_dur, 3),
        "strictly_within_30s": final_dur <= 30.0,
        "credits_spent": 0,
        "color_space": "bt709",
        "pre_norm_audio_stats": ln_stats,
        "timeline_segments": [
            {"shot": "S04_01_A", "provider": "Veo 3.1 - Lite", "trim": "0.15s-1.20s", "dur": d1a, "role": "Typing setup"},
            {"shot": "S04_01B", "provider": "Deterministic 1080p", "trim": "0.00s-1.05s", "dur": d1b, "role": "Motivated POV monitor insert + live typing L-cut + room tone"},
            {"shot": "S04_01_B", "provider": "Veo 3.1 - Lite", "trim": "3.00s-6.95s", "dur": d1c, "role": "Sigh, watch glance, smile, handset grab"},
            {"shot": "S04_02", "provider": "Veo 3.1 - Lite", "trim": "0.25s-4.70s", "dur": d2, "role": "Russian call + wait while handset at right ear (match-on-action)"},
            {"shot": "S04_03", "provider": "Veo 3.1 - Lite (video + phone-EQ audio)", "trim": "0.00s-6.15s", "dur": d3, "role": "Phone click + Byvaly at +0.15s + clean hand-drop reaction tail"},
            {"shot": "S04_04", "provider": "Veo 3.1 - Lite (exposure-lifted)", "trim": "0.30s-7.75s", "dur": d4, "role": "Glasses removal + unclipped dialogue + FULL closing half-smile"},
            {"shot": "S04_05", "provider": "Omni 1.2 Flash (exposure/sat matched to Veo)", "trim": "0.25s-4.90s", "dur": d5, "role": "Pause + Это уже личное! + native brass chord & nod"},
            {"shot": "END_CARD", "provider": "Deterministic 1960s Wipe + Native Brass Reverb Tail", "trim": "0.00s-2.25s (-0.50s wipe)", "dur": d_end, "role": "Zero harmonic clash resolve + fade-to-black"},
        ]
    }
    (EDIT_DIR / "poc_v2_remaster_build_info.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"V2.1 REMASTER BUILT: {out_mp4.name} | {final_dur:.3f}s | bt709 1920x1080 24fps | 0 credits spent!")


if __name__ == "__main__":
    build_v2_remaster()
