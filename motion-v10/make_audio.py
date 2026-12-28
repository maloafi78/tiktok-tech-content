# -*- coding: utf-8 -*-
"""Generate Saudi voiceover (edge-tts ar-SA-HamedNeural) for motion-v10 scenes."""
import sys, asyncio, json, subprocess
from pathlib import Path

WS = Path(r"C:\Users\c80_8\Documents\deepseek-harness\default-workspace")
sys.path.insert(0, str(WS / "tiktok-daily" / "libs"))
import edge_tts

OUT = WS / "motion-v10"
VOICE_DIR = OUT / "voice"
VOICE_DIR.mkdir(parents=True, exist_ok=True)
FFPROBE = r"C:\Users\c80_8\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffprobe.exe"

data = json.loads((OUT / "script.json").read_text(encoding="utf-8"))
voice = data["voice"]
rate = data.get("rate", "+10%")


async def synth():
    for i, sc in enumerate(data["scenes"], 1):
        mp3 = VOICE_DIR / f"scene-{i:02d}.mp3"
        if mp3.exists() and mp3.stat().st_size > 1000:
            print("exists", i, mp3.stat().st_size, flush=True)
            continue
        com = edge_tts.Communicate(sc["text"], voice, rate=rate)
        await com.save(str(mp3))
        print("synth", i, mp3.stat().st_size, flush=True)


asyncio.run(synth())

durs = []
for i in range(1, len(data["scenes"]) + 1):
    mp3 = VOICE_DIR / f"scene-{i:02d}.mp3"
    r = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(mp3)], capture_output=True, text=True)
    d = round(float(r.stdout.strip()), 2)
    durs.append(d)
    print(f"scene {i}: {d:.2f}s", flush=True)

print("TOTAL_VOICE", round(sum(durs), 2))
(OUT / "durations.json").write_text(json.dumps(durs), encoding="utf-8")
