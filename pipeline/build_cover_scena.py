#!/usr/bin/env python3
"""Nexus 0.01 — COPERTINA DI SCENA "PIETRA MILIARE": slide 1 definitiva
del Log #002 (sostituisce la piastra registro bocciata dal Direttore).

Standard (vedi copertina-registro-spec.md): scena cinematografica a
tutto campo — lo stagista alla console della plancia, sopra di lui
l'ologramma-monumento (anelli orbitali attorno alla colonna di luce
ciano). Tipografia piccola ed elegante nel vuoto scuro in alto a
sinistra: strip mono, "LOG #002" come una firma da titolo di film,
titolo episodio, riga GIORNO. CONDIZIONE DELLA NAVE in basso a
sinistra. Cornice hairline di sistema. A ogni Log futuro un anello
in piu' si accende nell'ologramma.

Geometria misurata sulla scena sorgente (1408x1760 -> 1080x1350):
- centro ologramma (611, 385); colonna di luce x ~606, y 30-600
- cursore sullo schermo dello stagista: centro (786, 816)
"""
import json
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))
FONTS_V2 = os.path.join(BASE, "..", "diario-post1-v2", "fonts")
FONTS_MONO = os.path.join(BASE, "..", "log001-v10", "fonts")
SCENE_SRC = os.path.join(
    BASE, "media-generation-log-copertina-scena-plancia-0-"
          "3daaa4cd-cd28-4c21-ac87-68abfae3833d.webp")

W, H = 1080, 1350
INK = (0xE6, 0xE6, 0xE6)
ACCENT = (0x00, 0xBF, 0xFF)
MUTED = (0xB8, 0xC2, 0xC8)
FRAME = (0x2E, 0x2E, 0x2E)
FRAME_INSET = 54
MARGIN = 90

# ---------------- geometria della scena (misurata) ----------------
HOLO_CENTER = (611, 385)
COLUMN_X = 606
CURSOR_CENTER = (786, 816)
RING_RX, RING_RY = 372, 90          # anello piatto esterno
WEDGE_ANGLES = (200, 238)           # arco in alto a sinistra (conv. PIL)

# ---------------- testi ----------------
STRIP_LEFT_A = "NEXUS 0.01"          # accento
STRIP_LEFT_B = "\u2014 SYSTEM LOG"   # muted
LOG_LINE = "LOG #002"
TITLE = "Il diario \u00e8 fuori."
GIORNO_LINE = "GIORNO 003 DI MISSIONE"
COND_LABEL = "CONDIZIONE DELLA NAVE"
COND_LINE = ("2 follower \u00b7 post a mano alle 02:22 \u00b7 "
             "programmazione rifiutata \u00d72")
COND_W = 620

# ---------------- posizioni tipografia ----------------
STRIP_Y = 96
LOG_Y = 140
TITLE_Y = 240
GIORNO_Y = 298
COND_LABEL_Y = 1160
COND_LINE_Y = 1198
COND_LEAD = 35


def FI(name, size):
    return ImageFont.truetype(os.path.join(FONTS_V2, name), size)


def FM(name, size):
    return ImageFont.truetype(os.path.join(FONTS_MONO, name), size)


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


# ---------------- base: scena + cuneo + velo + cornice ----------------
def gap_wedge_layer():
    """Segmento d'anello volutamente spento (l'ologramma si sta ancora
    scrivendo): banda scura morbida sull'arco alto-sinistra dell'anello
    piatto esterno."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = HOLO_CENTER
    box = [cx - RING_RX, cy - RING_RY, cx + RING_RX, cy + RING_RY]
    d.arc(box, start=WEDGE_ANGLES[0], end=WEDGE_ANGLES[1],
          fill=(6, 10, 16, 150), width=17)
    return lay.filter(ImageFilter.GaussianBlur(4))


def cond_veil_layer():
    """Velo scuro radente in basso a sinistra, per la leggibilita'
    della CONDIZIONE sulla scrivania della console."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([-260, 1020, 760, 1560], fill=(4, 6, 9, 120))
    return lay.filter(ImageFilter.GaussianBlur(60))


