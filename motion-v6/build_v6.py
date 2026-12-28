# -*- coding: utf-8 -*-
"""Build motion-graphics video 6 (EffectCraft CLI + edge-tts Saudi voice).

Template: motion-v1/build_multi.py — adapted for video 6 "متى تستخدم DeepThink؟"
Pipeline: durations.json -> steps.json -> motion.ecproj -> video_silent.mp4 -> audio.wav -> deepseek-v6-motion.mp4
"""
import sys, json, subprocess, wave
from pathlib import Path

WS = Path(r"C:\Users\c80_8\Documents\deepseek-harness\default-workspace")
sys.path.insert(0, str(WS / "camera-telegram" / ".packages" / "Lib" / "site-packages"))
import numpy as np

CLI = WS / ".tools" / "effectcraft" / "effectcraft-0.27.0-windows-x64-portable" / "effectcraft-cli.exe"
FF = r"C:\Users\c80_8\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
SR = 48000

BLUE = "#3B49F5"; LEMON = "#D9F24B"; WHITE = "#F7F7F2"; DARK = "#0B0B12"; INK = "#111118"; CORAL = "#FF7A45"


def T(text, size, fill, y, at, anim="reveal", x=540):
    return {"kind": "text", "text": text, "size": size, "fill": fill, "y": y, "at": at, "anim": anim, "x": x}


def Btn(text, fill, textfill, x, y, w, h, at, fsize=72, anim="pop"):
    return {"kind": "btn", "text": text, "fill": fill, "textfill": textfill, "x": x, "y": y, "w": w, "h": h,
            "at": at, "fsize": fsize, "anim": anim}


def Bar(fill, y, at, w=200, h=18, x=540):
    return {"kind": "bar", "fill": fill, "x": x, "y": y, "w": w, "h": h, "at": at}


def blob(color, size, pos, opacity=None):
    d = {"color": color, "size": size, "pos": pos}
    if opacity is not None:
        d["opacity"] = opacity
    return d


def star(color, pos, size=(280, 280)):
    return {"color": color, "pos": pos, "size": list(size)}


