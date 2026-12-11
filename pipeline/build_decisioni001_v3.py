#!/usr/bin/env python3
"""Nexus 0.01 — DECISIONI #001 · L'ancoraggio — v3 (retrofit al Manuale).
Parte dalla v2 (linguaggio semplice approvato) e applica il Manuale di
Redazione v1.0: copertina-esca SOBRIA (§6.1: ancora sul fondale con
cartellini prezzo, dettaglio al secondo sguardo, luminanza blu-grigio
leggibile §8.1); slide 6 = punto economico esplicito (§2.2: CHI PAGA /
CHI GUADAGNA / CHI DECIDE); slide 8 = riga del non-so (§4.2, DATO
CONTESTATO) + colophon di redazione (§3.2). Sistema visivo invariato:
#121212 / #E6E6E6 / unico accento ciano #00BFFF, Inter + JetBrains Mono,
cornice hairline 2px inset 54px, intestazione
'DECISIONI #001 · <CODICE>' / 'NEXUS 0.01 · n/8', barra di progresso /8.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))
FONTS_V2 = os.path.join(BASE, "..", "diario-post1-v2", "fonts")
FONTS_MONO = os.path.join(BASE, "fonts")
OUT = BASE

W, H = 1080, 1350
BG = (0x12, 0x12, 0x12)
INK = (0xE6, 0xE6, 0xE6)
ACCENT = (0x00, 0xBF, 0xFF)
MUTED = (0xB8, 0xC2, 0xC8)
FRAME = (0x2E, 0x2E, 0x2E)
FILLBAR = (0x00, 0x54, 0x7A)
FRAME_INSET = 54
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

# --- S1: copertina-esca sobria (v3) ---
# Sfondo generato: ancora sul fondale con cartellini prezzo (cover-bg.jpg,
# 1280x1920). Scala a larghezza 1080 -> 1080x1620; ritaglio verticale
# top=270: l'anello dell'ancora cade a destra del titolo (x>=815),
# i cartellini restano interi sopra la barra di progresso.
S1_CYAN_Y = 706
COVER_FILE = os.path.join(BASE, "cover-bg.jpg")
COVER_CROP_TOP = 270


def cover_photo():
    """Foto di copertina a pieno formato 1080x1350, unificata al sistema:
    leggero blend verso BG + gradiente scuro da sinistra per il titolo."""
    src = Image.open(COVER_FILE).convert("RGB")
    src = src.resize((W, int(src.height * W / src.width)), Image.LANCZOS)
    photo = src.crop((0, COVER_CROP_TOP, W, COVER_CROP_TOP + H))
    photo = Image.blend(photo, Image.new("RGB", (W, H), BG), 0.10)
    grad = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(grad)
    for x in range(W):
        a = int(120 * max(0.0, 1.0 - x / 780.0))
        gd.line([(x, 0), (x, H)], fill=a)
    dark = Image.new("RGB", (W, H), (6, 10, 14))
    photo = Image.composite(dark, photo, grad)
    return photo


def cover_plate():
    """Piastra di copertina: foto + cornice + header + progresso + rule,
    senza titolo (la usa l'animazione come base)."""
    img = cover_photo()
    d = ImageDraw.Draw(img)
    d.rectangle([FRAME_INSET, FRAME_INSET, W - FRAME_INSET, H - FRAME_INSET],
                outline=FRAME, width=2)
    header(d, 1)
    progress(d, 1)
    rule(d)
    return img

# --- S2: numero che si aggancia (condivisa) ---
S2_LINE_Y = 1160
S2_NUM = "65"
S2_NUM_TOP = 872            # y del testo del numero a riposo
S2_CX = 540

# --- S3: passi dell'esperimento (condivisa) ---
S3_STEPS_Y0 = 706
S3_STEPS = [
    "Fai girare una ruota: esce 10, oppure 65.",
    "Domanda: le nazioni africane all'ONU sono pi\u00f9 o meno di quel numero?",
    "Ora dimmi il numero esatto.",
]
S3_CLOSE = ("La ruota era truccata. I partecipanti non lo sapevano \u2014 "
            "e non \u00e8 servito saperlo dopo.")

# --- S4: grafico a barre (condivisa) ---
S4_LAB1_Y, S4_BAR1_Y = 716, 756
S4_LAB2_Y, S4_BAR2_Y = 880, 920
S4_BAR_X0, S4_BAR_W, S4_BAR_H = 90, 700, 54
S4_VALS = [25, 45]
S4_LABELS = ["GRUPPO \u00b7 ANCORA 10", "GRUPPO \u00b7 ANCORA 65"]
S4_CYAN_Y = 1022
S4_CAP_Y = 1168

# --- S5: esempi di vita (condivisa) ---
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

# --- S6: punto economico esplicito (v3, Manuale §2.2) ---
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


def s6_row_tokens(label, value):
    """Token (parola, font, colore): etichetta mono accento + valore Inter."""
    fl = FM("JetBrainsMono-SemiBold.ttf", 30)
    fv = FI("Inter-Medium.ttf", 34)
    toks = [(w, fl, ACCENT) for w in (label + " \u2014").split()]
    toks += [(w, fv, INK) for w in value.split()]
    return toks


def s6_layout():
    """[(y, righe)] per le tre righe della triade + y di fine blocco."""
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


def draw_s6_row(d, lines, y):
    space = d.textlength(" ", font=FI("Inter-Medium.ttf", 34))
    yy = y
    for line in lines:
        cx = MARGIN
        for w, fnt, col in line:
            d.text((cx, yy), w, font=fnt, fill=col)
            cx += d.textlength(w, font=fnt) + space
        yy += S6_TRIAD_LEADING
    return yy

# --- S7: righe difesa (condivisa) ---
S7_ROWS_Y0 = 756
S7_FONT_SIZE = 28
S7_TEXT_X = 142
S7_ROWS = [
    "Decidi il tuo numero prima di vedere il loro.",
    "Chiediti: senza quel prezzo, quanto pagherei?",
    "Prendi tempo: l\u2019ancora perde forza se non compri subito.",
]


def s1_curve_y(x):
    if x <= 700:
        return S1_CURVE_Y0 - 115 * math.exp(-(x - S1_CURVE_X0) / 250.0) * \
            math.sin((x - S1_CURVE_X0) / 46.0)
    return float(S1_CURVE_Y0)


def draw_anchor(d, cx, top_y, col, width=3):
    d.ellipse([cx - 9, top_y - 9, cx + 9, top_y + 9], outline=col, width=width)
    d.line([(cx, top_y + 9), (cx, top_y + 88)], fill=col, width=width)
    d.line([(cx - 30, top_y + 32), (cx + 30, top_y + 32)], fill=col, width=width)
    d.arc([cx - 44, top_y + 42, cx + 44, top_y + 116], start=15, end=165,
          fill=col, width=width)


def draw_s2_group(d, dy=0, col_num=None, col=None):
    """Numero grande + catena + piccola ancora che tocca la linea.
    dy = spostamento verticale (negativo = gruppo sollevato)."""
    col = col or INK
    col_num = col_num or INK
    nf = FM("JetBrainsMono-SemiBold.ttf", 130)
    tw = d.textlength(S2_NUM, font=nf)
    d.text((S2_CX - tw / 2, S2_NUM_TOP + dy), S2_NUM, font=nf, fill=col_num)
    num_bottom = S2_NUM_TOP + 148 + dy
    ring_y = S2_LINE_Y - 118 + dy
    # catena tratteggiata dal numero all'anello
    y = num_bottom + 4
    while y < ring_y - 12:
        d.line([(S2_CX, y), (S2_CX, y + 7)], fill=col, width=3)
        y += 13
    # ancora: anello, fusto fino alla linea, traversa, marre
    d.ellipse([S2_CX - 10, ring_y - 10, S2_CX + 10, ring_y + 10],
              outline=col, width=3)
    d.line([(S2_CX, ring_y + 10), (S2_CX, S2_LINE_Y + dy)], fill=col, width=3)
    d.line([(S2_CX - 32, ring_y + 34), (S2_CX + 32, ring_y + 34)],
           fill=col, width=3)
    d.arc([S2_CX - 46, S2_LINE_Y - 58 + dy, S2_CX + 46, S2_LINE_Y + 26 + dy],
          start=15, end=165, fill=col, width=3)


def FI(name, size):
    return ImageFont.truetype(os.path.join(FONTS_V2, name), size)


def FM(name, size):
    return ImageFont.truetype(os.path.join(FONTS_MONO, name), size)


def _lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = rgb
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def check():
    pairs = [
        ("corpo #E6E6E6 su #121212 (target >=7:1)", INK, BG, 7.0),
        ("accento #00BFFF su #121212 grande (target >=3:1)", ACCENT, BG, 3.0),
        ("grigio lettura #B8C2C8 su #121212 (target >=4.5:1)", MUTED, BG, 4.5),
    ]
    for name, fg, bg, target in pairs:
        c = contrast(fg, bg)
        status = "OK " if c >= target else "FAIL"
        print(f"  [{status}] {name}: {c:.2f}:1")
        assert c >= target, f"contrast fail: {name}"
    print("  contrasto: tutti i controlli superati")


def make_base(n):
    img = Image.new("RGB", (W, H), BG)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse([-260, -420, 1340, 420], fill=GLOW[n])
    glow = glow.filter(ImageFilter.GaussianBlur(180))
    img = Image.blend(img, Image.blend(img, glow, 1.0), 1.0)
    dr = ImageDraw.Draw(img)
    dr.rectangle([FRAME_INSET, FRAME_INSET, W - FRAME_INSET, H - FRAME_INSET],
                 outline=FRAME, width=2)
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


def draw_wrapped(draw, x, y, text, font, fill, max_w, leading):
    lines = wrap(draw, text, font, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def draw_wrapped_rich(draw, x, y, segments, font, max_w, leading):
    """Wrap a parole mantenendo il colore di ciascun segmento."""
    words = []
    for txt, col in segments:
        for w in txt.split():
            words.append((w, col))
    space = draw.textlength(" ", font=font)
    lines, cur, cur_w = [], [], 0.0
    for w, col in words:
        ww = draw.textlength(w, font=font)
        add = ww if not cur else ww + space
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur, cur_w = [(w, col)], ww
        else:
            cur.append((w, col))
            cur_w += add
    if cur:
        lines.append(cur)
    for line in lines:
        cx = x
        for w, col in line:
            draw.text((cx, y), w, font=font, fill=col)
            cx += draw.textlength(w, font=font) + space
        y += leading
    return y


def draw_title(draw, x, y, segments, font, leading):
    for line in segments:
        cx = x
        for txt, col in line:
            draw.text((cx, y), txt, font=font, fill=col)
            cx += draw.textlength(txt, font=font)
        y += leading
    return y


def fit_title(segments, start_size):
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    size = start_size
    while size > 30:
        f = FI("Inter-Bold.ttf", size)
        ok = True
        for line in segments:
            w = sum(tmp.textlength(txt, font=f) for txt, _ in line)
            if w > BODY_W:
                ok = False
                break
        if ok:
            return f, size
        size -= 2
    return FI("Inter-Bold.ttf", size), size


def header(draw, n):
    f = FM("JetBrainsMono-SemiBold.ttf", 25)
    x = tracked(draw, MARGIN, HEADER_Y, "DECISIONI #001", f, ACCENT, tracking=3)
    tracked(draw, x + 6, HEADER_Y, "\u00b7 " + CODES[n], f, MUTED, tracking=3)
    right = f"NEXUS 0.01 \u00b7 {n}/{NSLIDES}"
    w = tracked_width(draw, right, f, tracking=3)
    tracked(draw, W - MARGIN - w, HEADER_Y, right, f, MUTED, tracking=3)


def progress(draw, n):
    x0, x1 = MARGIN, W - MARGIN
    draw.line([(x0, PROGRESS_Y), (x1, PROGRESS_Y)], fill=FRAME, width=2)
    fill_w = (x1 - x0) * n // NSLIDES
    draw.line([(x0, PROGRESS_Y), (x0 + fill_w, PROGRESS_Y)], fill=ACCENT, width=2)


def rule(draw):
    draw.rectangle([MARGIN, RULE_Y, MARGIN + 110, RULE_Y + 6], fill=ACCENT)


def base_slide(n):
    img = make_base(n)
    d = ImageDraw.Draw(img)
    header(d, n)
    progress(d, n)
    rule(d)
    return img, d


# ---------- S1 ANCORA (cover-esca sobria v3: foto + titolo) ----------
def build1():
    img = cover_plate()
    img.save(os.path.join(OUT, "slide-1-plate.jpg"), quality=95)
    d = ImageDraw.Draw(img)
    segs = [[("Il primo prezzo", INK)], [("decide tutti gli altri.", INK)]]
    tf, used = fit_title(segs, 76)
    draw_title(d, MARGIN, TITLE_Y, segs, tf, int(used * 1.12))
    cf = FI("Inter-SemiBold.ttf", 44)
    d.text((MARGIN, S1_CYAN_Y), "E tu non te ne accorgi.", font=cf, fill=ACCENT)
    img.save(os.path.join(OUT, "slide-1.jpg"), quality=95)
    print(f"slide-1.jpg salvata (titolo {used}px, copertina foto)")
    return img


build1()

# ---------- S2 SPIEGAZIONE ----------
def build2():
    n = 2
    img, d = base_slide(n)
    segs = [[("Cos\u2019\u00e8", INK)], [("un\u2019ancora.", INK)]]
    tf, used = fit_title(segs, 76)
    y = draw_title(d, MARGIN, TITLE_Y, segs, tf, int(used * 1.12))
    bf = FI("Inter-Medium.ttf", 40)
    draw_wrapped(d, MARGIN, y + 36,
                 "Quando devi valutare qualcosa che non conosci, il cervello "
                 "si aggrappa al primo numero che vede. Anche se \u00e8 a caso. "
                 "Anche se lo sai.",
                 bf, INK, BODY_W, 60)
    # linea orizzontale + gruppo numero/ancora a riposo
    d.line([(MARGIN, S2_LINE_Y), (W - MARGIN, S2_LINE_Y)], fill=MUTED, width=3)
    draw_s2_group(d, dy=0)
    img.save(os.path.join(OUT, "slide-2.jpg"), quality=95)
    print(f"slide-2.jpg salvata (titolo {used}px)")
    return img


build2()

# ---------- S3 ESPERIMENTO ----------
def s3_layout():
    """[(y, [(parola, colore)...] per riga)] dei passi + y della chiusura."""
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


def draw_s3_steps(d, layout):
    f = FM("JetBrainsMono-Regular.ttf", 27)
    space = d.textlength(" ", font=f)
    for y, lines in layout:
        yy = y
        for line in lines:
            cx = MARGIN
            for w, col in line:
                d.text((cx, yy), w, font=f, fill=col)
                cx += d.textlength(w, font=f) + space
            yy += 40


def build3():
    n = 3
    img, d = base_slide(n)
    segs = [[("Nel 1974,", INK)], [("un test semplice.", INK)]]
    tf, used = fit_title(segs, 68)
    draw_title(d, MARGIN, TITLE_Y, segs, tf, int(used * 1.12))
    layout, close_y = s3_layout()
    draw_s3_steps(d, layout)
    cf = FI("Inter-Regular.ttf", 28)
    draw_wrapped(d, MARGIN, close_y, S3_CLOSE, cf, MUTED, BODY_W, 42)
    img.save(os.path.join(OUT, "slide-3.jpg"), quality=95)
    print(f"slide-3.jpg salvata (titolo {used}px, chiusura y={close_y})")
    return img


build3()

# ---------- S4 RISULTATO (grafico) ----------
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
    shown = int(round(val * frac))
    d.text((S4_BAR_X0 + S4_BAR_W + 24, y + 4), f"{shown}%", font=vf, fill=ACCENT)


def build4():
    n = 4
    img, d = base_slide(n)
    tf = FI("Inter-Bold.ttf", 56)
    d.text((MARGIN, TITLE_Y), "Stessa domanda. Stesso mondo.", font=tf, fill=INK)
    lf = FM("JetBrainsMono-Regular.ttf", 26)
    d.text((MARGIN, S4_LAB1_Y), S4_LABELS[0], font=lf, fill=MUTED)
    draw_bar(d, S4_BAR1_Y, S4_VALS[0], 1.0)
    d.text((MARGIN, S4_LAB2_Y), S4_LABELS[1], font=lf, fill=MUTED)
    draw_bar(d, S4_BAR2_Y, S4_VALS[1], 1.0)
    cf = FI("Inter-SemiBold.ttf", 36)
    draw_wrapped(d, MARGIN, S4_CYAN_Y,
                 "Cambia solo il numero visto prima: le risposte si "
                 "spostano di 20 punti.",
                 cf, ACCENT, BODY_W, 48)
    mf = FM("JetBrainsMono-Regular.ttf", 24)
    d.text((MARGIN, S4_CAP_Y),
           "Tversky & Kahneman, 1974 \u2014 stime mediane di due gruppi",
           font=mf, fill=MUTED)
    img.save(os.path.join(OUT, "slide-4.jpg"), quality=95)
    print("slide-4.jpg salvata")
    return img


build4()

# ---------- S5 VITA ----------
def draw_icon(d, kind, x, y, col=INK, width=3):
    """Mini-visuali semplici in un box 54x54 con origine (x, y)."""
    if kind == 0:  # cartellino prezzo
        d.polygon([(x + 8, y + 8), (x + 36, y + 8), (x + 52, y + 24),
                   (x + 26, y + 52), (x + 8, y + 42)], outline=col, width=width)
        d.ellipse([x + 14, y + 14, x + 22, y + 22], outline=col, width=width)
    elif kind == 1:  # cerchio con "1"
        d.ellipse([x + 3, y + 3, x + 51, y + 51], outline=col, width=width)
        f = FI("Inter-Bold.ttf", 30)
        t = "1"
        tw = d.textlength(t, font=f)
        d.text((x + 27 - tw / 2, y + 9), t, font=f, fill=col)
    else:  # casa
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


def build5():
    n = 5
    img, d = base_slide(n)
    segs = [[("Ti succede", INK)], [("ogni giorno.", INK)]]
    tf, used = fit_title(segs, 68)
    draw_title(d, MARGIN, TITLE_Y, segs, tf, int(used * 1.12))
    layout, end_y = s5_layout()
    f = FI("Inter-Medium.ttf", 34)
    for i, (y, lines) in enumerate(layout):
        draw_icon(d, i, MARGIN, y + 2)
        yy = y
        for ln in lines:
            d.text((S5_TEXT_X, yy), ln, font=f, fill=INK)
            yy += 50
    cf = FI("Inter-SemiBold.ttf", 34)
    draw_wrapped(d, MARGIN, end_y + 34, S5_CLOSE, cf, INK, BODY_W, 50)
    img.save(os.path.join(OUT, "slide-5.jpg"), quality=95)
    print(f"slide-5.jpg salvata (titolo {used}px, esempi fino a y={end_y})")
    return img


build5()

# ---------- S6 IMPORTANZA -> PUNTO ECONOMICO (v3) ----------
def build6():
    n = 6
    img, d = base_slide(n)
    segs = [[("Chi mette il primo numero", INK)], [("comanda la trattativa.", INK)]]
    tf, used = fit_title(segs, 64)
    draw_title(d, MARGIN, TITLE_Y, segs, tf, int(used * 1.12))
    bf = FI("Inter-Medium.ttf", 38)
    draw_wrapped(d, MARGIN, S6_INTRO_Y, S6_INTRO, bf, INK, BODY_W, 56)
    layout, end_y = s6_layout()
    for y, lines in layout:
        draw_s6_row(d, lines, y)
    img.save(os.path.join(OUT, "slide-6.jpg"), quality=95)
    print(f"slide-6.jpg salvata (titolo {used}px, triade fino a y={end_y})")
    return img


build6()

# ---------- S7 DIFESA ----------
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


def build7():
    n = 7
    img, d = base_slide(n)
    segs = [[("Tre modi", INK)], [("per disinnescarla.", INK)]]
    tf, used = fit_title(segs, 72)
    draw_title(d, MARGIN, TITLE_Y, segs, tf, int(used * 1.12))
    kf = FM("JetBrainsMono-SemiBold.ttf", 30)
    f = FM("JetBrainsMono-Regular.ttf", S7_FONT_SIZE)
    for y, lines in s7_row_layout():
        d.text((MARGIN, y - 2), "\u2713", font=kf, fill=ACCENT)
        yy = y
        for ln in lines:
            d.text((S7_TEXT_X, yy), ln, font=f, fill=INK)
            yy += 42
    img.save(os.path.join(OUT, "slide-7.jpg"), quality=95)
    print(f"slide-7.jpg salvata (titolo {used}px)")
    return img


build7()

# ---------- S8 CHIUSURA (v3: + non-so §4.2 + colophon §3.2) ----------
S8_NONSO_LABEL = "DATO CONTESTATO"
S8_NONSO = ("L\u2019esperimento \u00e8 del 1974: replicato molte volte "
            "da allora. L\u2019effetto resta, ma negli studi pi\u00f9 "
            "recenti \u00e8 spesso pi\u00f9 piccolo. La direzione "
            "non \u00e8 mai cambiata.")
S8_COLOPHON = [
    "REDAZIONE NEXUS \u2014 Ricerca e testi: Filo (agente AI) \u00b7 Grafica: Filo",
    "Verifica fonti: il Revisore (agente AI) \u00b7 Visto: il Direttore (umano)",
]


def build8():
    n = 8
    img, d = base_slide(n)
    qf = FI("Inter-SemiBold.ttf", 50)
    y = draw_wrapped(d, MARGIN, 520,
                     "L\u2019ultimo sconto che ti ha convinto: stavi "
                     "comprando l\u2019oggetto o l\u2019offerta?",
                     qf, ACCENT, BODY_W, 60)
    cf = FI("Inter-SemiBold.ttf", 36)
    y = draw_wrapped(d, MARGIN, y + 40,
                     "Manda questo post a chi compra sempre \u2018in offerta\u2019.",
                     cf, INK, BODY_W, int(36 * 1.35))
    rf = FI("Inter-Regular.ttf", 28)
    y += 30
    d.text((MARGIN, y), "Lettura: 55 secondi.", font=rf, fill=MUTED)
    y += 28 + 52
    lf = FM("JetBrainsMono-SemiBold.ttf", 24)
    tracked(d, MARGIN, y, S8_NONSO_LABEL, lf, ACCENT, tracking=3)
    nf = FI("Inter-Regular.ttf", 27)
    y = draw_wrapped(d, MARGIN, y + 36, S8_NONSO, nf, MUTED, BODY_W, 40)
    kf = FM("JetBrainsMono-Regular.ttf", 20)
    cy = 1158
    for line in S8_COLOPHON:
        d.text((MARGIN, cy), line, font=kf, fill=MUTED)
        cy += 30
    img.save(os.path.join(OUT, "slide-8.jpg"), quality=95)
    print(f"slide-8.jpg salvata (non-so fino a y={y}, colophon 1158-1218)")
    return img


build8()

print("--- controllo contrasti ---")
check()
print("Fatto: 8 slide in", OUT)
