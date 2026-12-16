#!/usr/bin/env python3
"""Animazioni DECISIONI #001 v3 · L'ancoraggio, retrofit al Manuale (8 slide).
Movimenti (uno per slide, luce costante, niente zoom): S1 copertina foto —
titolo a righe e riga ciano compaiono in sequenza sulla piastra; S2 linea
che si disegna e numero che scende e si aggancia; S3 tre passi in sequenza
+ chiusura; S4 barre che crescono con conteggio sincronizzato 25%/45%;
S5 tre esempi in sequenza + chiusura; S6 punto economico — intro, tre
righe della triade e chiusura compaiono in sequenza; S7 righe mono in
sequenza con spunta; S8 costellazione di particelle (chiusura, come i Log).
Testi fermi. Luce media stabilizzata sulla statica (clamp +-7%).
10s, 24fps, 1080x1350, H.264.
"""
import math
import os
import random
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat

BASE = os.path.dirname(os.path.abspath(__file__))
FONTS_V2 = os.path.join(BASE, "..", "diario-post1-v2", "fonts")
FONTS_MONO = os.path.join(BASE, "fonts")
OUTDIR = os.path.join(BASE, "..", "decisioni001-v3-animati")
os.makedirs(OUTDIR, exist_ok=True)

W, H = 1080, 1350
FPS, DUR = 24, 10
FRAMES = FPS * DUR
BG = (0x12, 0x12, 0x12)
INK = (0xE6, 0xE6, 0xE6)
ACCENT = (0x00, 0xBF, 0xFF)
MUTED = (0xB8, 0xC2, 0xC8)
FRAME = (0x2E, 0x2E, 0x2E)
FILLBAR = (0x00, 0x54, 0x7A)
MARGIN = 90
BODY_W = 900
HEADER_Y = 100
RULE_Y = 430
TITLE_Y = 472
PROGRESS_Y = 1240
NSLIDES = 8
GLOW = {1: (10, 42, 66), 2: (8, 34, 54), 3: (9, 38, 60), 4: (9, 38, 60),
        5: (8, 34, 54), 6: (6, 26, 42), 7: (6, 26, 42), 8: (5, 20, 34)}
CODES = {1: "ANCORA", 2: "SPIEGAZIONE", 3: "ESPERIMENTO", 4: "RISULTATO",
         5: "VITA", 6: "IMPORTANZA", 7: "DIFESA", 8: "CHIUSURA"}

# geometrie condivise col build
S1_CYAN_Y = 706
S1_CURVE_Y0 = 1000
S1_CURVE_X0, S1_CURVE_X1 = 90, 990
S1_ANCHOR_X = 790
S2_LINE_Y = 1160
S2_NUM = "65"
S2_NUM_TOP = 872
S2_CX = 540
S3_STEPS_Y0 = 706
S3_STEPS = [
    "Fai girare una ruota: esce 10, oppure 65.",
    "Domanda: le nazioni africane all'ONU sono pi\u00f9 o meno di quel numero?",
    "Ora dimmi il numero esatto.",
]
S3_CLOSE = ("La ruota era truccata. I partecipanti non lo sapevano \u2014 "
            "e non \u00e8 servito saperlo dopo.")
S4_LAB1_Y, S4_BAR1_Y = 716, 756
S4_LAB2_Y, S4_BAR2_Y = 880, 920
S4_BAR_X0, S4_BAR_W, S4_BAR_H = 90, 700, 54
S4_VALS = [25, 45]
S5_EX_Y0 = 668
S5_TEXT_X = 186
S5_EXAMPLES = [
    "Il prezzo barrato: 999 \u2192 699. Sembra un affare prima ancora "
    "che tu sappia cos\u2019\u00e8.",
    "La prima cifra in una trattativa: resta il centro di tutto quello "
    "che viene dopo.",
    "Il prezzo di partenza di una casa: gonfiato apposta, per farti "
    "sentire fortunato a pagare meno.",
]
S5_CLOSE = "Non stai valutando l\u2019oggetto. Stai reagendo all\u2019ancora."
S6_INTRO = ("Venditori, annunci e piattaforme lo sanno "
            "e lo usano ogni giorno.")