def make_base():
    img = Image.open(SCENE_SRC).convert("RGB").resize((W, H), Image.LANCZOS)
    img = img.convert("RGBA")
    img = Image.alpha_composite(img, gap_wedge_layer())
    img = Image.alpha_composite(img, cond_veil_layer())
    d = ImageDraw.Draw(img)
    d.rectangle([FRAME_INSET, FRAME_INSET, W - FRAME_INSET, H - FRAME_INSET],
                outline=FRAME + (255,), width=2)
    return img.convert("RGB")


# ---------------- layer testuali (condivisi con l'animazione) ----------------
def strip_layer(chars=None):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FM("JetBrainsMono-SemiBold.ttf", 23)
    full = STRIP_LEFT_A + " " + STRIP_LEFT_B
    if chars is None:
        x = tracked(d, MARGIN, STRIP_Y, STRIP_LEFT_A, f, ACCENT + (255,),
                    tracking=3)
        tracked(d, x + 6, STRIP_Y, STRIP_LEFT_B, f, MUTED + (255,), tracking=3)
    else:
        show = full[:chars]
        na = len(STRIP_LEFT_A)
        a_part = show[:na]
        b_part = show[na + 1:] if len(show) > na + 1 else ""
        x = MARGIN
        if a_part:
            x = tracked(d, MARGIN, STRIP_Y, a_part, f, ACCENT + (255,),
                        tracking=3)
        if b_part:
            tracked(d, x + 6, STRIP_Y, b_part, f, MUTED + (255,), tracking=3)
    return lay


def log_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FI("Inter-SemiBold.ttf", 70)
    d.text((MARGIN, LOG_Y), LOG_LINE, font=f, fill=INK + (255,))
    return lay


def title_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FI("Inter-SemiBold.ttf", 38)
    d.text((MARGIN, TITLE_Y), TITLE, font=f, fill=INK + (255,))
    return lay


def giorno_layer(chars=None):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = FM("JetBrainsMono-SemiBold.ttf", 22)
    show = GIORNO_LINE if chars is None else GIORNO_LINE[:chars]
    if show:
        tracked(d, MARGIN, GIORNO_Y, show, f, MUTED + (255,), tracking=3)
    return lay


def cond_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fl = FM("JetBrainsMono-SemiBold.ttf", 20)
    tracked(d, MARGIN, COND_LABEL_Y, COND_LABEL, fl, INK + (255,), tracking=3)
    fc = FM("JetBrainsMono-Regular.ttf", 21)
    lines = wrap(d, COND_LINE, fc, COND_W)
    for i, ln in enumerate(lines):
        d.text((MARGIN, COND_LINE_Y + i * COND_LEAD), ln, font=fc,
               fill=MUTED + (255,))
    return lay, lines


def build_static():
    img = make_base().convert("RGBA")
    img = Image.alpha_composite(img, strip_layer())
    img = Image.alpha_composite(img, log_layer())
    img = Image.alpha_composite(img, title_layer())
    img = Image.alpha_composite(img, giorno_layer())
    cond, lines = cond_layer()
    img = Image.alpha_composite(img, cond)
    img = img.convert("RGB")
    out = os.path.join(BASE, "slide-1.jpg")
    img.save(out, quality=95)
    print("slide-1.jpg salvata (COPERTINA DI SCENA)")
    geo_path = os.path.join(BASE, "anim_geometry.json")
    geo = json.load(open(geo_path)) if os.path.exists(geo_path) else {}
    geo["cover_scena"] = {
        "holo_center": list(HOLO_CENTER),
        "column_x": COLUMN_X,
        "cursor_center": list(CURSOR_CENTER),
        "ring_rx": RING_RX, "ring_ry": RING_RY,
        "strip_y": STRIP_Y, "log_y": LOG_Y, "title_y": TITLE_Y,
        "giorno_y": GIORNO_Y,
        "cond_label_y": COND_LABEL_Y, "cond_line_y": COND_LINE_Y,
        "cond_lines": lines,
    }
    with open(geo_path, "w") as fh:
        json.dump(geo, fh, indent=1)
    print("anim_geometry.json aggiornato (chiave 'cover_scena')")
    return img


if __name__ == "__main__":
    build_static()
