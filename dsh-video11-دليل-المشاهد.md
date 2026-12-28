# 🎬 دليل مشاهد فيديو 11 — أدوات الذكاء الاصطناعي الصيني: 6 أدوات لازم تعرفها

- **الحالة:** ✅ جاهز — موشن جرافيك + صوت سعودي مدمج • ✅ مُرسل إلى تيك توك كمسودة `ds-011` (2026-12-29 00:04، الحالة `inbox_ready` / `SEND_TO_USER_INBOX`)
- **الفيديو النهائي (على الجهاز):** `motion-v11\deepseek-v11-motion.mp4`
- **المواصفات:** 1080×1920 (9:16) • 30fps • **40.65 ثانية** • H.264 + AAC 48kHz • ≈15.1MB
- **الصوت:** edge-tts — `ar-SA-HamedNeural` — rate `+10%`
- **الأسلوب البصري:** ألوان قوية (أزرق/ليموني/مرجاني/أسود) + بلوبس + نجوم دوّارة + شرائح ملوّنة + تايبوغرافي كبير + حركات pop/reveal.
- **publish_id (تيك توك):** `v_inbox_file~v2.7724463698094999573`

## 📋 المشاهد

| # | التوقيت في الفيديو | مدة الصوت | النص على الشاشة | نص الصوت |
|---|---|---|---|---|
| 1 | 0.00 – 6.43 | 5.93 ث | أدوات الذكاء / الاصطناعي الصيني / 6 أدوات / لازم تجربها | أدوات الذكاء الاصطناعي الصيني؟ ست أدوات لازم تجربها. |
| 2 | 6.43 – 12.25 | 5.57 ث | DeepSeek / تفكير عميق / برمجة قوية / سياق مليون توكن | DeepSeek: تفكير عميق، وبرمجة، وسياق مليون توكن. |
| 3 | 12.25 – 17.13 | 4.63 ث | Qwen / من علي بابا / قوي بالعربي / نص وصورة وصوت | Qwen: قوي بالعربي، ونص وصورة وصوت. |
| 4 | 17.13 – 21.84 | 4.46 ث | Kimi / من Moonshot / سياق مليون توكن / يقرأ كتباً وملفات طويلة | Kimi: سياق مليون توكن، يقرأ كتباً طويلة. |
| 5 | 21.84 – 27.63 | 5.54 ث | GLM / من Zhipu / كتابة وبرمجة / وإصدارات مجانية | GLM: قوي بالكتابة والبرمجة، وفيه إصدار مجاني. |
| 6 | 27.63 – 34.96 | 7.08 ث | دوباو Doubao / مساعد يومي / سياق مليون توكن / MiniMax / صوت ونص وفيديو | دوباو: مساعد يومي وسياق مليون. وميني ماكس: صوت وفيديو. |
| 7 | 34.96 – 40.65 | 4.94 ث | أي أداة أعجبتك؟ / اكتب بالتعليق / وتابعني للمزيد / تابعني / @sahaab713 | أي أداة أعجبتك؟ اكتب بالتعليق وتابعني. |

## ✍️ النصوص الجاهزة للنشر

- **الكابشن:** "أدوات الذكاء الاصطناعي الصيني: 6 أدوات لازم تجربها 🤖\nDeepSeek وQwen وKimi وGLM ودوباو وMiniMax"
- **الهاشتاقات:** `#deepseek` `#qwen` `#kimi` `#ذكاء_اصطناعي` `#تقنية`

## ✅ حقائق تم التحقق منها (ديسمبر 2026)

- **DeepSeek:** سياق 1M توكن، وضع التفكير مفعّل افتراضياً (thinking default) — [الأسعار والموديلات الرسمية](https://api-docs.deepseek.com/quick_start/pricing)
- **Kimi:** سلسلة K3 بسياق 1,048,576 توكن — [Kimi API Pricing](https://platform.kimi.ai/docs/pricing/chat)
- **Qwen (علي بابا):** نماذج نص/صورة/صوت عبر Model Studio — [Alibaba Cloud Model Studio](https://www.alibabacloud.com/help/en/model-studio/model-pricing)
- **GLM (Zhipu / Z.AI):** إصدارات مجانية مثل GLM-4.7-Flash — [Z.AI Pricing](https://docs.z.ai/guides/overview/pricing)
- **دوباو (ByteDance):** Doubao-Seed-2.1-pro بسياق 1M ومخرج 256K — [Volcengine](https://www.volcengine.com/article/2945237)
- **MiniMax:** نماذج M4 للنص والصوت — [MiniMax Pricing](https://platform.minimaxi.com/docs/pricing/overview)

## 📁 ملفات المشروع

| الملف | الوصف |
|---|---|
| `motion-v11\script.json` | السكربت النصي (7 مشاهد) — مرفوع إلى GitHub |
| `motion-v11\make_audio.py` | توليد الصوت السعودي + `durations.json` |
| `motion-v11\build_v11.py` | بناء steps.json ← motion.ecproj ← رندر ← مزج ← الفيديو النهائي (على الجهاز) |
| `motion-v11\steps.json` / `timeline.json` / `motion.ecproj` | ملفات البناء |
| `motion-v11\voice\scene-01..07.mp3` | مقاطع الصوت السعودي |
| `motion-v11\deepseek-v11-motion.mp4` | الفيديو النهائي (على الجهاز) |
| `motion-v11\verify\sheet.png` | لوح معاينة الإطارات (على الجهاز) |

## 🔁 إعادة البناء

```powershell
python motion-v11\make_audio.py
python motion-v11\build_v11.py
```

- القالب: `motion-v10\build_v10.py` (المبني على `motion-v1\build_multi.py`) — نفس خط EffectCraft + edge-tts + ffmpeg.
- **الرفع إلى تيك توك:** `tiktok-daily\tools\upload_daily_draft.py --episode-id ds-011` (مسودة إلى صندوق المستخدم — بانتظار فتح المستخدم لتيك توك وإضافة الكابشن والنشر).
