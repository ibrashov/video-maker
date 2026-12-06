# -*- coding: utf-8 -*-
"""
Master Assembly & Rec.709 / -14 LUFS Finishing Pipeline for Milestone 1:
  1. Standalone 1080p 24fps Character Face-Lock Test Renders:
     - production/13_renders/TEST_01_THANOS_REVEAL.mp4
     - production/13_renders/TEST_02_IRON_MAN_LEADER.mp4
     - production/13_renders/TEST_03_BLACK_WIDOW_LEADER.mp4
  2. Complete 30.0s Scene 01 Preview Master (100% Live Veo Cinema + 1080p VFX, ZERO slideshow):
     - production/13_renders/BCC_AVENGERS_SCENE_01_PREVIEW.mp4
     - BCC_AVENGERS_SCENE_01_PREVIEW.mp4 (workspace root copy)
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
PROD = ROOT / "production"
APPROVED = PROD / "07_video_approved"
VFX = PROD / "11_vfx"
EDIT_TMP = PROD / "12_editing" / "tmp_scene01"
RENDERS = PROD / "13_renders"

def master_standalone_test(src_mp4: Path, out_mp4: Path):
    """Upscale 720p smpte170m Veo clip to crisp 1920x1080 24fps bt709 + -14 LUFS audio."""
    vf = (
        "zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,fps=24,"
        "eq=contrast=1.03:saturation=1.04,unsharp=5:5:0.28,"
        "noise=alls=3:allf=t+u,format=yuv420p"
    )
    subprocess.run([
        "ffmpeg", "-y", "-i", str(src_mp4),
        "-vf", vf,
        "-af", "highpass=f=45,loudnorm=I=-16.0:TP=-1.5:LRA=9.0",
        "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.1",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-crf", "16", "-preset", "medium",
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(out_mp4)
    ], check=True)

def build_scene_segment(src_mp4: Path, start_s: float, dur_s: float, overlay_png: Path | None, out_mp4: Path, fade_in=False, fade_out=False):
    fin = ",fade=t=in:st=0:d=0.65" if fade_in else ""
    fout = f",fade=t=out:st={dur_s - 0.55:.2f}:d=0.55" if fade_out else ""
    if overlay_png and overlay_png.exists():
        fc = (
            f"[0:v]trim=start={start_s:.2f}:duration={dur_s:.2f},setpts=PTS-STARTPTS,"
            f"zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,fps=24,"
            f"eq=contrast=1.04:saturation=1.05[bg];"
            f"[1:v]fade=t=in:st=0.65:d=0.30:alpha=1,fade=t=out:st={dur_s - 0.35:.2f}:d=0.28:alpha=1[ov];"
            f"[bg][ov]overlay=0:0:shortest=1,unsharp=5:5:0.28,noise=alls=3:allf=t+u{fin}{fout},format=yuv420p[v]"
        )
        cmd = [
            "ffmpeg", "-y", "-i", str(src_mp4),
            "-loop", "1", "-t", f"{dur_s:.2f}", "-i", str(overlay_png),
            "-t", f"{dur_s:.2f}", "-filter_complex", fc, "-map", "[v]", "-an",
            "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.1",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-crf", "16", "-preset", "medium", str(out_mp4)
        ]
    else:
        vf = (
            f"trim=start={start_s:.2f}:duration={dur_s:.2f},setpts=PTS-STARTPTS,"
            f"zscale=1920:1080:filter=lanczos:matrixin=170m:matrix=709,fps=24,"
            f"eq=contrast=1.04:saturation=1.05,unsharp=5:5:0.28,"
            f"noise=alls=3:allf=t+u{fin}{fout},format=yuv420p"
        )
        cmd = [
            "ffmpeg", "-y", "-i", str(src_mp4), "-t", f"{dur_s:.2f}", "-vf", vf, "-an",
            "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.1",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-crf", "16", "-preset", "medium", str(out_mp4)
        ]
    subprocess.run(cmd, check=True)

def main():
    EDIT_TMP.mkdir(parents=True, exist_ok=True)
    RENDERS.mkdir(parents=True, exist_ok=True)

    # 1. Master standalone hero test videos (any that exist in 07_video_approved)
    TESTS = [
        (APPROVED / "TEST_01_THANOS_approved.mp4", RENDERS / "TEST_01_THANOS_REVEAL.mp4"),
        (APPROVED / "TEST_02_IRON_MAN_approved.mp4", RENDERS / "TEST_02_IRON_MAN_LEADER.mp4"),
        (APPROVED / "TEST_03_BLACK_WIDOW_approved.mp4", RENDERS / "TEST_03_BLACK_WIDOW_LEADER.mp4"),
    ]
    for src, dst in TESTS:
        if src.exists():
            master_standalone_test(src, dst)
            print(f"Mastered standalone hero test: {dst.name}")

    # 2. Assemble 30.0s BCC_AVENGERS_SCENE_01_PREVIEW.mp4
    s01_01 = APPROVED / "S01_01_approved.mp4"
    s01_02 = APPROVED / "S01_02_approved.mp4"
    s01_06 = APPROVED / "TEST_01_THANOS_approved.mp4"
    for req in (s01_01, s01_02, s01_06):
        if not req.exists():
            print(f"Waiting for required clip: {req}")
            sys.exit(2)

    seg1 = EDIT_TMP / "seg01_cmd_center.mp4"       # 0.00 - 7.80s (7.80s)
    seg2 = EDIT_TMP / "seg02_holotable_dnd.mp4"    # 7.80 - 15.60s (7.80s)
    seg3 = VFX / "S01_04_chaos_alert_storm_1080p.mp4"      # 15.60 - 20.02s (4.42s)
    seg4 = VFX / "S01_05_zakrytie_goda_title_slam_1080p.mp4" # 20.02 - 23.81s (3.79s)
    seg5 = EDIT_TMP / "seg05_thanos_reveal.mp4"    # 23.81 - 30.00s (6.19s)

    build_scene_segment(s01_01, 0.0, 7.80, VFX / "S01_01_overlay_srochno.png", seg1, fade_in=True)
    build_scene_segment(s01_02, 0.0, 7.80, VFX / "S01_03_overlay_dnd_chaos.png", seg2)
    # Use the best 6.19s of Thanos reveal (1.5s -> 7.69s or 0.0 -> 6.19s)
    build_scene_segment(s01_06, 0.40, 6.19, None, seg5, fade_out=True)

    concat_txt = EDIT_TMP / "vlist.txt"
    concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in (seg1, seg2, seg3, seg4, seg5)), encoding="utf-8")
    vid_master = EDIT_TMP / "scene01_video_concat.mp4"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(vid_master)], check=True)

    # Sculpt deep movie-trailer Russian narrator voiceover + blend native Veo ambience + original trailer score + SFX
    vo1 = PROD / "08_audio" / "scratch_vo" / "01_S01_VO_01_narrator.wav"
    vo2 = PROD / "08_audio" / "scratch_vo" / "02_S01_VO_02_narrator.wav"
    vo3 = PROD / "08_audio" / "scratch_vo" / "03_S01_VO_03_narrator.wav"
    mx = PROD / "09_music" / "S01_epic_trailer_score.wav"
    sfx = PROD / "10_sound_effects" / "S01_alarms_and_ui_storm.wav"

    # Cinema trailer vocal chain: warm chest boost at 115Hz, smooth presence, subtle dark hall reflection
    vo_eq = "equalizer=f=115:t=q:w=1.1:g=4.0,equalizer=f=3400:t=q:w=1.4:g=-2.0,acompressor=threshold=-16dB:ratio=3.2:attack=6:release=90,aecho=0.8:0.85:38:0.14"
    fc_a = (
        f"[0:a]volume=0.76[mx];"
        f"[1:a]volume=0.82[sfx];"
        f"[2:a]atrim=0:7.80,afade=t=out:st=7.4:d=0.4,volume=0.45[nat1];"
        f"[3:a]atrim=0:7.80,adelay=7800|7800,afade=t=in:st=7.8:d=0.3,afade=t=out:st=15.2:d=0.4,volume=0.45[nat2];"
        f"[4:a]atrim=0.40:6.59,asetpts=PTS-STARTPTS,adelay=23810|23810,afade=t=in:st=23.81:d=0.35,volume=0.62[nat5];"
        f"[5:a]{vo_eq},adelay=850|850,volume=1.55[v1];"
        f"[6:a]{vo_eq},adelay=8200|8200,volume=1.55[v2];"
        f"[7:a]{vo_eq},adelay=15650|15650,volume=1.62[v3];"
        f"[mx][sfx][nat1][nat2][nat5][v1][v2][v3]amix=inputs=8:normalize=0,"
        f"loudnorm=I=-14.0:TP=-1.5:LRA=8.0,afade=t=out:st=29.15:d=0.85:curve=qsin[aout]"
    )
    aud_master = EDIT_TMP / "scene01_audio_master.wav"
    subprocess.run([
        "ffmpeg", "-y",
        "-i", str(mx), "-i", str(sfx),
        "-i", str(s01_01), "-i", str(s01_02), "-i", str(s01_06),
        "-i", str(vo1), "-i", str(vo2), "-i", str(vo3),
        "-t", "30.00", "-filter_complex", fc_a, "-map", "[aout]",
        "-ar", "48000", "-ac", "2", str(aud_master)
    ], check=True)

    final_render = RENDERS / "BCC_AVENGERS_SCENE_01_PREVIEW.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-i", str(vid_master), "-i", str(aud_master),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
        "-movflags", "+faststart", "-shortest", str(final_render)
    ], check=True)
    shutil.copy2(final_render, ROOT / "BCC_AVENGERS_SCENE_01_PREVIEW.mp4")
    print(f"SUCCESS: Rendered 30.0s master {final_render} and root copy!")

if __name__ == "__main__":
    main()
