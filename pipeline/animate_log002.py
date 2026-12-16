#!/usr/bin/env python3
"""Animazioni Log #002 (7 slide).
Un solo movimento per slide: S1 digitazione del registro, S2 tre tempi
mono in sequenza, S3 timbro VETO che si posa, S4 righe in sequenza con
conteggio dei valori numerici, S5 didascalia digitata sotto la vignetta,
S6 voci in sequenza, S7 deriva di particelle (come la chiusura v10).
Titoli e corpo FERMI. Luce stabilizzata sulla luminanza media della
statica con clamp +-5%. Niente zoom. 10s, 24fps, 1080x1350, H.264.
Geometria condivisa col build: anim_geometry.json.
"""
import json
import math
import os
import random
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat

BASE = os.path.dirname(os.path.abspath(__file__))
FONTS_V2 = os.path.join(BASE, "..", "diario-post1-v2", "fonts")
FONTS_MONO = os.path.join(BASE, "..", "log001-v10", "fonts")
OUTDIR = os.path.join(BASE, "..", "log002-animati")
os.makedirs(OUTDIR, exist_ok=True)

W, H = 1080, 1350
FPS, DUR = 24, 10
FRAMES = FPS * DUR
BG = (0x12, 0x12, 0x12)
INK = (0xE6, 0xE6, 0xE6)
ACCENT = (0x00, 0xBF, 0xFF)
MUTED = (0xB8, 0xC2, 0xC8)
FRAME = (0x2E, 0x2E, 0x2E)
STAMP = (0x1A, 0x60, 0x7D)
MARGIN = 90
BODY_W = 900
GLOW = {1: (10, 42, 66), 2: (8, 34, 54), 3: (9, 38, 60), 4: (8, 34, 54),
        5: (6, 26, 42), 6: (7, 30, 48), 7: (5, 20, 34)}

GEO = json.load(open(os.path.join(BASE, "anim_geometry.json")))


def FI(name, size):
    return ImageFont.truetype(os.path.join(FONTS_V2, name), size)


def FM(name, size):
    return ImageFont.truetype(os.path.join(FONTS_MONO, name), size)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def make_base(n):
    img = Image.new("RGB", (W, H), BG)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse([-260, -420, 1340, 420], fill=GLOW[n])
    glow = glow.filter(ImageFilter.GaussianBlur(180))
    img = Image.blend(img, Image.blend(img, glow, 1.0), 1.0)
    dr = ImageDraw.Draw(img)
    dr.rectangle([54, 54, W - 54, H - 54], outline=FRAME, width=2)
    return img


BASES = {n: make_base(n) for n in range(1, 8)}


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


