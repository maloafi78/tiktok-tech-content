# -*- coding: utf-8 -*-
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_multi as bm
from build_multi import T, Btn, blob, star, BLUE, LEMON, WHITE, DARK, INK, CORAL

V7 = [
    {"bg": BLUE, "blob": blob(LEMON, [520, 520], [820, 360]), "star": star(CORAL, [170, 1590]), "items": [
        T("تكتب كود؟", 100, WHITE, 720, 0.2),
        T("جرّب DeepSeek", 140, LEMON, 900, 0.9, "pop"),
        T("قبل ما تفتح المحرر", 60, WHITE, 1090, 2.1)]},
    {"bg": DARK, "blob": blob(BLUE, [900, 900], [540, 830], 45), "items": [
        T("يكتب دوال كاملة", 108, WHITE, 760, 0.2),
        T("ويشرح كود قديم سطر سطر", 64, WHITE, 940, 1.4)]},
    {"bg": WHITE, "blob": blob(LEMON, [600, 600], [540, 900]), "items": [
        T("يصلح الأخطاء", 120, INK, 780, 0.2, "pop"),
        T("ويترجم من لغة للثانية", 70, INK, 960, 1.5)]},
    {"bg": BLUE, "blob": blob(LEMON, [520, 520], [820, 360]), "items": [
        T("اطلب منه:", 72, WHITE, 640, 0.2),
        T("«اكتب لي دالة»", 100, LEMON, 820, 0.7, "pop"),
        T("ثم اشرحها سطر سطر", 76, WHITE, 1000, 1.5)]},
    {"bg": DARK, "blob": blob(BLUE, [900, 900], [540, 830], 45), "items": [
        T("وبعدها اطلب:", 72, WHITE, 640, 0.2),
        T("اختبر الحل", 110, LEMON, 820, 0.8, "pop"),
        T("واقترح تحسينات", 100, LEMON, 980, 1.5)]},
    {"bg": LEMON, "blob": blob(BLUE, [600, 600], [540, 720]), "items": [
        T("اكتب لغتك المفضلة", 90, WHITE, 680, 0.15),
        T("بالتعليق", 90, WHITE, 800, 0.8),
        T("وأعطيك مثال عليها", 64, INK, 1130, 1.6),
        Btn("تابعني", DARK, WHITE, 540, 1300, 460, 140, 2.4, 68),
        T("@sahaab713", 56, BLUE, 1520, 3.0)]},
]

V8 = [
    {"bg": BLUE, "blob": blob(LEMON, [520, 520], [820, 360]), "star": star(CORAL, [170, 1590]), "items": [
        T("ليش مفتوح المصدر؟", 96, WHITE, 700, 0.2),
        T("كلمة تتكرر مع DeepSeek", 76, LEMON, 900, 0.9, "pop")]},
    {"bg": WHITE, "blob": blob(LEMON, [600, 600], [540, 900]), "items": [
        T("الأوزان منشورة", 120, INK, 760, 0.2, "pop"),
        T("تنزّلها وتشغّلها على جهازك", 66, INK, 960, 1.6)]},
    {"bg": DARK, "blob": blob(BLUE, [900, 900], [540, 830], 45), "items": [
        T("الفوائد:", 76, WHITE, 640, 0.2),
        T("خصوصية أعلى", 108, LEMON, 800, 0.7, "pop"),
        T("ما يتوقف عليك", 96, LEMON, 940, 1.4, "pop"),
        T("وتقدر تعدّله", 96, LEMON, 1080, 2.1, "pop")]},
    {"bg": WHITE, "items": [
        T("العيب:", 80, INK, 720, 0.2),
        T("النسخ الكبيرة", 110, INK, 880, 0.8, "pop"),
        T("تحتاج جهاز قوي", 70, INK, 1040, 1.6)]},
    {"bg": BLUE, "items": [
        T("بس Distill", 120, WHITE, 760, 0.2, "pop"),
        T("تشغّل على أجهزة عادية", 72, LEMON, 950, 1.4),
        T("وبداية ممتازة للتجربة", 64, WHITE, 1080, 2.2)]},
    {"bg": LEMON, "blob": blob(BLUE, [600, 600], [540, 720]), "items": [
        T("تبي دليل التشغيل؟", 88, WHITE, 700, 0.15),
        T("اكتب «محلي» بالتعليق", 64, INK, 1130, 1.3),
        Btn("تابعني", DARK, WHITE, 540, 1300, 460, 140, 1.9, 68),
        T("@sahaab713", 56, BLUE, 1520, 2.5)]},
]

V9 = [
    {"bg": DARK, "blob": blob(BLUE, [900, 900], [540, 830], 45), "star": star(CORAL, [870, 1600]), "items": [
        T("بدون إنترنت؟", 110, WHITE, 700, 0.2, "pop"),
        T("شغّل DeepSeek على جهازك", 80, LEMON, 900, 1.0)]},
    {"bg": BLUE, "blob": blob(LEMON, [520, 520], [820, 360]), "items": [
        T("حمّل Ollama", 120, WHITE, 760, 0.2, "pop"),
        T("واختر نسخة DeepSeek المناسبة", 64, WHITE, 960, 1.5)]},
    {"bg": WHITE, "blob": blob(LEMON, [600, 600], [540, 900]), "items": [
        T("اكتب أمر التشغيل", 120, INK, 780, 0.2, "pop"),
        T("وهو ينزّل النموذج تلقائياً", 66, INK, 960, 1.5)]},
    {"bg": DARK, "blob": blob(BLUE, [900, 900], [540, 830], 45), "items": [
        T("بدون نت", 130, LEMON, 760, 0.2, "pop"),
        T("وبياناتك ما تطلع من جهازك", 70, WHITE, 940, 1.3)]},
    {"bg": BLUE, "items": [
        T("الصغيرة أخف وأسرع", 96, WHITE, 760, 0.2, "pop"),
        T("والكبيرة تحتاج رام وكروت أقوى", 64, LEMON, 940, 1.4)]},
    {"bg": LEMON, "blob": blob(BLUE, [600, 600], [540, 720]), "items": [
        T("تبي التفاصيل؟", 96, WHITE, 700, 0.15),
        T("تابعني خطوة بخطوة", 70, INK, 1130, 1.2),
        Btn("تابعني", DARK, WHITE, 540, 1300, 460, 140, 2.0, 68),
        T("@sahaab713", 56, BLUE, 1520, 2.6)]},
]

# فيديو 7 يُبنى عبر motion-v7/build_v7.py (7 مشاهد) — لا تُدرجه هنا لتجنّب استبداله بنسخة قديمة.
ALL = {"motion-v8": V8, "motion-v9": V9}
pick = sys.argv[1:] or list(ALL)
bm.VIDEOS = {k: ALL[k] for k in pick if k in ALL}
if not bm.VIDEOS:
    raise SystemExit("no matching video: " + ", ".join(pick))
bm.main()
