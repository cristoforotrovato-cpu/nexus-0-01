"""Build delle slide di Notizie #001 «Il conto» (1080x1350 PNG), formato «Muse».

Formato scelto dal Direttore il 14/12/2026 (riferimento: il post fatto con Muse):
fondo a sfumatura blu notte -> nero, cornice sottile, intestazione mono spaziata,
trattino ciano + titolo grande in Inter Bold, contenuto sotto; barre piene
#00557A con bordo ciano; chiusura CANALE APERTO con l'icona Nexus nella strip e
in filigrana al centro.

Testi: slide.json (approvati da Cassius, verdetto r3). Font OFL in kit/fonts.
Icona: brand/nexus-mark-cyan.png (monocromatica, dall'icona ufficiale Instagram).
La firma (slide «FIRMA» del json) entra nella zona bassa della chiusura (§6.3):
il carosello esce in 7 slide.

Uso:  python3 kit/notizie-001/build.py [--copertina sfondo.png]
Esce: kit/notizie-001/slide/slide-N.png e i contrasti verificati a terminale.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

QUI = Path(__file__).resolve().parent
ROOT = QUI.parent.parent
FONTS = QUI.parent / "fonts"
MARCHIO = ROOT / "brand" / "nexus-mark-cyan.png"
OUT = QUI / "slide"

W, H = 1080, 1350
TOP, BG = (11, 31, 48), (0, 0, 0)
INK, ACC, MUT = (232, 232, 232), (0, 191, 255), (184, 194, 200)
FRAME, TRACK = (42, 46, 50), (48, 52, 56)
BAR, DIM = (0, 85, 122), (90, 98, 104)
M, BODY_W, INSET, HEADER_Y, PROG_Y = 90, 900, 55, 104, 1240
FONDO_MAX = 1195  # il contenuto finisce qui, sopra la barra di avanzamento


def F(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


BOLD = lambda s: F("Inter-Bold.ttf", s)
SEMI = lambda s: F("Inter-SemiBold.ttf", s)
REG = lambda s: F("Inter-Regular.ttf", s)
MONO = lambda s: F("JetBrainsMono-Medium.ttf", s)


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def plain(t):
    return t.replace("*", "")


# ---------- testo ----------
_D = ImageDraw.Draw(Image.new("RGB", (8, 8)))


def segs(text, base):
    return [(p, ACC if i % 2 else base) for i, p in enumerate(re.split(r"\*", text)) if p]


def wrap(text, font, max_w, base=INK):
    words = [(w, c) for t, c in segs(text, base) for w in t.split()]
    sp = _D.textlength(" ", font=font)
    lines, cur, cw = [], [], 0
    for w, c in words:
        ww = _D.textlength(w, font=font)
        add = ww if not cur else ww + sp
        if cur and cw + add > max_w:
            lines.append(cur)
            cur, cw = [(w, c)], ww
        else:
            cur.append((w, c))
            cw += add
    if cur:
        lines.append(cur)
    # niente parola orfana sull'ultima riga
    if len(lines) > 1 and len(lines[-1]) == 1 and len(lines[-2]) > 2:
        lines[-1].insert(0, lines[-2].pop())
    return lines


def draw_lines(d, x, y, lines, font, lead):
    sp = _D.textlength(" ", font=font)
    for line in lines:
        cx = x
        for w, c in line:
            d.text((cx, y), w, font=font, fill=c)
            cx += _D.textlength(w, font=font) + sp
        y += lead
    return y


def tracked(d, x, y, text, font, fill, tr=4):
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += _D.textlength(ch, font=font) + tr
    return x


def tracked_w(text, font, tr=4):
    return _D.textlength(text, font=font) + tr * (len(text) - 1)


# ---------- blocchi: (altezza, disegno) ----------
def b_text(text, font, lead, base=INK, width=BODY_W, x=M):
    lines = wrap(text, font, width, base)
    return lead * len(lines), lambda d, y: draw_lines(d, x, y, lines, font, lead)


def b_gap(h):
    return h, lambda d, y: None


def b_label(text, fill=MUT, size=25):
    f = MONO(size)
    return size + 18, lambda d, y: tracked(d, M, y, text.upper(), f, fill)


def b_rule():
    return 52, lambda d, y: d.rectangle([M, y, M + 110, y + 6], fill=ACC)


def b_bar(label, valore, frac, prevista):
    f, fv = MONO(25), SEMI(58)

    def draw(d, y):
        tracked(d, M, y + 18, label, f, MUT)
        d.text((W - M, y + 34), valore, font=fv, fill=INK, anchor="rm")
        x1 = M + int(BODY_W * frac)
        top, bot = y + 72, y + 140
        if prevista:  # previsione: tratteggio ciano, nessun riempimento pieno
            for x in range(M, x1, 26):
                d.line([(x, top), (min(x + 14, x1), top)], fill=ACC, width=3)
                d.line([(x, bot), (min(x + 14, x1), bot)], fill=ACC, width=3)
            d.line([(M, top), (M, bot)], fill=ACC, width=3)
            for x in range(M + 14, x1 - 8, 30):
                d.line([(x, bot - 8), (x + 26, top + 8)], fill=(0, 92, 128), width=3)
        else:
            d.rectangle([M, top, x1, bot], fill=BAR, outline=FRAME)
        d.line([(x1, top), (x1, bot)], fill=ACC, width=4)
    return 160, draw


# ---------- fondo, cornice, intestazione ----------
def fondo():
    t = np.clip(np.arange(H) / 760.0, 0, 1)[:, None, None]
    a = np.array(TOP) * (1 - t) + np.array(BG) * t
    return Image.fromarray(np.repeat(a, W, axis=1).astype("uint8"))


def cornice(img, n, tot, codice, rub, chiusura=False):
    d = ImageDraw.Draw(img)
    d.rectangle([INSET, INSET, W - INSET, H - INSET], outline=FRAME, width=2)
    r = f"NEXUS 0.01 · {n}/{tot}"
    sx = re.sub(r"^(IL|LO|LA) ", "", codice).replace(" ", "_")
    sinistra = ("CANALE APERTO — " + rub) if chiusura else (rub + " · " + sx)
    size = 27
    while size > 20 and (62 if chiusura else 0) + tracked_w(sinistra, MONO(size)) + 60 + tracked_w(r, MONO(size)) > W - 2 * M:
        size -= 1
    f = MONO(size)
    x = M
    if chiusura:
        mk = Image.open(MARCHIO).convert("RGBA")
        mk.thumbnail((48, 48), Image.LANCZOS)
        img.paste(mk, (M, HEADER_Y - 10), mk)
        x = M + 62
        x = tracked(d, x, HEADER_Y, "CANALE APERTO", f, ACC)
        tracked(d, x + 18, HEADER_Y, "— " + rub, f, MUT)
    else:
        x = tracked(d, x, HEADER_Y, rub, f, ACC)
        tracked(d, x + 6, HEADER_Y, "· " + sx, f, MUT)
    tracked(d, W - M - tracked_w(r, f), HEADER_Y, r, f, MUT)
    d.line([(M, PROG_Y), (W - M, PROG_Y)], fill=TRACK, width=2)
    d.line([(M, PROG_Y), (M + (W - 2 * M) * n // tot, PROG_Y)], fill=ACC, width=3)
    return d


def impagina(img, blocchi, top=430):
    """Trattino + blocchi; se non ci stanno, il blocco sale (mai sopra y=230)."""
    d = ImageDraw.Draw(img)
    tot_h = sum(h for h, _ in blocchi)
    y = max(230, min(top, FONDO_MAX - tot_h))
    for h, draw in blocchi:
        draw(d, y)
        y += h
    return y


def titolo(text):
    return b_text(text, BOLD(74), 82)


# ---------- copertina: corridoio di data center, scontrino sul rack ----------
def corridoio(img):
    d = ImageDraw.Draw(img)
    vx, vy = 560, 640
    d.polygon([(INSET, H), (W, H), (vx + 40, vy + 40), (vx - 40, vy + 40)], fill=(8, 10, 12))
    for side in (-1, 1):
        for k in range(7, -1, -1):
            t = 0.3 + k * 0.11
            xa, xb = vx + side * (50 + 560 * t), vx + side * (50 + 560 * (t + 0.1))
            ya, yb = vy - 380 * t, vy + 340 * t
            yc, yd = vy - 380 * (t + 0.1), vy + 340 * (t + 0.1)
            shade = 16 + k * 3
            d.polygon([(xa, ya), (xb, yc), (xb, yd), (xa, yb)], fill=(shade, shade + 4, shade + 8), outline=(34, 42, 50))
            for j in range(1, 12):
                fy = j / 12
                y1, y2 = ya + (yb - ya) * fy, yc + (yd - yc) * fy
                d.line([(xa, y1), (xb, y2)], fill=(28, 36, 44), width=1)
                for q in (0.55, 0.8):
                    lx, ly = xa + (xb - xa) * q, y1 + (y2 - y1) * q - 7
                    d.ellipse([lx - 2, ly - 2, lx + 2, ly + 2], fill=(0, 90 + k * 12, 130 + k * 14))
    # striscia di luce a terra, lato sinistro
    d.line([(INSET, 1180), (vx - 60, vy + 60)], fill=(0, 120, 170), width=5)
    # scontrino sul rack in primo piano a destra, in luce
    x, y, w, h = 838, 960, 70, 120
    g = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(g).ellipse([x - 90, y - 110, x + w + 90, y + h + 60], fill=(40, 70, 90))
    img = Image.fromarray(np.maximum(np.asarray(img), np.asarray(g.filter(ImageFilter.GaussianBlur(50)))))
    d = ImageDraw.Draw(img)
    d.rectangle([x + 20, y - 10, x + 50, y + 6], fill=(150, 156, 160))  # nastro
    pts = [(x, y), (x + w, y)] + [(x + w * i / 7, y + h - (7 if i % 2 else 0)) for i in range(7, -1, -1)]
    d.polygon(pts, fill=(226, 226, 220))
    for i in range(6):
        ly = y + 14 + i * (h - 30) / 6
        d.line([(x + 8, ly), (x + w - (20 if i % 2 else 8), ly)], fill=(150, 150, 146), width=2)
    return img


def s_cover(s, n, tot, rub, sfondo):
    img = fondo()
    if sfondo:
        bgimg = Image.open(sfondo).convert("RGB").resize((W, H), Image.LANCZOS)
        img = bgimg
    else:
        img = corridoio(img)
    # velo: scuro in alto a sinistra dove sta il testo
    a = np.asarray(img).astype(float)
    xs = np.clip((np.arange(W) - 380) / 520, 0, 1)[None, :]
    ys = np.clip((np.arange(H) - 840) / 260, 0, 1)[:, None]
    lo = 0.32 if sfondo else 0.15  # la foto resta leggibile anche dietro il titolo
    keep = np.maximum(xs, ys) * (1 - lo) + lo
    a = a * keep[..., None]
    img = Image.fromarray(a.astype("uint8"))
    cornice(img, n, tot, s["codice"], rub)
    d = ImageDraw.Draw(img)
    num, resto = re.match(r"\*(.+?)\*\s*(.*)", s["titolo"]).groups()
    riga1, _, riga2 = resto.partition(". ")
    d.rectangle([M, 250, M + 110, 256], fill=ACC)
    d.text((M - 8, 285), num, font=BOLD(220), fill=ACC)
    y = draw_lines(d, M, 545, wrap(riga1 + ".", BOLD(50), 760), BOLD(50), 60)
    y = draw_lines(d, M, y + 10, wrap(riga2, SEMI(44), 760), SEMI(44), 56)
    draw_lines(d, M, y + 22, wrap(s["sottotitolo"], REG(34), 700, MUT), REG(34), 46)
    return img


def s_fatto(s, n, tot, rub):
    img = fondo()
    cornice(img, n, tot, s["codice"], rub)
    bl = [b_rule(), titolo("Il fatto."), b_gap(24), b_text(s["corpo"], REG(38), 58), b_gap(40)]
    f = SEMI(52)
    for lab, val in (("PER TE", "0 €"), ("PER CHI COSTRUISCE", "2.746 mld $ previsti")):
        bl.append(b_label(lab))
        bl.append(b_text(val, f, 66, base=ACC if lab == "PER TE" else INK))
        bl.append(b_gap(14))
    impagina(img, bl)
    return img


def s_numero(s, n, tot, rub):
    img = fondo()
    cornice(img, n, tot, s["codice"], rub)
    bl = [b_rule(),
          b_text(s["numero"], BOLD(170), 180),
          b_text(s["corpo"] + ".", BOLD(50), 60),
          b_gap(36),
          b_bar("SPESA AI · 2026 · PREVISTA", "2.746", 2746 / 2887, True),
          b_bar("SPESA MILITARE · 2025 · MISURATA", "2.887", 1.0, False),
          b_gap(6),
          b_text(s["fonte"], MONO(22), 32, base=MUT)]
    impagina(img, bl)
    return img


def s_punto(s, n, tot, rub):
    img = fondo()
    cornice(img, n, tot, s["codice"], rub)
    bl = [b_rule(), titolo("Il punto economico."), b_gap(26)]
    for r in s["righe"]:
        lab, txt = r.split(" — ", 1)
        bl += [b_label(plain(lab), fill=ACC), b_text(txt[0].upper() + txt[1:] + ".", REG(38), 52), b_gap(26)]
    bl.append(b_text(s["fonte"], MONO(22), 32, base=MUT))
    impagina(img, bl)
    return img


def s_nonso(s, n, tot, rub):
    img = fondo()
    cornice(img, n, tot, s["codice"], rub)
    tw, gap, th = 280, 30, 170

    def tasselli(d, y):
        for i, r in enumerate(s["righe"]):
            lab, txt = r.split(" — ", 1)
            x = M + i * (tw + gap)
            cx, cy = x + tw / 2, y + th / 2
            if i < 2:
                d.rectangle([x, y, x + tw, y + th], fill=BAR, outline=FRAME)
                d.line([(x + tw, y), (x + tw, y + th)], fill=ACC, width=4)
                if i == 0:
                    d.line([(cx - 40, cy), (cx - 10, cy + 32), (cx + 44, cy - 36)], fill=INK, width=10)
                else:
                    d.text((cx, cy), "se…", font=BOLD(72), fill=INK, anchor="mm")
            else:
                for k in range(0, tw, 24):
                    d.line([(x + k, y), (x + min(k + 12, tw), y)], fill=ACC, width=3)
                    d.line([(x + k, y + th), (x + min(k + 12, tw), y + th)], fill=ACC, width=3)
                for k in range(0, th, 24):
                    d.line([(x, y + k), (x, y + min(k + 12, th))], fill=ACC, width=3)
                    d.line([(x + tw, y + k), (x + tw, y + min(k + 12, th))], fill=ACC, width=3)
                d.text((cx, cy), "?", font=BOLD(110), fill=ACC, anchor="mm")
            tracked(d, x, y + th + 22, plain(lab), MONO(24), ACC if i == 2 else MUT, tr=3)
            draw_lines(d, x, y + th + 62, wrap(plain(txt), REG(28), tw), REG(28), 38)
    bl = [b_rule(), titolo("Il non-so."), b_gap(24), b_text(s["corpo"], REG(38), 56), b_gap(44), (th + 62 + 38 * 3, tasselli)]
    impagina(img, bl)
    return img


def s_strumento(s, n, tot, rub):
    img = fondo()
    cornice(img, n, tot, s["codice"], rub)
    bl = [b_rule(), titolo("Lo strumento."), b_gap(24), b_text(s["corpo"], REG(38), 56), b_gap(40)]
    for r in s["righe"]:
        num, txt = r.split(". ", 1)
        bl += [b_label(f"DOMANDA {int(num):02d}", fill=ACC), b_text(txt, SEMI(44), 56), b_gap(24)]
    impagina(img, bl)
    return img


def s_prompt(s, firma, n, tot, rub):
    img = fondo()
    wm = Image.open(MARCHIO).convert("RGBA").resize((640, 640), Image.LANCZOS)
    wm.putalpha(wm.split()[3].point(lambda v: int(v * 0.11)))
    img.paste(wm, ((W - 640) // 2, 330), wm)
    d = cornice(img, n, tot, s["codice"], rub, chiusura=True)
    fq = SEMI(54)
    lines = wrap(plain(s["corpo"]), fq, BODY_W - 70, base=ACC)
    y = 560 - 33 * (len(lines) - 1)
    d.text((M, y), ">", font=fq, fill=ACC)
    y = draw_lines(d, M + 50, y, lines, fq, 66)
    last = " ".join(w for w, _ in lines[-1])
    cx = M + 50 + _D.textlength(last, font=fq) + 14
    d.rectangle([cx, y - 58, cx + 26, y - 6], fill=ACC)
    fi = REG(34)
    y += 34
    d.text((M, y), ">", font=fi, fill=ACC)
    share = s["righe"][0]
    share = share[0].upper() + share[1:]
    draw_lines(d, M + 34, y, wrap(share, fi, BODY_W - 34, base=INK), fi, 46)
    # firma: tre righe, ancorate in basso
    fl = REG(21)
    righe = [wrap(r, fl, BODY_W, base=MUT) for r in firma]
    yb = FONDO_MAX - sum(len(r) for r in righe) * 34 - (len(righe) - 1) * 4
    for r in righe:
        yb = draw_lines(d, M, yb, r, fl, 34) + 4
    return img


def main():
    sfondo = sys.argv[sys.argv.index("--copertina") + 1] if "--copertina" in sys.argv else None
    if sfondo is None and (QUI / "copertina-sfondo.png").exists():
        sfondo = QUI / "copertina-sfondo.png"
    data = json.loads((QUI / "slide.json").read_text(encoding="utf-8"))
    rub = data["rubrica"]
    slides = [s for s in data["slides"] if s["codice"] != "FIRMA"]
    fs = next((s for s in data["slides"] if s["codice"] == "FIRMA"), None)
    firma = ([plain(fs["corpo"])] if fs and fs["corpo"] else []) + ([plain(r) for r in fs["righe"]] if fs else [])
    tot = len(slides)
    OUT.mkdir(exist_ok=True)
    for i, s in enumerate(slides, 1):
        c = s["codice"]
        if c == "COPERTINA":
            img = s_cover(s, i, tot, rub, sfondo)
        elif c == "IL FATTO":
            img = s_fatto(s, i, tot, rub)
        elif c == "IL NUMERO":
            img = s_numero(s, i, tot, rub)
        elif c == "IL PUNTO ECONOMICO":
            img = s_punto(s, i, tot, rub)
        elif c == "IL NON-SO":
            img = s_nonso(s, i, tot, rub)
        elif c == "LO STRUMENTO":
            img = s_strumento(s, i, tot, rub)
        elif c == "IL PROMPT":
            img = s_prompt(s, firma, i, tot, rub)
        else:
            raise SystemExit(f"slide senza disegno: {c}")
        img.save(OUT / f"slide-{i}.png", optimize=True)
    for nome, a, b, soglia in (("testo", INK, TOP, 7), ("grigio", MUT, TOP, 4.5), ("accento", ACC, TOP, 3)):
        v = contrast(a, b)
        print(f"contrasto {nome} sul fondo più chiaro: {v:.2f}:1 (soglia {soglia}) {'OK' if v >= soglia else 'NO'}")
    print(f"{tot} slide in {OUT}")


if __name__ == "__main__":
    main()