V6 = [
    # 1 — الخطاف
    {"bg": BLUE, "blob": blob(LEMON, [480, 480], [870, 270]),
     "star": star(CORAL, [150, 1590]),
     "star2": star(WHITE, [120, 300], [170, 170]),
     "items": [
         T("تستخدم DeepThink", 96, WHITE, 640, 0.15),
         T("غلط؟", 210, LEMON, 850, 1.5, "pop"),
         T("تعرف متى يشتغل أحسن؟", 78, WHITE, 1130, 2.8)]},
    # 2 — مو لازم لكل سؤال
    {"bg": DARK, "blob": blob(BLUE, [900, 900], [540, 860], 45),
     "star": star(CORAL, [880, 1600]),
     "items": [
         T("DeepThink", 170, LEMON, 700, 0.15, "pop"),
         T("مو لازم", 120, WHITE, 930, 0.9),
         T("لكل سؤال", 120, WHITE, 1080, 1.5)]},
    # 3 — فعّله في: الرياضيات / تحليل البيانات / كتابة الكود
    {"bg": WHITE, "blob": blob(LEMON, [620, 620], [540, 980]),
     "star": star(CORAL, [920, 1560], [220, 220]),
     "items": [
         T("استخدمه في:", 100, INK, 500, 0.15),
         Bar(BLUE, 610, 0.5),
         Btn("المسائل الرياضية", BLUE, WHITE, 540, 780, 800, 150, 0.8, 72),
         Btn("تحليل البيانات", DARK, LEMON, 540, 980, 720, 150, 2.2, 72),
         Btn("كتابة الكود", BLUE, WHITE, 540, 1180, 620, 150, 3.8, 72)]},
    # 4 — وأيضاً: حل المشاكل المنطقية / التخطيط
    {"bg": BLUE, "blob": blob(LEMON, [520, 520], [230, 1520]),
     "star": star(CORAL, [880, 420], [220, 220]),
     "star2": star(WHITE, [900, 1560], [150, 150]),
     "items": [
         T("وأيضاً:", 110, WHITE, 560, 0.15),
         Bar(LEMON, 670, 0.5, 180, 18),
         Btn("حل المشاكل المنطقية", DARK, LEMON, 540, 860, 880, 160, 0.9, 74),
         Btn("التخطيط", LEMON, DARK, 540, 1080, 640, 160, 2.3, 78)]},
    # 5 — اتركه مقفول في: الترجمة / الكتابة السريعة / الأسئلة البسيطة
    {"bg": CORAL, "blob": blob(LEMON, [640, 640], [540, 1020]),
     "star": star(WHITE, [900, 300], [180, 180]),
     "star2": star(DARK, [130, 1600], [150, 150]),
     "items": [
         T("اتركه مقفول في:", 96, DARK, 560, 0.15),
         Bar(DARK, 670, 0.5, 180, 18),
         Btn("الترجمة", DARK, LEMON, 540, 820, 560, 150, 0.8, 76),
         Btn("الكتابة السريعة", DARK, WHITE, 540, 1020, 760, 150, 2.3, 74),
         Btn("الأسئلة البسيطة", DARK, LEMON, 540, 1220, 760, 150, 3.7, 74)]},
    # 6 — القاعدة
    {"bg": DARK, "blob": blob(BLUE, [900, 900], [540, 960], 45),
     "star": star(LEMON, [880, 1640], [200, 200]),
     "items": [
         T("القاعدة", 96, WHITE, 520, 0.15),
         T("تفكير؟", 140, LEMON, 720, 2.1, "pop"),
         Btn("فعّله", LEMON, DARK, 540, 900, 460, 150, 3.0, 92),
         T("سرعة؟", 140, CORAL, 1130, 4.7, "pop"),
         Btn("اتركه", WHITE, DARK, 540, 1310, 460, 150, 5.5, 92)]},
    # 7 — الختام
    {"bg": LEMON, "blob": blob(BLUE, [620, 620], [540, 720]),
     "star": star(CORAL, [900, 1700], [240, 240]),
     "items": [
         T("متى تستخدمه", 96, WHITE, 650, 0.2),
         T("أنت؟", 160, LEMON, 830, 0.8, "pop"),
         T("اكتب بالتعليق", 72, INK, 1150, 1.9),
         Btn("تابعني", DARK, WHITE, 540, 1330, 460, 140, 3.0, 68),
         T("@sahaab713", 56, BLUE, 1540, 3.8)]},
]

VIDEOS = {"motion-v6": V6}


def timeline(durs):
    A = []
    t = 0.40
    for d in durs:
        A.append(round(t, 2))
        t += d + 0.25
    total = round(A[-1] + durs[-1] + 0.60, 2)
    B = [0.0] + [round(A[i] - 0.15, 2) for i in range(1, len(durs))] + [total]
    return A, B, total


