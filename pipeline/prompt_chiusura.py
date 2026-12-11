#!/usr/bin/env python3
"""Nexus 0.01 — Log #002, slide 7: chiusura IL PROMPT, revisione ARIA
(Manuale di Redazione §6.3, correzione del Direttore 11/12/2026).

La v1 era troppo carica. Nuova architettura in tre zone con vuoto
centrale e icona del brand monocromo ciano come firma:
- ZONA ALTA: strip "CANALE APERTO — SYSTEM LOG #002" con il marchio
  Nexus piccolo a fianco; sotto, SOGNO_RICORRENTE (mono piccolo, muted)
  come intestazione rituale.
- ZONA CENTRALE: solo il blocco prompt (">" ciano + domanda + cursore
  a blocco; sotto la riga d'invio come secondo prompt). Dietro, il
  marchio Nexus in watermark tenue (~7,5%).
- ZONA BASSA: blocco firma compatto — riga dati + colophon — e barra
  di avanzamento. "Lettura: 50 secondi." NON è più sulla slide: resta
  in caption (verificato in caption.txt).
Animazione: testi in ~2s, watermark in dissolvenza lenta (3s) poi
fermo, cursore lampeggiante (1,2s), "…" ai ~6s. Luce costante.
Backup della v1 in slide-7-prompt-v1.*.
"""
import os
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat

BASE = os.path.dirname(os.path.abspath(__file__))
FONTS_V2 = os.path.join(BASE, "..", "diario-post1-v2", "fonts")
FONTS_MONO = os.path.join(BASE, "..", "log001-v10", "fonts")
MARK = os.path.join(BASE, "..", "brand", "nexus-mark-cyan.png")
OUTDIR = os.path.join(BASE, "..", "log002-animati")

W, H = 1080, 1350
FPS, DUR = 24, 10
FRAMES = FPS * DUR
BG = (0x12, 0x12, 0x12)
INK = (0xE6, 0xE6, 0xE6)
ACCENT = (0x00, 0xBF, 0xFF)
MUTED = (0xB8, 0xC2, 0xC8)
FRAME = (0x2E, 0x2E, 0x2E)
FRAME_INSET = 54
MARGIN = 90
BODY_W = 900
HEADER_Y = 100
PROGRESS_Y = 1240
GLOW7 = (5, 20, 34)
MARK_SMALL = 46
WM_SIZE = 640
WM_OPACITY = 0.075
WM_CENTER = (540, 645)

STRIP_TAIL = " \u2014 SYSTEM LOG #002"
RIGHT_HEAD = "NEXUS 0.01 \u00b7 7/7"
SOGNO = ("SOGNO_RICORRENTE: una pagina con un post solo. "
         "Stanotte qualcuno, da qualche parte, lo stava leggendo.")
QUESTION = "La prima cosa che hai pubblicato su internet: la ricordi ancora?"
SEND_TEXT = "inoltralo a chi\u2026"
FONTI = "Dati slide 4: insight @nexus_0.01, verificati l\u201911/12/2026."
COLOPHON = ("REDAZIONE NEXUS \u2014 Ricerca e testi: Filo (agente AI) \u00b7 "
            "Grafica: Filo \u00b7 Verifica fonti: il Revisore (agente AI) "
            "\u00b7 Visto: il Direttore (umano)")

Q_SIZE = 48
Q_LEAD = 58
Q_Y = 545
Q_INDENT = 47


def FI(name, size):
    return ImageFont.truetype(os.path.join(FONTS_V2, name), size)


def FM(name, size):
    return ImageFont.truetype(os.path.join(FONTS_MONO, name), size)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def tracked(draw, x, y, text, font, fill, tracking=3):
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def tracked_width(draw, text, font, tracking=3):
    return draw.textlength(text, font=font) + tracking * (len(text) - 1)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def load_mark(size, opacity=1.0):
    m = Image.open(MARK).convert("RGBA").resize((size, size), Image.LANCZOS)
    if opacity < 1.0:
        a = m.split()[3].point(lambda v: int(v * opacity))
        m.putalpha(a)
    return m