S6_INTRO_Y = 650
S6_TRIAD_Y = 806
S6_TRIAD_GAP = 52
S6_TRIAD_LEADING = 47
S6_ROWS = [
    ("CHI PAGA", "Tu: ogni euro sopra il valore vero "
                 "\u00e8 il prezzo dell\u2019ancora."),
    ("CHI GUADAGNA", "Chi fissa il primo prezzo: detta "
                     "il centro della trattativa."),
    ("CHI DECIDE", "Chi scrive la prima cifra. "
                   "Quasi mai sei tu."),
]
S7_ROWS_Y0 = 756
S7_FONT_SIZE = 28
S7_TEXT_X = 142
S7_ROWS = [
    "Decidi il tuo numero prima di vedere il loro.",
    "Chiediti: senza quel prezzo, quanto pagherei?",
    "Prendi tempo: l\u2019ancora perde forza se non compri subito.",
]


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


def clean_plate(n):
    img = make_base(n)
    d = ImageDraw.Draw(img)
    f = FM("JetBrainsMono-SemiBold.ttf", 25)
    x = tracked(d, MARGIN, HEADER_Y, "DECISIONI #001", f, ACCENT, tracking=3)
    tracked(d, x + 6, HEADER_Y, "\u00b7 " + CODES[n], f, MUTED, tracking=3)
    right = f"NEXUS 0.01 \u00b7 {n}/{NSLIDES}"
    w = tracked_width(d, right, f, tracking=3)
    tracked(d, W - MARGIN - w, HEADER_Y, right, f, MUTED, tracking=3)
    x0, x1 = MARGIN, W - MARGIN
    d.line([(x0, PROGRESS_Y), (x1, PROGRESS_Y)], fill=FRAME, width=2)
    d.line([(x0, PROGRESS_Y), (x0 + (x1 - x0) * n // NSLIDES, PROGRESS_Y)],
           fill=ACCENT, width=2)
    d.rectangle([MARGIN, RULE_Y, MARGIN + 110, RULE_Y + 6], fill=ACCENT)
    return img


def mean_gray(img):
    return ImageStat.Stat(img.convert("L")).mean[0]


def stabilize(img, target):
    m = mean_gray(img)
    if m <= 0:
        return img
    f = max(0.93, min(1.07, target / m))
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


STATICS = {n: Image.open(os.path.join(BASE, f"slide-{n}.jpg")).convert("RGB")
           for n in range(1, 9)}
TARGET = {n: mean_gray(STATICS[n]) for n in range(1, 9)}
CLEAN = {n: clean_plate(n) for n in range(1, 9)}
PLATE1 = Image.open(os.path.join(BASE, "slide-1-plate.jpg")).convert("RGB")

# ---------------------------------------------------------------- S1 ANCORA
def s1_title_layer(line_idx):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    tf = FI("Inter-Bold.ttf", 76)
    lines = ["Il primo prezzo", "decide tutti gli altri."]
    d.text((MARGIN, TITLE_Y + line_idx * 85), lines[line_idx], font=tf,
           fill=INK + (255,))
    return lay


def s1_cyan_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text((MARGIN, S1_CYAN_Y), "E tu non te ne accorgi.",
           font=FI("Inter-SemiBold.ttf", 44), fill=ACCENT + (255,))
    return lay


S1_T1, S1_T2, S1_CY = s1_title_layer(0), s1_title_layer(1), s1_cyan_layer()


def render1(t):
    """Copertina foto: titolo a righe + riga ciano in sequenza sulla piastra.
    Unico movimento; la foto resta ferma, luce costante."""
    img = PLATE1.copy().convert("RGBA")
    a1 = ease_io(t / 0.8)
    if a1 > 0:
        img = Image.alpha_composite(img, scale_alpha(S1_T1.copy(), int(255 * a1)))
    a2 = ease_io((t - 0.6) / 0.8)
    if a2 > 0:
        img = Image.alpha_composite(img, scale_alpha(S1_T2.copy(), int(255 * a2)))
    a3 = ease_io((t - 1.3) / 0.7)
    if a3 > 0:
        img = Image.alpha_composite(img, scale_alpha(S1_CY.copy(), int(255 * a3)))
    return img.convert("RGB")


# ---------------------------------------------------------------- S2 SPIEGAZIONE
def s2_number_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    nf = FM("JetBrainsMono-SemiBold.ttf", 130)
    tw = d.textlength(S2_NUM, font=nf)
    d.text((S2_CX - tw / 2, S2_NUM_TOP), S2_NUM, font=nf, fill=INK + (255,))
    return lay


S2_NUMBER = s2_number_layer()
S2_RING_REST = S2_LINE_Y - 118          # y dell'anello a riposo (1042)
S2_NUM_BOTTOM = S2_NUM_TOP + 148        # base del numero (1020)


def draw_s2_anchor(d, dy, col):
    """Catena (si allunga) + ancora rigida spostata di dy rispetto al riposo."""
    ring_y = S2_RING_REST + dy
    y = S2_NUM_BOTTOM + 4
    while y < ring_y - 12:
        d.line([(S2_CX, y), (S2_CX, y + 7)], fill=col, width=3)
        y += 13
    d.ellipse([S2_CX - 10, ring_y - 10, S2_CX + 10, ring_y + 10],
              outline=col, width=3)
    d.line([(S2_CX, ring_y + 10), (S2_CX, S2_LINE_Y + dy)], fill=col, width=3)
    d.line([(S2_CX - 32, ring_y + 34), (S2_CX + 32, ring_y + 34)],
           fill=col, width=3)
    d.arc([S2_CX - 46, S2_LINE_Y - 58 + dy, S2_CX + 46, S2_LINE_Y + 26 + dy],
          start=15, end=165, fill=col, width=3)


def render2(t):
    img = STATICS[2].copy()
    img.paste(CLEAN[2].crop((66, 860, 1014, 1210)), (66, 860))
    d = ImageDraw.Draw(img)
    p = ease_io((t - 0.2) / 0.8)
    if p > 0:
        x1 = MARGIN + (W - 2 * MARGIN) * p
        d.line([(MARGIN, S2_LINE_Y), (x1, S2_LINE_Y)], fill=MUTED, width=3)
    base = img.convert("RGBA")
    # il numero compare sul posto
    a = ease_io((t - 0.7) / 0.8)
    if a > 0:
        base = Image.alpha_composite(base, scale_alpha(S2_NUMBER.copy(), int(255 * a)))
    # poi l'ancora scende dal numero e si aggancia alla linea
    q = ease_io((t - 1.3) / 1.3)
    if q > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        draw_s2_anchor(od, int(-105 * (1 - q)), INK + (255,))
        base = Image.alpha_composite(base, scale_alpha(ov, int(255 * min(1.0, q * 1.6))))
    return base.convert("RGB")


# ---------------------------------------------------------------- S3 ESPERIMENTO
def s3_layout():
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    f = FM("JetBrainsMono-Regular.ttf", 27)
    out = []
    y = S3_STEPS_Y0
    for i, step in enumerate(S3_STEPS):
        words = [(f"{i + 1} \u00b7", ACCENT)] + [(w, INK) for w in step.split()]
        space = tmp.textlength(" ", font=f)
        lines, cur, cur_w = [], [], 0.0
        for w, col in words:
            ww = tmp.textlength(w, font=f)
            add = ww if not cur else ww + space
            if cur and cur_w + add > BODY_W:
                lines.append(cur)
                cur, cur_w = [(w, col)], ww
            else:
                cur.append((w, col))
                cur_w += add
        if cur:
            lines.append(cur)
        out.append((y, lines))
        y += len(lines) * 40 + 38
    return out, y + 6


S3_LAYOUT, S3_CLOSE_Y = s3_layout()


def s3_step_layer(i):
    y, lines = S3_LAYOUT[i]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FM("JetBrainsMono-Regular.ttf", 27)
    space = d.textlength(" ", font=f)
    yy = y
    for line in lines:
        cx = MARGIN
        for w, col in line:
            d.text((cx, yy), w, font=f, fill=col + (255,))
            cx += d.textlength(w, font=f) + space
        yy += 40
    return lay


def s3_close_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FI("Inter-Regular.ttf", 28)
    y = S3_CLOSE_Y
    for ln in wrap(d, S3_CLOSE, f, BODY_W):
        d.text((MARGIN, y), ln, font=f, fill=MUTED + (255,))
        y += 42
    return lay


S3_LAYERS = [s3_step_layer(i) for i in range(3)]
S3_CLOSE_L = s3_close_layer()


def render3(t):
    img = STATICS[3].copy()
    img.paste(CLEAN[3].crop((66, 690, 1014, 1130)), (66, 690))
    base = img.convert("RGBA")
    for i in range(3):
        a = ease_io((t - (0.5 + i * 1.15)) / 0.6)
        if a > 0:
            base = Image.alpha_composite(base, scale_alpha(S3_LAYERS[i].copy(), int(255 * a)))
    a = ease_io((t - 4.1) / 0.7)
    if a > 0:
        base = Image.alpha_composite(base, scale_alpha(S3_CLOSE_L.copy(), int(255 * a)))
    return base.convert("RGB")


# ---------------------------------------------------------------- S4 RISULTATO
def draw_bar(d, y, val, frac):
    d.rectangle([S4_BAR_X0, y, S4_BAR_X0 + S4_BAR_W, y + S4_BAR_H],
                fill=(22, 29, 33))
    fw = int(S4_BAR_W * (val / 100.0) * frac)
    if fw > 2:
        d.rectangle([S4_BAR_X0 + 2, y + 2, S4_BAR_X0 + fw - 2, y + S4_BAR_H - 2],
                    fill=FILLBAR)
        d.rectangle([S4_BAR_X0 + fw - 4, y + 2, S4_BAR_X0 + fw, y + S4_BAR_H - 2],
                    fill=ACCENT)
    d.rectangle([S4_BAR_X0, y, S4_BAR_X0 + S4_BAR_W, y + S4_BAR_H],
                outline=FRAME, width=2)
    vf = FM("JetBrainsMono-SemiBold.ttf", 40)
    d.text((S4_BAR_X0 + S4_BAR_W + 24, y + 4), f"{int(round(val * frac))}%",
           font=vf, fill=ACCENT)


def render4(t):
    img = STATICS[4].copy()
    img.paste(CLEAN[4].crop((66, 750, 1014, 816)), (66, 750))
    img.paste(CLEAN[4].crop((66, 914, 1014, 980)), (66, 914))
    d = ImageDraw.Draw(img)
    p = ease_out((t - 0.5) / 2.8)
    draw_bar(d, S4_BAR1_Y, S4_VALS[0], p)
    draw_bar(d, S4_BAR2_Y, S4_VALS[1], p)
    return img


# ---------------------------------------------------------------- S5 VITA
def draw_icon(d, kind, x, y, col, width=3):
    if kind == 0:
        d.polygon([(x + 8, y + 8), (x + 36, y + 8), (x + 52, y + 24),
                   (x + 26, y + 52), (x + 8, y + 42)], outline=col, width=width)
        d.ellipse([x + 14, y + 14, x + 22, y + 22], outline=col, width=width)
    elif kind == 1:
        d.ellipse([x + 3, y + 3, x + 51, y + 51], outline=col, width=width)
        f = FI("Inter-Bold.ttf", 30)
        tw = d.textlength("1", font=f)
        d.text((x + 27 - tw / 2, y + 9), "1", font=f, fill=col)
    else:
        d.line([(x + 4, y + 28), (x + 27, y + 6), (x + 50, y + 28)],
               fill=col, width=width)
        d.rectangle([x + 11, y + 27, x + 43, y + 52], outline=col, width=width)


def s5_layout():
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    f = FI("Inter-Medium.ttf", 34)
    out = []
    y = S5_EX_Y0
    for ex in S5_EXAMPLES:
        lines = wrap(tmp, ex, f, W - MARGIN - S5_TEXT_X)
        out.append((y, lines))
        y += len(lines) * 50 + 36
    return out, y - 36


S5_LAYOUT, S5_END_Y = s5_layout()


def s5_block_layer(i):
    y, lines = S5_LAYOUT[i]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    draw_icon(d, i, MARGIN, y + 2, INK + (255,))
    f = FI("Inter-Medium.ttf", 34)
    yy = y
    for ln in lines:
        d.text((S5_TEXT_X, yy), ln, font=f, fill=INK + (255,))
        yy += 50
    return lay


def s5_close_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FI("Inter-SemiBold.ttf", 34)
    y = S5_END_Y + 34
    for ln in wrap(d, S5_CLOSE, f, BODY_W):
        d.text((MARGIN, y), ln, font=f, fill=INK + (255,))
        y += 50
    return lay


S5_LAYERS = [s5_block_layer(i) for i in range(3)]
S5_CLOSE_L = s5_close_layer()


def render5(t):
    img = STATICS[5].copy()
    img.paste(CLEAN[5].crop((66, 640, 1014, 1215)), (66, 640))
    base = img.convert("RGBA")
    for i in range(3):
        a = ease_io((t - (0.5 + i * 1.25)) / 0.7)
        if a > 0:
            base = Image.alpha_composite(base, scale_alpha(S5_LAYERS[i].copy(), int(255 * a)))
    a = ease_io((t - 4.6) / 0.7)
    if a > 0:
        base = Image.alpha_composite(base, scale_alpha(S5_CLOSE_L.copy(), int(255 * a)))
    return base.convert("RGB")


# ---------------------------------------------------------------- S6 PUNTO ECONOMICO
def s6_row_tokens(label, value):
    fl = FM("JetBrainsMono-SemiBold.ttf", 30)
    fv = FI("Inter-Medium.ttf", 34)
    toks = [(w, fl, ACCENT) for w in (label + " \u2014").split()]
    toks += [(w, fv, INK) for w in value.split()]
    return toks


def s6_layout():
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    space = tmp.textlength(" ", font=FI("Inter-Medium.ttf", 34))
    out = []
    y = S6_TRIAD_Y
    for label, value in S6_ROWS:
        toks = s6_row_tokens(label, value)
        lines, cur, cur_w = [], [], 0.0
        for w, fnt, col in toks:
            ww = tmp.textlength(w, font=fnt)
            add = ww if not cur else ww + space
            if cur and cur_w + add > BODY_W:
                lines.append(cur)
                cur, cur_w = [(w, fnt, col)], ww
            else:
                cur.append((w, fnt, col))
                cur_w += add
        if cur:
            lines.append(cur)
        out.append((y, lines))
        y += len(lines) * S6_TRIAD_LEADING + S6_TRIAD_GAP
    return out, y - S6_TRIAD_GAP + 28


S6_LAYOUT, _S6_END_Y = s6_layout()


def s6_intro_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FI("Inter-Medium.ttf", 38)
    y = S6_INTRO_Y
    for ln in wrap(d, S6_INTRO, f, BODY_W):
        d.text((MARGIN, y), ln, font=f, fill=INK + (255,))
        y += 56
    return lay


def s6_row_layer(i):
    y, lines = S6_LAYOUT[i]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    space = d.textlength(" ", font=FI("Inter-Medium.ttf", 34))
    yy = y
    for line in lines:
        cx = MARGIN
        for w, fnt, col in line:
            d.text((cx, yy), w, font=fnt, fill=col + (255,))
            cx += d.textlength(w, font=fnt) + space
        yy += S6_TRIAD_LEADING
    return lay


S6_INTRO_L = s6_intro_layer()
S6_ROW_L = [s6_row_layer(i) for i in range(3)]


def render6(t):
    img = STATICS[6].copy()
    img.paste(CLEAN[6].crop((66, 630, 1014, 1230)), (66, 630))
    base = img.convert("RGBA")
    a = ease_io((t - 0.4) / 0.7)
    if a > 0:
        base = Image.alpha_composite(base, scale_alpha(S6_INTRO_L.copy(), int(255 * a)))
    for i in range(3):
        a = ease_io((t - (1.1 + i * 0.85)) / 0.6)
        if a > 0:
            base = Image.alpha_composite(base, scale_alpha(S6_ROW_L[i].copy(), int(255 * a)))
    return base.convert("RGB")


# ---------------------------------------------------------------- S7 DIFESA
def s7_row_layout():
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    f = FM("JetBrainsMono-Regular.ttf", S7_FONT_SIZE)
    out = []
    y = S7_ROWS_Y0
    for row in S7_ROWS:
        lines = wrap(tmp, row, f, W - MARGIN - S7_TEXT_X)
        out.append((y, lines))
        y += len(lines) * 42 + 46
    return out


S7_LAYOUT = s7_row_layout()


def s7_text_layer(i):
    y, lines = S7_LAYOUT[i]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FM("JetBrainsMono-Regular.ttf", S7_FONT_SIZE)
    yy = y
    for ln in lines:
        d.text((S7_TEXT_X, yy), ln, font=f, fill=INK + (255,))
        yy += 42
    return lay


def s7_check_layer(i):
    y, _ = S7_LAYOUT[i]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text((MARGIN, y - 2), "\u2713", font=FM("JetBrainsMono-SemiBold.ttf", 30),
           fill=ACCENT + (255,))
    return lay


S7_TEXT_L = [s7_text_layer(i) for i in range(3)]
S7_CHECK_L = [s7_check_layer(i) for i in range(3)]


def render7(t):
    img = STATICS[7].copy()
    img.paste(CLEAN[7].crop((66, 720, 1014, 1150)), (66, 720))
    base = img.convert("RGBA")
    for i in range(3):
        a = ease_io((t - (0.6 + i * 1.2)) / 0.7)
        if a > 0:
            base = Image.alpha_composite(base, scale_alpha(S7_TEXT_L[i].copy(), int(255 * a)))
        ac = ease_io((t - (1.05 + i * 1.2)) / 0.4)
        if ac > 0:
            base = Image.alpha_composite(base, scale_alpha(S7_CHECK_L[i].copy(), int(255 * ac)))
    return base.convert("RGB")


# ---------------------------------------------------------------- S8 CHIUSURA
_rng8 = random.Random(8008)
PARTICLES = []
for k in range(42):
    PARTICLES.append({
        "x": _rng8.uniform(80, 1000), "y0": _rng8.uniform(140, 1300),
        "speed": _rng8.uniform(13, 30), "r": _rng8.uniform(1.4, 3.0),
        "a": _rng8.randint(35, 95), "ph": _rng8.uniform(0, 6.28),
    })
CIRCLE_C, CIRCLE_R = (540, 292), 96


def render8(t):
    img = STATICS[8].copy()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    if t < 3.2:
        b = 0.0
    elif t < 4.6:
        b = ease_io((t - 3.2) / 1.4)
    elif t < 6.2:
        b = 1.0
    else:
        b = 1.0 - ease_io((t - 6.2) / 1.4)
    pos = []
    for k, pt in enumerate(PARTICLES):
        y = 140 + (pt["y0"] - 140 - pt["speed"] * t) % 1160
        x = pt["x"] + 6 * math.sin(t * 0.5 + pt["ph"])
        if k < 12 and b > 0:
            th = 2 * math.pi * k / 12 + 0.05 * t
            cxp = CIRCLE_C[0] + CIRCLE_R * math.cos(th)
            cyp = CIRCLE_C[1] + CIRCLE_R * math.sin(th)
            x = x + (cxp - x) * b
            y = y + (cyp - y) * b
        pos.append((x, y))
    if b > 0:
        od.ellipse([CIRCLE_C[0] - CIRCLE_R, CIRCLE_C[1] - CIRCLE_R,
                    CIRCLE_C[0] + CIRCLE_R, CIRCLE_C[1] + CIRCLE_R],
                   outline=(100, 170, 200, int(26 * b)), width=1)
        for k in range(12):
            x1, y1 = pos[k]
            x2, y2 = pos[(k + 1) % 12]
            od.line([(x1, y1), (x2, y2)], fill=(120, 200, 235, int(38 * b)), width=1)
    for k, (pt, (x, y)) in enumerate(zip(PARTICLES, pos)):
        a = pt["a"]
        if k < 12:
            a = int(a + (150 - a) * b)
        r = pt["r"] + (0.8 if k < 12 else 0) * b
        od.ellipse([x - r, y - r, x + r, y + r], fill=(150, 215, 245, a))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")


RENDER = {1: render1, 2: render2, 3: render3, 4: render4, 5: render5,
          6: render6, 7: render7, 8: render8}


def animate(n):
    out = os.path.join(OUTDIR, f"slide-{n}.mp4")
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Compensazioni perdita di codifica H.264 sulle scene quasi nere:
    # S8 costellazione +6,2% (come la chiusura v1); S7 +1,2% (senza
    # correzione atterrava a -5,1% dalla statica, fuori dalla banda +-5%).
    COMP = {7: 1.012, 8: 1.062}
    tgt = TARGET[n] * COMP.get(n, 1.0)
    for f in range(FRAMES):
        frame = stabilize(RENDER[n](f / FPS), tgt)
        p.stdin.write(frame.tobytes())
    p.stdin.close()
    p.wait()
    assert p.returncode == 0, f"ffmpeg fallito per slide {n}"
    print(f"slide-{n}.mp4 creato", flush=True)


if __name__ == "__main__":
    slides = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6, 7, 8]
    for n in slides:
        animate(n)
    print("Fatto.")