def build_steps(scenes, A, B, total):
    steps = []
    POS = {}

    def add(cmd, **p):
        steps.append({"command": cmd, "params": p})

    def text(name, txt, x, y, size, fill):
        add("layer.newText", text=txt, name=name, position=[x, y], size=size, fill=fill,
            font="Segoe UI", style="Bold")
        POS[name] = [x, y]

    def kf(layer, path, ks, interp="autoBezier"):
        for (tt, v) in ks:
            add("prop.addKey", layer=layer, path=path, time=round(tt, 3), timeBase="comp", value=v)
        if interp:
            add("keys.interpolation", interpolation=interp, timeBase="comp",
                keys=[{"layer": layer, "path": path, "time": round(tt, 3)} for (tt, _) in ks])

    def clip(name, t0, t1):
        add("layer.timing", layer=name, **{"in": round(t0, 2), "out": round(t1, 2)})

    def deco(prefix, i, st, s0, s1, off):
        if not st:
            return
        nm = f"{prefix}{i}"
        size = st.get("size", [280, 280])
        add("layer.newShape", kind="star", name=nm, size=size, fill=st["color"], position=st["pos"])
        POS[nm] = st["pos"]
        kf(nm, "transform/scale", [(s0 + off, [0, 0]), (s0 + off + 0.4, [112, 112]), (s0 + off + 0.6, [100, 100])])
        kf(nm, "transform/opacity", [(s0 + off, 0), (s0 + off + 0.15, 100)])
        kf(nm, "transform/rotation", [(s0, 0), (s1, 140)], interp="linear")
        clip(nm, s0, s1)

    add("comp.new", name="Main", width=1080, height=1920, frameRate=30, duration=total, background=DARK)

    for i, sc in enumerate(scenes):
        s0, s1 = B[i], B[i + 1]
        base = A[i]

        bg = f"bg{i}"
        add("layer.newSolid", name=bg, color=sc["bg"], width=1080, height=1920)
        add("prop.set", layer=bg, path="transform/position", value=[540, 960])
        POS[bg] = [540, 960]
        clip(bg, s0, s1)

        bl = sc.get("blob")
        if bl:
            nm = f"blob{i}"
            add("layer.newShape", kind="ellipse", name=nm, size=bl["size"], fill=bl["color"],
                position=bl["pos"], **({"fillOpacity": bl["opacity"]} if "opacity" in bl else {}))
            POS[nm] = bl["pos"]
            kf(nm, "transform/scale", [(s0 + 0.05, [0, 0]), (s0 + 0.60, [112, 112]), (s0 + 0.78, [100, 100])])
            kf(nm, "transform/opacity", [(s0 + 0.05, 0), (s0 + 0.20, 100)])
            kf(nm, "transform/position", [(s0 + 0.05, bl["pos"]), (s1, [bl["pos"][0], bl["pos"][1] - 20])])
            clip(nm, s0, s1)

        deco("star", i, sc.get("star"), s0, s1, 0.2)
        deco("star2", i, sc.get("star2"), s0, s1, 0.45)

        for j, it in enumerate(sc.get("items", [])):
            at = base + it["at"]
            kind = it["kind"]
            if kind == "text":
                nm = f"t{i}_{j}"
                text(nm, it["text"], it["x"], it["y"], it["size"], it["fill"])
                clip(nm, s0, s1)
                x, y = it["x"], it["y"]
                if it["anim"] == "pop":
                    kf(nm, "transform/opacity", [(at, 0), (at + 0.12, 100)])
                    kf(nm, "transform/scale", [(at, [55, 55]), (at + 0.20, [112, 112]), (at + 0.42, [100, 100])])
                elif it["anim"] == "slidein":
                    kf(nm, "transform/opacity", [(at, 0), (at + 0.23, 100)])
                    kf(nm, "transform/position", [(at, [x + 600, y]), (at + 0.50, [x, y])])
                else:  # reveal
                    kf(nm, "transform/opacity", [(at, 0), (at + 0.34, 100)])
                    kf(nm, "transform/position", [(at, [x, y + 60]), (at + 0.45, [x, y])])
                    kf(nm, "transform/scale", [(at, [88, 88]), (at + 0.45, [100, 100])])
            elif kind == "btn":  # coloured chip / CTA button
                nm = f"btn{i}_{j}"
                add("layer.newShape", kind="rounded", name=nm, size=[it["w"], it["h"]],
                    fill=it["fill"], position=[it["x"], it["y"]])
                POS[nm] = [it["x"], it["y"]]
                kf(nm, "transform/scale", [(at, [0, 0]), (at + 0.4, [112, 112]), (at + 0.58, [100, 100])])
                kf(nm, "transform/opacity", [(at, 0), (at + 0.15, 100)])
                clip(nm, s0, s1)
                tn = f"btnt{i}_{j}"
                text(tn, it["text"], it["x"], it["y"], it["fsize"], it["textfill"])
                kf(tn, "transform/opacity", [(at + 0.10, 0), (at + 0.34, 100)])
                clip(tn, s0, s1)
            elif kind == "bar":  # accent underline
                nm = f"bar{i}_{j}"
                add("layer.newShape", kind="rounded", name=nm, size=[it["w"], it["h"]],
                    fill=it["fill"], position=[it["x"], it["y"]])
                POS[nm] = [it["x"], it["y"]]
                kf(nm, "transform/opacity", [(at, 0), (at + 0.15, 100)])
                kf(nm, "transform/scale", [(at, [0, 100]), (at + 0.4, [110, 100]), (at + 0.55, [100, 100])])
                clip(nm, s0, s1)

    return steps