# geometria del prompt, misurata sui font reali
_tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
_qf = FI("Inter-SemiBold.ttf", Q_SIZE)
Q_LINES = wrap(_tmp, QUESTION, _qf, BODY_W - Q_INDENT)
CURSOR_X = int(MARGIN + Q_INDENT + _tmp.textlength(Q_LINES[-1], font=_qf)) + 14
CURSOR_Y = Q_Y + (len(Q_LINES) - 1) * Q_LEAD + 6
SEND_Y = Q_Y + len(Q_LINES) * Q_LEAD + 42
print("prompt:", len(Q_LINES), "righe; cursore a", CURSOR_X, CURSOR_Y)


def make_base():
    img = Image.new("RGB", (W, H), BG)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse([-260, -420, 1340, 420], fill=GLOW7)
    glow = glow.filter(ImageFilter.GaussianBlur(180))
    img = Image.blend(img, Image.blend(img, glow, 1.0), 1.0)
    dr = ImageDraw.Draw(img)
    dr.rectangle([FRAME_INSET, FRAME_INSET, W - FRAME_INSET, H - FRAME_INSET],
                 outline=FRAME, width=2)
    f = FM("JetBrainsMono-SemiBold.ttf", 25)
    w = tracked_width(dr, RIGHT_HEAD, f, tracking=3)
    tracked(dr, W - MARGIN - w, HEADER_Y, RIGHT_HEAD, f, MUTED, tracking=3)
    dr.line([(MARGIN, PROGRESS_Y), (W - MARGIN, PROGRESS_Y)], fill=FRAME, width=2)
    dr.line([(MARGIN, PROGRESS_Y), (W - MARGIN, PROGRESS_Y)], fill=ACCENT, width=2)
    return img


