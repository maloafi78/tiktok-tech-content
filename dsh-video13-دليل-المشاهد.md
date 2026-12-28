# 🎬 دليل مشاهد فيديو 13 — ليش تجرّب أدوات الذكاء الاصطناعي الصيني؟ 5 أسباب

- **الحالة:** ✅ جاهز — موشن جرافيك + صوت سعودي مدمج • ✅ مُرسل إلى تيك توك كمسودة `ds-013` (2026-12-29 00:06، الحالة `inbox_ready` / `SEND_TO_USER_INBOX`)
- **الفيديو النهائي (على الجهاز):** `motion-v13\deepseek-v13-motion.mp4`
- **المواصفات:** 1080×1920 (9:16) • 30fps • **45.20 ثانية** • H.264 + AAC 48kHz • ≈16.1MB
- **الصوت:** edge-tts — `ar-SA-HamedNeural` — rate `+10%`
- **publish_id (تيك توك):** `v_inbox_file~v2.7724464019582797876`

## 📋 المشاهد

| # | التوقيت في الفيديو | مدة الصوت | النص على الشاشة | نص الصوت |
|---|---|---|---|---|
| 1 | 0.00 – 6.33 | 5.83 ث | ليش الكل يتكلم عن / الذكاء الاصطناعي / الصيني؟ / 5 أسباب | ليش الكل يتكلم عن الذكاء الاصطناعي الصيني؟ خمسة أسباب. |
| 2 | 6.33 – 12.92 | 6.34 ث | 1 / التكلفة / تطبيقات مجانية غالباً / وAPI من سنتات لكل مليون توكن | أولاً: التكلفة. تطبيقات مجانية، وAPI من سنتات. |
| 3 | 12.92 – 19.27 | 6.10 ث | 2 / مفتوحة المصدر / DeepSeek وQwen وGLM / تنزّلها وتشغّلها على جهازك | ثانياً: مفتوحة المصدر. تنزّلها وتشغّلها على جهازك. |
| 4 | 19.27 – 25.81 | 6.29 ث | 3 / سياق طويل / مليون توكن / ملفات وكتب طويلة | ثالثاً: سياق مليون توكن. يقرأ ملفات وكتب طويلة. |
| 5 | 25.81 – 32.97 | 6.91 ث | 4 / تفكير واستدلال / DeepSeek: تفكير افتراضي / وGLM: وضع تفكير أيضاً | رابعاً: التفكير. DeepSeek يشغّله افتراضياً، وGLM كذلك. |
| 6 | 32.97 – 38.86 | 5.64 ث | 5 / سهولة الربط / DeepSeek يدعم صيغ / OpenAI وAnthropic | خامساً: سهولة الربط. يدعم صيغ OpenAI وAnthropic. |
| 7 | 38.86 – 45.20 | 5.59 ث | ابدأ بالمجاني / ثم جرّب API / أي أداة تبي نشرحها؟ / تابعني / @sahaab713 | ابدأ بالمجاني، ثم جرّب API. أي أداة تبي نشرحها؟ |

## ✍️ النصوص الجاهزة للنشر

- **الكابشن:** "5 أسباب تخلّيك تجرّب أدوات الذكاء الاصطناعي الصيني 🚀"
- **الهاشتاقات:** `#deepseek` `#qwen` `#kimi` `#ذكاء_اصطناعي` `#تقنية`

## ✅ حقائق تم التحقق منها (ديسمبر 2026)

- **التكلفة:** تطبيقات مجانية للاستخدام اليومي، وأسعار API تبدأ من سنتات لكل مليون توكن (مثال: Qwen3.7-Flash $0.03 دخل لطلب ≤32K، وDeepSeek Flash $0.15 خارج الذروة، وGLM-4.7-Flash مجاني) — [Alibaba Cloud](https://www.alibabacloud.com/help/en/model-studio/model-pricing) • [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing) • [Z.AI](https://docs.z.ai/guides/overview/pricing)
- **مفتوحة المصدر:** DeepSeek وQwen وGLM لديها نماذج مفتوحة الأوزان يمكن تنزيلها وتشغيلها محلياً.
- **سياق طويل:** DeepSeek (1M)، Kimi K3 (1,048,576)، Doubao-Seed-2.1-pro (1M)، Qwen4-Max (حتى 1M) — المصادر أعلاه + [Volcengine](https://www.volcengine.com/article/2945237)
- **التفكير:** DeepSeek يدعم وضعي التفكير وغير التفكير (التفكير افتراضي)، وGLM لديه Thinking Mode — [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing) • [Z.AI Docs](https://docs.z.ai/guides/capabilities/thinking-mode)
- **سهولة الربط:** DeepSeek يوفر Base URL بصيغة OpenAI وآخر بصيغة Anthropic — [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing)

## 📁 ملفات المشروع

| الملف | الوصف |
|---|---|
| `motion-v13\script.json` | السكربت النصي (7 مشاهد) — مرفوع إلى GitHub |
| `motion-v13\make_audio.py` | توليد الصوت السعودي + `durations.json` |
| `motion-v13\build_v13.py` | بناء steps.json ← motion.ecproj ← رندر ← مزج ← الفيديو النهائي (على الجهاز) |
| `motion-v13\steps.json` / `timeline.json` / `motion.ecproj` | ملفات البناء |
| `motion-v13\voice\scene-01..07.mp3` | مقاطع الصوت السعودي |
| `motion-v13\deepseek-v13-motion.mp4` | الفيديو النهائي (على الجهاز) |
| `motion-v13\verify\sheet.png` | لوح معاينة الإطارات (على الجهاز) |

## 🔁 إعادة البناء والرفع

```powershell
python motion-v13\make_audio.py
python motion-v13\build_v13.py
# الرفع كمسودة: tiktok-daily\tools\upload_daily_draft.py --episode-id ds-013
```