def main():
    for vid, scenes in VIDEOS.items():
        d = WS / vid
        durs = json.loads((d / "durations.json").read_text(encoding="utf-8"))
        assert len(scenes) == len(durs), (len(scenes), len(durs))
        for i, sc in enumerate(scenes):
            for it in sc.get("items", []):
                if it["kind"] in ("text", "btn") and it["at"] > durs[i] - 0.5:
                    print("WARN timing late", vid, "scene", i + 1, it.get("text"), it["at"], "dur", durs[i])
        A, B, total = timeline(durs)
        steps = build_steps(scenes, A, B, total)
        (d / "steps.json").write_text(json.dumps(steps, ensure_ascii=False), encoding="utf-8")
        (d / "timeline.json").write_text(json.dumps({"A": A, "B": B, "total": total, "durs": durs}), encoding="utf-8")
        print(vid, "steps", len(steps), "total", total)
        print("A", A); print("B", B)

        proj = d / "motion.ecproj"
        r = subprocess.run([str(CLI), "run", "--commands", str(d / "steps.json"), "--empty", "--save-as", str(proj), "--json"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print("BUILD_ERR", vid, r.returncode, r.stdout[-1500:], r.stderr[-1500:]); return
        print("built project", round(proj.stat().st_size / 1e6, 2), "MB", flush=True)

        silent = d / "video_silent.mp4"
        r = subprocess.run([str(CLI), "render", str(proj), "--comp", "Main", "--out", str(silent), "--fps", "30", "--audio", "off"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print("RENDER_ERR", vid, r.returncode, r.stdout[-1500:], r.stderr[-1500:]); return
        print(vid, "rendered", round(silent.stat().st_size / 1e6, 2), "MB", flush=True)

        # audio mix
        n = int(total * SR)
        mix = np.zeros(n, dtype=np.float32)
        for i, a in enumerate(A):
            rr = subprocess.run([FF, "-v", "error", "-i", str(d / "voice" / f"scene-{i+1:02d}.mp3"),
                                 "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True)
            pcm = np.frombuffer(rr.stdout, dtype="<f4").astype(np.float32).copy()
            s = int(a * SR); e = min(n, s + len(pcm))
            mix[s:e] += pcm[: e - s]
        pk = float(np.max(np.abs(mix)))
        if pk > 0:
            mix *= 0.89 / pk
        stereo = np.stack([mix, mix], axis=1).reshape(-1)
        with wave.open(str(d / "audio.wav"), "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(stereo, -1, 1) * 32767).astype("<i2").tobytes())

        final = d / f"deepseek-{vid.split('-')[1]}-motion.mp4"
        rr = subprocess.run([FF, "-y", "-hide_banner", "-loglevel", "error", "-i", str(silent), "-i", str(d / "audio.wav"),
                             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                             "-movflags", "+faststart", str(final)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(vid, "FINAL", final.name, rr.returncode, round(final.stat().st_size / 1e6, 2), "MB", rr.stderr[-500:], flush=True)


if __name__ == "__main__":
    main()
