import pathlib, subprocess

p = pathlib.Path(r"C:\dev\BCC Corporate Film 2026\v3_build_manifest_audio_gfx.py")
txt = p.read_text(encoding="utf-8-sig")

old_try = """            for attempt in range(4):
                try:
                    comm = edge_tts.Communicate(txt, vname)
                    await comm.save(str(mp3))
                    if mp3.exists() and mp3.stat().st_size > 500:
                        break
                except Exception:
                    await asyncio.sleep(0.6)
            else:
                comm = edge_tts.Communicate(txt, "ru-RU-SvetlanaNeural")
                await comm.save(str(mp3))"""

new_try = """            ok = False
            for attempt in range(3):
                try:
                    v_try = vname if attempt < 2 else "ru-RU-SvetlanaNeural"
                    comm = edge_tts.Communicate(txt, v_try)
                    await comm.save(str(mp3))
                    if mp3.exists() and mp3.stat().st_size > 500:
                        ok = True
                        break
                except Exception:
                    await asyncio.sleep(1.5 * (attempt + 1))
            if not ok:
                sapi_wav = mp3.with_suffix(".sapi.wav")
                safe_t = txt.replace("'", "''")
                ps_cmd = (
                    "Add-Type -AssemblyName System.Speech; "
                    "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                    f"$s.SetOutputToWaveFile('{sapi_wav}'); "
                    f"$s.Speak('{safe_t}'); $s.Dispose()"
                )
                subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=True)
                subprocess.run(["ffmpeg", "-y", "-i", str(sapi_wav), str(mp3)],
                               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)"""

if old_try in txt:
    txt = txt.replace(old_try, new_try).replace("await asyncio.sleep(0.15)", "await asyncio.sleep(0.55)")
    p.write_text(txt, encoding="utf-8")
    print("Patched v3_build_manifest_audio_gfx.py cleanly.")
else:
    print("Already patched.")