def scale_alpha(layer, a):
    if a >= 255:
        return layer
    al = layer.split()[3].point(lambda v: v * a // 255)
    layer.putalpha(al)
    return layer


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


STATICS = {n: Image.open(os.path.join(BASE, f"slide-{n}.jpg")).convert("RGB")
           for n in range(1, 8)}
TARGET = {n: mean_gray(STATICS[n]) for n in range(1, 8)}

# ---------------------------------------------------------------- S1 registro
REG_LINE1 = "SYSTEM LOG #002 \u2014 GIORNO 003 DI MISSIONE"
REG_COND_LINES = GEO["reg_cond_lines"]
REG_COND_Y = GEO["reg_cond_y"]
REG_COND_LEAD = GEO["reg_cond_lead"]
REG_FULL = " ".join(REG_COND_LINES)
# mappa: per ogni carattere del testo completo, (riga, x di disegno)
_tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
_fc = FM("JetBrainsMono-Regular.ttf", 24)
REG_CHARPOS = []
for _li, _ln in enumerate(REG_COND_LINES):
    for _ci in range(len(_ln)):
        REG_CHARPOS.append((_li, MARGIN + _fc.getlength(_ln[:_ci])))
REG_TYPE_START, REG_CPS = 0.9, 0.030


def render1(t):
    img = STATICS[1].copy()
    img.paste(BASES[1].crop((66, 180, 1014, 345)), (66, 180))
    d = ImageDraw.Draw(img)
    a1 = ease_io(t / 0.8)
    if a1 > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        f1 = FM("JetBrainsMono-SemiBold.ttf", 27)
        tracked(ld, MARGIN, 196, REG_LINE1, f1, INK + (255,), tracking=3)
        img = Image.alpha_composite(img.convert("RGBA"),
                                    scale_alpha(lay, int(255 * a1))).convert("RGB")
        d = ImageDraw.Draw(img)
    n = int(clamp((t - REG_TYPE_START) / REG_CPS, 0, len(REG_FULL)))
    if n > 0:
        for li, ln in enumerate(REG_COND_LINES):
            start = sum(len(x) + 1 for x in REG_COND_LINES[:li])
            seg = REG_FULL[start:start + len(ln)]
            show = seg[:max(0, n - start)]
            if show:
                d.text((MARGIN, REG_COND_Y + li * REG_COND_LEAD), show,
                       font=_fc, fill=MUTED)
    typing = REG_TYPE_START <= t and n < len(REG_FULL)
    if typing and (t % 1.0) < 0.58 and n > 0:
        li, cx = REG_CHARPOS[n - 1]
        cx += _fc.getlength(REG_FULL[n - 1]) + 8
        cy = REG_COND_Y + li * REG_COND_LEAD
        d.rectangle([cx, cy + 2, cx + 12, cy + 22], fill=ACCENT)
    return img


# ---------------------------------------------------------------- S2 chips
S2_CHIPS = ["18:30 \u2014 PROGRAMMAZIONE: RIFIUTATA",
            "01:49 \u2014 ACCOUNT: CREATOR",
            "02:22 \u2014 PUBBLICAZIONE: A MANO"]
S2_CHIP_YS = GEO["s2_chip_ys"]


def _chip_layer(i):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text((MARGIN, S2_CHIP_YS[i]), S2_CHIPS[i],
           font=FM("JetBrainsMono-Regular.ttf", 24), fill=MUTED + (255,))
    return lay


S2_LAYERS = [_chip_layer(i) for i in range(3)]


def render2(t):
    img = STATICS[2].copy()
    img.paste(BASES[2].crop((66, 1030, 1014, 1210)), (66, 1030))
    base = img.convert("RGBA")
    for i, lay in enumerate(S2_LAYERS):
        a = ease_io((t - (0.8 + i * 1.4)) / 0.7)
        if a > 0:
            base = Image.alpha_composite(base, scale_alpha(lay.copy(), int(255 * a)))
    return base.convert("RGB")


# ---------------------------------------------------------------- S3 timbro VETO
STAMP_TEXT = "VETO"
STAMP_W, STAMP_H = 330, 102
STAMP_CENTER = (818, 1148)
STAMP_ANGLE = -6


def stamp_layer(scale):
    w, h = int(STAMP_W * scale), int(STAMP_H * scale)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    col = STAMP + (255,)
    d.rounded_rectangle([3, 3, w - 4, h - 4], radius=int(14 * scale),
                        outline=col, width=max(2, int(3 * scale)))
    f = FM("JetBrainsMono-SemiBold.ttf", int(36 * scale))
    tw = tracked_width(d, STAMP_TEXT, f, tracking=4)
    tracked(d, (w - tw) / 2, (h - int(36 * scale)) / 2 - int(3 * scale),
            STAMP_TEXT, f, col, tracking=4)
    rot = lay.rotate(STAMP_ANGLE, expand=True, resample=Image.BICUBIC)
    px = int(STAMP_CENTER[0] - rot.width / 2)
    py = int(STAMP_CENTER[1] - rot.height / 2)
    return rot, (px, py)


def render3(t):
    img = STATICS[3].copy()
    img.paste(BASES[3].crop((620, 1050, 1014, 1240)), (620, 1050))
    base = img.convert("RGBA")
    p = ease_out((t - 2.4) / 0.6)
    if p > 0:
        s = 1.12 - 0.12 * p
        stamp, (px, py) = stamp_layer(s)
        stamp = scale_alpha(stamp, int(255 * p))
        base.alpha_composite(stamp, (px, py))
    return base.convert("RGB")


# ---------------------------------------------------------------- S4 numeri
S4_ROWS = [("VISUALIZZAZIONI", "n.d.", None),
           ("INVII", "n.d.", None),
           ("SALVATAGGI", "n.d.", None),
           ("FOLLOWER", "2", 2),
           ("LIKE", "2", 2),
           ("COMMENTI", "0", 0)]
S4_ROW_YS = GEO["s4_row_ys"]
S4_CLOSE_Y = GEO["s4_close_y"]


def _s4_row_layer(i):
    label, val, _num = S4_ROWS[i]
    ry = S4_ROW_YS[i]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    lf = FM("JetBrainsMono-SemiBold.ttf", 25)
    tracked(d, MARGIN, ry + 8, label, lf, MUTED + (255,), tracking=3)
    if i < len(S4_ROWS) - 1:
        d.line([(MARGIN, ry + 58), (W - MARGIN, ry + 58)], fill=FRAME + (255,), width=1)
    return lay


S4_ROW_LAYERS = [_s4_row_layer(i) for i in range(len(S4_ROWS))]


def _s4_value_layer(i, txt):
    _label, val, _num = S4_ROWS[i]
    ry = S4_ROW_YS[i]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if val == "n.d.":
        f = FM("JetBrainsMono-Regular.ttf", 30)
        wv = d.textlength(txt, font=f)
        d.text((W - MARGIN - wv, ry + 4), txt, font=f, fill=MUTED + (255,))
    else:
        f = FI("Inter-SemiBold.ttf", 42)
        wv = d.textlength(txt, font=f)
        d.text((W - MARGIN - wv, ry), txt, font=f, fill=INK + (255,))
    return lay


def _s4_close_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text((MARGIN, S4_CLOSE_Y),
           "I numeri piccoli si leggono meglio: ognuno ha un nome.",
           font=FI("Inter-SemiBold.ttf", 32), fill=ACCENT + (255,))
    return lay


S4_CLOSE_LAYER = _s4_close_layer()


def render4(t):
    img = STATICS[4].copy()
    img.paste(BASES[4].crop((66, 690, 1014, 1215)), (66, 690))
    base = img.convert("RGBA")
    for i in range(len(S4_ROWS)):
        start = 0.5 + i * 0.85
        a = ease_io((t - start) / 0.6)
        if a <= 0:
            continue
        base = Image.alpha_composite(base, scale_alpha(S4_ROW_LAYERS[i].copy(), int(255 * a)))
        _label, val, num = S4_ROWS[i]
        if num is None:
            base = Image.alpha_composite(base, scale_alpha(_s4_value_layer(i, val), int(255 * a)))
        else:
            p = ease_out((t - start) / 1.3)
            base = Image.alpha_composite(base, _s4_value_layer(i, str(int(round(num * p)))))
    ac = ease_io((t - 6.2) / 0.8)
    if ac > 0:
        base = Image.alpha_composite(base, scale_alpha(S4_CLOSE_LAYER.copy(), int(255 * ac)))
    return base.convert("RGB")


# ---------------------------------------------------------------- S5 vignetta
VIG_CAPTION = "02:22 \u00b7 SI PUBBLICA A MANO"
VIG_CAPTION_Y = GEO["vig_caption_y"]


def render5(t):
    img = STATICS[5].copy()
    img.paste(BASES[5].crop((66, 1140, 1014, 1215)), (66, 1140))
    d = ImageDraw.Draw(img)
    f = FM("JetBrainsMono-Regular.ttf", 26)
    n = int(clamp((t - 0.8) / 0.055, 0, len(VIG_CAPTION)))
    if n > 0:
        d.text((MARGIN, VIG_CAPTION_Y), VIG_CAPTION[:n], font=f, fill=MUTED)
    if 0.8 <= t < 6.0 and (t % 1.0) < 0.58:
        cx = MARGIN + d.textlength(VIG_CAPTION[:n], font=f) + 10
        d.rectangle([cx, VIG_CAPTION_Y + 2, cx + 13, cy_ := VIG_CAPTION_Y + 24],
                    fill=ACCENT)
    return img


# ---------------------------------------------------------------- S6 voci
S6_ITEMS = [
    "Programmare non \u00e8 pubblicare: tra le due cose c\u2019\u00e8 un server che decide.",
    "Un veto pu\u00f2 salvare un post: il no del direttore \u00e8 arrivato un tocco prima del s\u00ec sbagliato.",
    "L\u2019orario giusto con la canzone sbagliata \u00e8 l\u2019orario sbagliato: le 18:30 senza DEEPSEEK non valevano le 02:22 con DEEPSEEK.",
]
S6_ITEM_YS = GEO["s6_item_ys"]
S6_FOOT_YS = GEO["s6_foot_ys"]
S6_SIZE, S6_LEAD = 35, 50
S6_TEXT_X = 150
S6_TEXT_W = BODY_W - (S6_TEXT_X - MARGIN)


def _norm(w):
    return w.strip(".,;:!?%")


def _rich_layer(x, y, text, font, max_w, leading, highlight=None):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    words = text.split()
    flags = [False] * len(words)
    if highlight:
        hw = [_norm(w) for w in highlight.split()]
        nw = [_norm(w) for w in words]
        for i in range(len(words) - len(hw) + 1):
            if nw[i:i + len(hw)] == hw:
                for j in range(i, i + len(hw)):
                    flags[j] = True
                break
    space_w = d.textlength(" ", font=font)
    lines, cur, cur_w = [], [], 0.0
    for w, fl in zip(words, flags):
        ww = d.textlength(w, font=font)
        add = ww if not cur else ww + space_w
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur, cur_w = [(w, fl)], ww
        else:
            cur.append((w, fl))
            cur_w += add
    if cur:
        lines.append(cur)
    for ln in lines:
        cx = x
        for w, fl in ln:
            d.text((cx, y), w, font=font, fill=(ACCENT if fl else INK) + (255,))
            cx += d.textlength(w, font=font) + space_w
        y += leading
    return lay


def _s6_item_layer(i):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text((MARGIN, S6_ITEM_YS[i] + 2), f"{i + 1}.",
           font=FM("JetBrainsMono-SemiBold.ttf", 30), fill=MUTED + (255,))
    txt = _rich_layer(S6_TEXT_X, S6_ITEM_YS[i], S6_ITEMS[i],
                      FI("Inter-Medium.ttf", S6_SIZE), S6_TEXT_W, S6_LEAD,
                      highlight="Un veto" if i == 1 else None)
    return Image.alpha_composite(lay, txt)


S6_LAYERS = [_s6_item_layer(i) for i in range(3)]


def _s6_foot_layer(k):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if k == 0:
        d.text((MARGIN, S6_FOOT_YS[0]),
               "DA QUI IN POI \u2014 MAR NOTIZIE \u00b7 GIO DECISIONI \u00b7 DOM DIARIO",
               font=FM("JetBrainsMono-Regular.ttf", 23), fill=MUTED + (255,))
    else:
        d.text((MARGIN, S6_FOOT_YS[1]),
               "\u00c8 gi\u00e0 la seconda domenica: il diario ha cominciato a tenersi da solo.",
               font=FI("Inter-Regular.ttf", 26), fill=MUTED + (255,))
    return lay


S6_FOOT_LAYERS = [_s6_foot_layer(0), _s6_foot_layer(1)]


def render6(t):
    img = STATICS[6].copy()
    img.paste(BASES[6].crop((66, 680, 1014, 1215)), (66, 680))
    base = img.convert("RGBA")
    for i, lay in enumerate(S6_LAYERS):
        a = ease_io((t - (0.6 + i * 1.8)) / 0.8)
        if a > 0:
            base = Image.alpha_composite(base, scale_alpha(lay.copy(), int(255 * a)))
    for k, lay in enumerate(S6_FOOT_LAYERS):
        a = ease_io((t - (6.4 + k * 0.7)) / 0.7)
        if a > 0:
            base = Image.alpha_composite(base, scale_alpha(lay.copy(), int(255 * a)))
    return base.convert("RGB")


# ---------------------------------------------------------------- S7 particelle
_rng7 = random.Random(2002)
PARTICLES = []
for k in range(42):
    PARTICLES.append({
        "x": _rng7.uniform(80, 1000), "y0": _rng7.uniform(140, 1300),
        "speed": _rng7.uniform(13, 30), "r": _rng7.uniform(1.4, 3.0),
        "a": _rng7.randint(35, 95), "ph": _rng7.uniform(0, 6.28),
    })


def render7(t):
    img = STATICS[7].copy()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for pt in PARTICLES:
        y = 140 + (pt["y0"] - 140 - pt["speed"] * t) % 1160
        x = pt["x"] + 6 * math.sin(t * 0.5 + pt["ph"])
        r = pt["r"]
        od.ellipse([x - r, y - r, x + r, y + r], fill=(150, 215, 245, pt["a"]))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")


RENDER = {1: render1, 2: render2, 3: render3, 4: render4, 5: render5,
          6: render6, 7: render7}


# Compensazione perdita di codifica H.264 (crush delle ombre in yuv420p,
# come in v10 per la S10): la S4 e' la slide piu' scura e il video finale
# usciva a -6,1% di luminanza media dalla statica; target alzato del 4,5%
# cosi' il codificato atterra entro +-5%.
TARGET_BOOST = {4: 1.045}


def animate(n):
    out = os.path.join(OUTDIR, f"slide-{n}.mp4")
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tgt = TARGET[n] * TARGET_BOOST.get(n, 1.0)
    for f in range(FRAMES):
        frame = stabilize(RENDER[n](f / FPS), tgt)
        p.stdin.write(frame.tobytes())
    p.stdin.close()
    p.wait()
    assert p.returncode == 0, f"ffmpeg fallito per slide {n}"
    print(f"slide-{n}.mp4 creato", flush=True)


if __name__ == "__main__":
    slides = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6, 7]
    for n in slides:
        animate(n)
    print("Fatto.")
