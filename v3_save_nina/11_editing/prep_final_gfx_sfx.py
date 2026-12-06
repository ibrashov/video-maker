# -*- coding: utf-8 -*-
"""
Prepare upgraded V3.3 deterministic 1080p Rec.709 graphics & winter brake-screech SFX:
1. S01_01_opening_poster_winter.mp4 (6.00s gentle Ken Burns push-in on razor-sharp 16:9 winter poster!)
2. S01_08_kidnapped_card_35s.mp4 (3.50s readable hold)
3. S02_06_whatsapp_alert_35s.mp4 (3.50s readable hold)
4. S04_08_sos_note_35s.mp4 (3.50s readable hold)
5. sfx_brake_screech.wav (realistic winter tire brake screech + snow skid stop for Living Chain climax!)
"""
import math
import subprocess
import wave
from pathlib import Path
import numpy as np

V3 = Path(r"C:\dev\BCC Corporate Film 2026\v3_save_nina")
PL = V3 / "04_poster_and_locations"
GFX = V3 / "06_graphics"
SFX = V3 / "07_audio" / "sfx"
SFX.mkdir(parents=True, exist_ok=True)

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def extend_card_to_35s(src_mp4: Path, out_mp4: Path, dur: float = 3.50):
    # Hold the crisp last readable frame smoothly using tpad=stop_mode=clone, then subtle 0.25s fade out
    run([
        "ffmpeg", "-y", "-i", str(src_mp4),
        "-vf", f"tpad=stop_mode=clone:stop_duration=2.5,trim=0:{dur:.2f},setpts=PTS-STARTPTS,fps=24,format=yuv420p,fade=t=out:st={dur-0.22:.2f}:d=0.22",
        "-an", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", "24",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(out_mp4)
    ])

def build_winter_poster_6s():
    src_png = PL / "POSTER_V3_WINTER_FINAL_16x9.png"
    out_mp4 = GFX / "S01_01_opening_poster_winter.mp4"
    # Smooth 6.00s (144 frames @ 24fps) Ken Burns zoom 1.00 -> 1.032 with gentle 0.35s fade-in and 0.25s fade-out
    run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(src_png), "-t", "6.00",
        "-vf", (
            "scale=3840:2160:flags=lanczos,"
            "zoompan=z='1+0.032*on/144':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=144:s=1920x1080:fps=24,"
            "fade=t=in:st=0:d=0.35,fade=t=out:st=5.75:d=0.25,format=yuv420p"
        ),
        "-an", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", "24",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        str(out_mp4)
    ])

def build_brake_screech_sfx():
    # Realistic 1.35s winter asphalt tire brake screech + crunchy snow skid halt!
    sr = 48000
    dur = 1.35
    n = int(sr * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    rng = np.random.default_rng(2026)

    # Pitch-dropping dual tire resonance (classic rubber squeal ~1850->1050 Hz + harmonic 3100->1750 Hz with jitter)
    jitter = np.sin(2 * np.pi * 27 * t) * 45 + np.sin(2 * np.pi * 63 * t) * 25
    f1 = 1920 * np.exp(-0.55 * t) + jitter
    f2 = 3250 * np.exp(-0.58 * t) + jitter * 1.4
    ph1 = 2 * np.pi * np.cumsum(f1) / sr
    ph2 = 2 * np.pi * np.cumsum(f2) / sr
    squeal = 0.42 * np.sin(ph1) + 0.28 * np.sin(ph2) + 0.14 * np.sin(2 * ph1 + 0.4)
    # Slight harmonic grit
    squeal = np.tanh(squeal * 2.1)

    # Winter snow/gravel skid friction noise (band-shaped)
    noise = rng.normal(0, 1.0, n)
    # Simple moving-average high-pass + crunch
    skid = noise - np.convolve(noise, np.ones(12) / 12.0, mode="same")
    # Crisp stop thump at 1.15s
    thump = np.exp(-((t - 1.14) / 0.045) ** 2) * np.sin(2 * np.pi * 85 * t) * 0.65

    # Envelope: sharp attack (0.04s), fierce sustain to 1.08s, abrupt halt at 1.25s
    env = np.clip(t / 0.04, 0, 1) * np.clip((1.22 - t) / 0.14, 0, 1)
    skid_env = np.clip(t / 0.06, 0, 1) * np.clip((1.30 - t) / 0.18, 0, 1)

    sig = 0.55 * squeal * env + 0.28 * skid * skid_env + thump
    sig = sig / (np.max(np.abs(sig)) + 1e-6) * 0.88
    pcm = (sig * 32767).astype(np.int16)
    stereo = np.column_stack([pcm, pcm]).ravel()

    out_wav = SFX / "sfx_brake_screech.wav"
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())

def main():
    build_winter_poster_6s()
    extend_card_to_35s(GFX / "S01_08_kidnapped_card.mp4", GFX / "S01_08_kidnapped_card_35s.mp4", 3.50)
    extend_card_to_35s(GFX / "S02_06_whatsapp_alert.mp4", GFX / "S02_06_whatsapp_alert_35s.mp4", 3.50)
    extend_card_to_35s(GFX / "S04_08_sos_note.mp4", GFX / "S04_08_sos_note_35s.mp4", 3.50)
    build_brake_screech_sfx()
    print("GFX_AND_SFX_V33_READY")

if __name__ == "__main__":
    main()
