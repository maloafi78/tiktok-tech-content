# -*- coding: utf-8 -*-
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

WS = Path(r"C:\Users\c80_8\Documents\deepseek-harness\default-workspace")
FF = r"C:\Users\c80_8\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
OUT = WS / "motion-v1" / "verify_7_9"
OUT.mkdir(exist_ok=True)

plan = {"v7": [1.5, 10.5, 20.0, 32.5], "v8": [1.0, 7.0, 13.0, 27.0], "v9": [1.0, 7.0, 13.0, 31.5]}
tw = 240
rows = []
for vid, times in plan.items():
    p = WS / f"motion-{vid}" / f"deepseek-{vid}-motion.mp4"
    imgs = []
    for i, t in enumerate(times):
        o = OUT / f"{vid}_{i}.png"
        subprocess.run([FF, "-y", "-v", "error", "-ss", str(t), "-i", str(p), "-frames:v", "1", "-vf", f"scale={tw}:-1", str(o)])
        imgs.append(Image.open(o).convert("RGB"))
    rows.append((vid, times, imgs))

th = rows[0][2][0].height
sheet = Image.new("RGB", (4 * tw, len(rows) * (th + 22)), (12, 12, 12))
d = ImageDraw.Draw(sheet)
for r, (vid, times, imgs) in enumerate(rows):
    for c, im in enumerate(imgs):
        x, y = c * tw, r * (th + 22)
        sheet.paste(im, (x, y))
        d.text((x + 6, y + th + 4), f"{vid} t={times[c]}s", fill=(255, 255, 255))
sheet.save(WS / "motion-v1" / "verify_7_9_sheet.png")
print("OK", sheet.size)
