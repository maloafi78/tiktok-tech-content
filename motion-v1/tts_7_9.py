# -*- coding: utf-8 -*-
import sys, asyncio, json, subprocess
from pathlib import Path

WS = Path(r"C:\Users\c80_8\Documents\deepseek-harness\default-workspace")
sys.path.insert(0, str(WS / "tiktok-daily" / "libs"))
import edge_tts

VOICE = "ar-SA-HamedNeural"
RATE = "+10%"
FFPROBE = r"C:\Users\c80_8\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffprobe.exe"

# ملاحظة: فيديو 7 له سكربته وصوته وبناؤه المستقل في motion-v7 (make_audio.py + build_v7.py).
SCRIPTS = {
    "motion-v8": [
        "ليش مفتوح المصدر كلمة تتكرر مع DeepSeek؟",
        "مفتوح المصدر يعني أوزان النموذج منشورة، تقدر تنزّلها وتشغّلها على جهازك.",
        "الفوائد: خصوصية أعلى، وما يتوقف عليك في أي وقت، وتقدر تعدّله.",
        "العيب: النسخ الكبيرة تحتاج جهاز قوي.",
        "بس النسخ الصغيرة Distill تشتغل على أجهزة عادية، وبداية ممتازة للتجربة.",
        "تبي دليل تشغيله على جهازك؟ اكتب محلي بالتعليق.",
    ],
    "motion-v9": [
        "تشتغل بدون إنترنت؟ تقدر تشغّل DeepSeek على جهازك.",
        "حمّل برنامج Ollama، واختر نسخة DeepSeek الصغيرة المناسبة لجهازك.",
        "اكتب أمر التشغيل، وهو ينزّل النموذج تلقائياً.",
        "بعدها اشتغل بدون نت، وبياناتك ما تطلع من جهازك.",
        "النسخ الصغيرة أخف وأسرع، والكبيرة تحتاج رام أكثر وكروت أقوى.",
        "تبي التفاصيل خطوة بخطوة؟ تابعني.",
    ],
}


async def synth_all():
    for vid, texts in SCRIPTS.items():
        d = WS / vid
        (d / "voice").mkdir(parents=True, exist_ok=True)
        for i, txt in enumerate(texts, 1):
            mp3 = d / "voice" / f"scene-{i:02d}.mp3"
            if mp3.exists() and mp3.stat().st_size > 1000:
                continue
            com = edge_tts.Communicate(txt, VOICE, rate=RATE)
            await com.save(str(mp3))


asyncio.run(synth_all())

for vid, texts in SCRIPTS.items():
    d = WS / vid
    (d / "script.json").write_text(json.dumps({
        "id": vid, "voice": VOICE, "rate": RATE,
        "scenes": [{"text": t} for t in texts],
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    durs = []
    for i in range(1, len(texts) + 1):
        r = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                            "-of", "default=nw=1:nk=1", str(d / "voice" / f"scene-{i:02d}.mp3")],
                           capture_output=True, text=True)
        durs.append(round(float(r.stdout.strip()), 2))
    (d / "durations.json").write_text(json.dumps(durs), encoding="utf-8")
    print(vid, "durs", durs, "total", round(sum(durs), 2), flush=True)
