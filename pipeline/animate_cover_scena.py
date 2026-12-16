#!/usr/bin/env python3
"""Animazione della COPERTINA DI SCENA "PIETRA MILIARE" (slide 1 del
Log #002). Un fotogramma di cinema che respira, non uno spettacolo:

- gli anelli dell'ologramma ruotano lentissimi (tratteggi luminosi in
  "screen" sugli anelli veri della scena, periodi 40-80s);
- la colonna di luce respira: un bagliore morbido la risale ogni 5s;
- il cursore sullo schermo dello stagista lampeggia (periodo 1,2s);
- la tipografia si compone nei primi ~3s (digitazione strip e riga
  GIORNO, comparsa LOG/titolo, CONDIZIONE in chiusura);
- a ~3,2s UN solo impulso di luce scende dall'ologramma verso
  l'angolo in basso a destra (la direzione dello swipe), poi tutto
  si placa nel ciclo calmo.
Luce tatticamente bilanciata: luminanza media di ogni frame
stabilizzata sulla statica (clamp +-5%), nessuno schiarimento
finale, niente zoom. 10s, 24fps, 1080x1350, H.264.
"""
import math
import os
import subprocess
from PIL import Image, ImageChops, ImageDraw, ImageStat

import build_cover_scena as S

BASE_DIR = S.BASE
OUTDIR = os.path.join(BASE_DIR, "..", "log002-animati")
os.makedirs(OUTDIR, exist_ok=True)
W, H = S.W, S.H
FPS, DUR = 24, 10
FRAMES = FPS * DUR
ACCENT = S.ACCENT
HX, HY = S.HOLO_CENTER
CX, CY = S.CURSOR_CENTER

STATIC = Image.open(os.path.join(BASE_DIR, "slide-1.jpg")).convert("RGB")
BASE = S.make_base()

# layer testuali pre-renderizzati
STRIP_FULL = S.STRIP_LEFT_A + " " + S.STRIP_LEFT_B
LOG_LAY = S.log_layer()
TITLE_LAY = S.title_layer()
COND_LAY, _ = S.cond_layer()

_tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
_FSTRIP = S.FM("JetBrainsMono-SemiBold.ttf", 23)
_FGIORNO = S.FM("JetBrainsMono-SemiBold.ttf", 22)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_io(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def mean_gray(img):
    return ImageStat.Stat(img.convert("L")).mean[0]


TARGET = mean_gray(STATIC)


def stabilize(img, target):
    m = mean_gray(img)
    if m <= 0:
        return img
    f = max(0.95, min(1.05, target / m))
    if abs(f - 1.0) < 0.0015:
        return img
    lut = [min(255, int(i * f + 0.5)) for i in range(256)]
    return img.point(lut * 3)


def scale_alpha(layer, a):
    if a >= 255:
        return layer
    layer = layer.copy()
    al = layer.split()[3].point(lambda v: v * a // 255)
    layer.putalpha(al)
    return layer


def comp(img, layer, a=1.0, dx=0, dy=0):
    if a <= 0:
        return img
    if a < 1.0:
        layer = scale_alpha(layer, int(255 * a))
    img.alpha_composite(layer, (dx, dy))
    return img


# ---------------- sprite luminosi (su nero, per lo screen blend) ----------------
def radial_sprite(size, color):
    """Bagliore radiale morbido: bianco al centro -> nero ai bordi,
    colorato con `color`."""
    sp = Image.new("RGB", (size, size), (0, 0, 0))
    d = ImageDraw.Draw(sp)
    steps = 24
    for i in range(steps, 0, -1):
        r = size / 2 * i / steps
        f = (1 - i / steps) ** 1.6
        col = tuple(int(c * f) for c in color)
        d.ellipse([size / 2 - r, size / 2 - r, size / 2 + r, size / 2 + r],
                  fill=col)
    return sp


BLOB = radial_sprite(220, (150, 225, 255))        # respiro della colonna
BLOB_BIG = radial_sprite(280, (140, 215, 250))    # impulso di attenzione


def cursor_sprite():
    """Bagliore del cursore: alone + trattino ciano, su nero."""
    w, h = 150, 100
    sp = Image.new("RGB", (w, h), (0, 0, 0))
    d = ImageDraw.Draw(sp)
    for i in range(16, 0, -1):
        r_x, r_y = 62 * i / 16, 34 * i / 16
        f = (1 - i / 16) ** 2 * 0.55
        col = (0, int(191 * f), int(255 * f))
        d.ellipse([w / 2 - r_x, h / 2 - r_y, w / 2 + r_x, h / 2 + r_y],
                  fill=col)
    d.rounded_rectangle([w / 2 - 19, h / 2 - 6, w / 2 + 19, h / 2 + 6],
                        radius=5, fill=(60, 220, 255))
    return sp


CURSOR_SP = cursor_sprite()


def add_glow(light, sprite, cx, cy, intensity):
    """Somma `sprite` (su nero) al layer luce, centrato in (cx, cy),
    con intensita' 0..1."""
    if intensity <= 0.01:
        return light
    sp = sprite
    if intensity < 0.99:
        lut = [int(i * intensity) for i in range(256)]
        sp = sp.point(lut * 3)
    tmp = Image.new("RGB", (W, H), (0, 0, 0))
    tmp.paste(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
    return ImageChops.add(light, tmp)


# ---------------- anelli tratteggiati rotanti ----------------
RINGS = [
    # (rx, ry, dash_on_deg, dash_off_deg, periodo_s, colore)
    (300, 71, 26, 14, 40.0, (0, 105, 140)),
    (215, 51, 18, 12, -60.0, (0, 90, 122)),
    (355, 84, 34, 18, 80.0, (0, 80, 108)),
]


def draw_rings(d, t):
    for (rx, ry, on, off, period, col) in RINGS:
        phase = 360.0 * t / period
        glow_col = tuple(int(c * 0.42) for c in col)
        for width, c in ((7, glow_col), (2, col)):
            prev = None
            for k in range(181):
                ang = k * 2.0
                a = math.radians(ang)
                pt = (HX + rx * math.cos(a), HY + ry * math.sin(a))
                if ((ang + phase) % (on + off)) < on:
                    if prev is not None:
                        d.line([prev, pt], fill=c, width=width)
                    prev = pt
                else:
                    prev = None


def blink_intensity(t):
    ph = t % 1.2
    if ph < 0.08:
        return ease_io(ph / 0.08)
    if ph < 0.56:
        return 1.0
    if ph < 0.64:
        return 1.0 - ease_io((ph - 0.56) / 0.08)
    return 0.0


def bezier(p0, p1, p2, u):
    v = 1 - u
    return (v * v * p0[0] + 2 * v * u * p1[0] + u * u * p2[0],
            v * v * p0[1] + 2 * v * u * p1[1] + u * u * p2[1])


def render(t):
    # ---- layer luce ----
    light = Image.new("RGB", (W, H), (0, 0, 0))
    dl = ImageDraw.Draw(light)
    draw_rings(dl, t)
    # respiro della colonna: il bagliore risale, ciclo 5s
    c = (t % 5.0) / 5.0
    inten = (math.sin(math.pi * c) ** 1.5) * 0.8
    y_col = 545 + (130 - 545) * ease_io(c)
    light = add_glow(light, BLOB, S.COLUMN_X, y_col, inten)
    # cursore lampeggiante sullo schermo dello stagista
    light = add_glow(light, CURSOR_SP, CX, CY, blink_intensity(t) * 0.9)
    # impulso di attenzione: ologramma -> angolo basso a destra
    if 3.2 <= t <= 4.9:
        p = (t - 3.2) / 1.7
        px, py = bezier((HX, HY), (880, 640), (1006, 1290), p)
        light = add_glow(light, BLOB_BIG, px, py, math.sin(math.pi * p) * 0.75)
    img = ImageChops.screen(BASE, light).convert("RGBA")

    # ---- tipografia ----
    nch = int(len(STRIP_FULL) * clamp(t / 0.95))
    if nch > 0:
        img = comp(img, S.strip_layer(chars=nch))
        d = ImageDraw.Draw(img)
        if t < 1.1 and (t % 0.6) < 0.36:
            shown = STRIP_FULL[:nch]
            cx = S.MARGIN + S.tracked_width(_tmp, shown, _FSTRIP,
                                            tracking=3) + 8
            d.rectangle([cx, S.STRIP_Y + 2, cx + 12, S.STRIP_Y + 22],
                        fill=ACCENT + (255,))
    a_log = ease_io((t - 0.65) / 0.8)
    if a_log > 0:
        img = comp(img, LOG_LAY, a_log, dy=int(10 * (1 - a_log)))
    img = comp(img, TITLE_LAY, ease_io((t - 1.25) / 0.7))
    if t >= 1.75:
        ng = int(clamp((t - 1.75) / 0.032, 0, len(S.GIORNO_LINE)))
        if ng > 0:
            img = comp(img, S.giorno_layer(chars=ng))
            d = ImageDraw.Draw(img)
            if t < 2.6 and (t % 0.6) < 0.36:
                shown = S.GIORNO_LINE[:ng]
                cx = S.MARGIN + S.tracked_width(_tmp, shown, _FGIORNO,
                                                tracking=3) + 8
                d.rectangle([cx, S.GIORNO_Y + 2, cx + 11, S.GIORNO_Y + 20],
                            fill=ACCENT + (255,))
    img = comp(img, COND_LAY, ease_io((t - 2.3) / 0.75))
    return img.convert("RGB")


def animate():
    out = os.path.join(OUTDIR, "slide-1.mp4")
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for f in range(FRAMES):
        frame = stabilize(render(f / FPS), TARGET)
        p.stdin.write(frame.tobytes())
    p.stdin.close()
    p.wait()
    assert p.returncode == 0, "ffmpeg fallito"
    print("slide-1.mp4 creato (COPERTINA DI SCENA)")


if __name__ == "__main__":
    animate()