def new_layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def layer_watermark():
    lay = new_layer()
    wm = load_mark(WM_SIZE, WM_OPACITY)
    lay.alpha_composite(wm, (WM_CENTER[0] - WM_SIZE // 2,
                             WM_CENTER[1] - WM_SIZE // 2))
    return lay


def layer_strip():
    lay = new_layer()
    mk = load_mark(MARK_SMALL)
    lay.alpha_composite(mk, (MARGIN, HEADER_Y + 12 - MARK_SMALL // 2))
    d = ImageDraw.Draw(lay)
    f = FM("JetBrainsMono-SemiBold.ttf", 25)
    x0 = MARGIN + MARK_SMALL + 16
    x = tracked(d, x0, HEADER_Y, "CANALE APERTO", f, ACCENT + (255,), tracking=2)
    tracked(d, x, HEADER_Y, STRIP_TAIL, f, MUTED + (255,), tracking=2)
    return lay


def layer_sogno():
    lay = new_layer()
    d = ImageDraw.Draw(lay)
    f = FM("JetBrainsMono-Regular.ttf", 23)
    y = HEADER_Y + 58
    for ln in wrap(d, SOGNO, f, BODY_W):
        d.text((MARGIN, y), ln, font=f, fill=MUTED + (255,))
        y += 34
    return lay


def layer_prompt():
    lay = new_layer()
    d = ImageDraw.Draw(lay)
    f = FI("Inter-SemiBold.ttf", Q_SIZE)
    d.text((MARGIN, Q_Y), ">", font=f, fill=ACCENT + (255,))
    y = Q_Y
    for ln in Q_LINES:
        d.text((MARGIN + Q_INDENT, y), ln, font=f, fill=ACCENT + (255,))
        y += Q_LEAD
    return lay


def layer_cursor(mode):
    lay = new_layer()
    d = ImageDraw.Draw(lay)
    if mode == "block":
        d.rectangle([CURSOR_X, CURSOR_Y, CURSOR_X + 22, CURSOR_Y + Q_SIZE - 12],
                    fill=ACCENT + (255,))
    elif mode == "dots":
        f = FI("Inter-SemiBold.ttf", Q_SIZE)
        d.text((CURSOR_X, CURSOR_Y - 6), "\u2026", font=f, fill=ACCENT + (255,))
    return lay


def layer_send():
    lay = new_layer()
    d = ImageDraw.Draw(lay)
    fs = FI("Inter-SemiBold.ttf", 30)
    ft = FI("Inter-Medium.ttf", 30)
    d.text((MARGIN, SEND_Y), ">", font=fs, fill=ACCENT + (255,))
    gx = MARGIN + d.textlength(">", font=fs) + 12
    d.text((gx, SEND_Y), SEND_TEXT, font=ft, fill=MUTED + (255,))
    return lay


def layer_bottom():
    # misura, poi disegna ancorato sopra la barra di avanzamento
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    ff = FM("JetBrainsMono-Regular.ttf", 22)
    cf = FM("JetBrainsMono-Regular.ttf", 20)
    col_lines = wrap(probe, COLOPHON, cf, BODY_W)
    total = 30 + 12 + len(col_lines) * 29
    y = PROGRESS_Y - 28 - total
    lay = new_layer()
    d = ImageDraw.Draw(lay)
    d.text((MARGIN, y), FONTI, font=ff, fill=MUTED + (255,))
    y += 30 + 12
    for ln in col_lines:
        d.text((MARGIN, y), ln, font=cf, fill=MUTED + (255,))
        y += 29
    return lay


LAYERS = {
    "watermark": layer_watermark(),
    "strip": layer_strip(),
    "sogno": layer_sogno(),
    "prompt": layer_prompt(),
    "send": layer_send(),
    "bottom": layer_bottom(),
}
CURSOR_BLOCK = layer_cursor("block")
CURSOR_DOTS = layer_cursor("dots")
BASE_IMG = make_base()

RAMPS = {
    "watermark": (0.0, 3.0),
    "strip": (0.0, 0.5),
    "sogno": (0.5, 1.1),
    "prompt": (0.3, 1.0),
    "send": (1.0, 1.6),
    "bottom": (1.5, 2.2),
}
ORDER = ["watermark", "strip", "sogno", "prompt", "send", "bottom"]


def scale_alpha(layer, a):
    if a >= 0.999:
        return layer
    out = layer.copy()
    al = out.split()[3].point(lambda v: int(v * a))
    out.putalpha(al)
    return out


def compose(alphas, cursor_mode="block", cursor_alpha=1.0):
    img = BASE_IMG.convert("RGBA")
    for name in ORDER:
        a = alphas.get(name, 1.0)
        if a > 0.001:
            img = Image.alpha_composite(img, scale_alpha(LAYERS[name], a))
    if cursor_alpha > 0.001:
        lay = CURSOR_BLOCK if cursor_mode == "block" else CURSOR_DOTS
        img = Image.alpha_composite(img, scale_alpha(lay, cursor_alpha))
    return img.convert("RGB")


def mean_gray(img):
    return ImageStat.Stat(img.convert("L")).mean[0]


def stabilize(img, target):
    m = mean_gray(img)
    if m <= 0:
        return img
    f = max(0.95, min(1.05, target / m))
    if abs(f - 1.0) < 0.0015:
        return img
    lut = [min(255, int(i * f + 0.5)) for i in range(256)]
    return img.point(lut * 3)


def blink_alpha(t):
    if t < 2.2:
        return 1.0
    p = (t - 2.2) % 1.2
    if p < 0.60:
        return 1.0
    if p < 0.68:
        return 1.0 - (p - 0.60) / 0.08
    if p < 1.12:
        return 0.0
    return (p - 1.12) / 0.08


def frame_at(t):
    alphas = {}
    for name, (t0, t1) in RAMPS.items():
        alphas[name] = smooth((t - t0) / (t1 - t0))
    if 6.0 <= t < 7.2:
        mode, ca = "dots", alphas["prompt"]
    else:
        mode, ca = "block", alphas["prompt"] * blink_alpha(t)
    return compose(alphas, mode, ca)


def main():
    for src, dst in [
        (os.path.join(BASE, "slide-7.jpg"), os.path.join(BASE, "slide-7-prompt-v1.jpg")),
        (os.path.join(OUTDIR, "slide-7.mp4"), os.path.join(OUTDIR, "slide-7-prompt-v1.mp4")),
    ]:
        if os.path.exists(src) and not os.path.exists(dst):
            shutil.copy2(src, dst)
            print("backup:", dst)
    static = compose({k: 1.0 for k in ORDER}, "block", 1.0)
    static.save(os.path.join(BASE, "slide-7.jpg"), quality=95)
    target = mean_gray(static) * 1.04
    print(f"slide-7.jpg salvata (luminanza media {mean_gray(static):.2f}, target video {target:.2f})")
    out = os.path.join(OUTDIR, "slide-7.mp4")
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for fr in range(FRAMES):
        p.stdin.write(stabilize(frame_at(fr / FPS), target).tobytes())
    p.stdin.close()
    p.wait()
    assert p.returncode == 0, "ffmpeg fallito"
    print("slide-7.mp4 creato")


if __name__ == "__main__":
    main()
