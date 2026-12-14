"""Build delle slide di Notizie #001 «Il conto» (1080x1350 PNG).

Legge slide.json (testi approvati da Cassius) e disegna le slide nel sistema
visivo della testata (manuale §8): fondo #121212, testo #E6E6E6, un solo
accento #00BFFF razionato, Inter + JetBrains Mono (font OFL in kit/fonts).
Le scene sono disegnate a vettori: nessuna immagine generata (§12).

La firma (slide «FIRMA» del json) entra nella zona bassa della chiusura
IL PROMPT, che per §6.3 è l'ultima slide: il carosello esce in 7 slide.

Uso:  python3 kit/notizie-001/build.py [--marchio percorso/nexus-mark-cyan.png]
Esce: kit/notizie-001/slide/slide-N.png  e  contrasti verificati a terminale.
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

QUI = Path(__file__).resolve().parent
FONTS = QUI.parent / "fonts"
OUT = QUI / "slide"

W, H = 1080, 1350
BG, INK, ACC, MUT = (18, 18, 18), (230, 230, 230), (0, 191, 255), (184, 194, 200)
FRAME, DIM = (46, 46, 46), (70, 78, 84)
M, BODY_W, HEADER_Y, PROG_Y, INSET = 90, 900, 100, 1240, 54


def F(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def segs(text):
    """'a *b* c' -> [(a, INK), (b, ACC), (c, INK)]"""
    out = []
    for i, part in enumerate(re.split(r"\*", text)):
        if part:
            out.append((part, ACC if i % 2 else INK))
    return out


def plain(text):
    return text.replace("*", "")


def wrap_rich(d, segments, font, max_w):
    words = [(w, c) for t, c in segments for w in t.split()]
    sp = d.textlength(" ", font=font)
    lines, cur, cw = [], [], 0
    for w, c in words:
        ww = d.textlength(w, font=font)
        add = ww if not cur else ww + sp
        if cur and cw + add > max_w:
            lines.append(cur)
            cur, cw = [(w, c)], ww
        else:
            cur.append((w, c))
            cw += add
    if cur:
        lines.append(cur)
    return lines


def draw_rich(d, x, y, text, font, max_w, lead, base=INK):
    sp = d.textlength(" ", font=font)
    sg = [(t, base if c == INK else c) for t, c in segs(text)]
    for line in wrap_rich(d, sg, font, max_w):
        cx = x
        for w, c in line:
            d.text((cx, y), w, font=font, fill=c)
            cx += d.textlength(w, font=font) + sp
        y += lead
    return y


def tracked(d, x, y, text, font, fill, tr=3):
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + tr
    return x


def tracked_w(d, text, font, tr=3):
    return d.textlength(text, font=font) + tr * (len(text) - 1)


def base(n, tot, codice, rubrica, glow=(9, 38, 60), header=True):
    img = Image.new("RGB", (W, H), BG)
    g = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(g).ellipse([-260, -420, 1340, 420], fill=glow)
    g = g.filter(ImageFilter.GaussianBlur(180))
    img = Image.blend(img, Image.fromarray(__import__("numpy").maximum(
        __import__("numpy").asarray(img), __import__("numpy").asarray(g))), 1.0)
    d = ImageDraw.Draw(img)
    if not header:
        return img, d
    d.rectangle([INSET, INSET, W - INSET, H - INSET], outline=FRAME, width=2)
    f = F("JetBrainsMono-Medium.ttf", 23)
    x = tracked(d, M, HEADER_Y, rubrica, f, ACC)
    tracked(d, x + 6, HEADER_Y, "· " + codice, f, MUT)
    r = f"NEXUS 0.01 · {n}/{tot}"
    tracked(d, W - M - tracked_w(d, r, f), HEADER_Y, r, f, MUT)
    d.line([(M, PROG_Y), (W - M, PROG_Y)], fill=FRAME, width=2)
    d.line([(M, PROG_Y), (M + (W - 2 * M) * n // tot, PROG_Y)], fill=ACC, width=2)
    return img, d


def rule(d, y):
    d.rectangle([M, y, M + 110, y + 6], fill=ACC)


# ---------- elementi disegnati ----------
def rack(d, x0, y0, x1, y1, leds=True, col=(34, 38, 42)):
    d.rectangle([x0, y0, x1, y1], fill=col, outline=(52, 58, 64), width=2)
    step = max(18, (y1 - y0) // 14)
    for y in range(y0 + step, y1 - 6, step):
        d.line([(x0 + 8, y), (x1 - 8, y)], fill=(44, 50, 56), width=2)
        if leds:
            d.ellipse([x1 - 20, y - step // 2 - 3, x1 - 14, y - step // 2 + 3], fill=(0, 70, 96))


def receipt(d, x, y, w, h, col=(214, 214, 210)):
    pts = [(x, y), (x + w, y), (x + w, y + h)]
    teeth = 6
    for i in range(teeth, -1, -1):
        px = x + w * i / teeth
        pts.append((px, y + h - (6 if i % 2 else 0)))
    d.polygon(pts, fill=col)
    for i in range(4):
        ly = y + 10 + i * (h - 26) / 4
        d.line([(x + 6, ly), (x + w - (14 if i % 2 else 6), ly)], fill=(150, 150, 146), width=2)


def corridor(img):
    """Corridoio di data center al buio con un piccolo scontrino su un rack (§6.1)."""
    d = ImageDraw.Draw(img)
    vx, vy = 620, 560
    d.polygon([(INSET, H - INSET), (W - INSET, H - INSET), (vx + 40, vy + 40), (vx - 40, vy + 40)], fill=(14, 15, 16))
    for side in (-1, 1):
        for k in range(7, -1, -1):
            t = 0.28 + k * 0.1
            xa = vx + side * (60 + 520 * t)
            xb = vx + side * (60 + 520 * (t + 0.09))
            ya, yb = vy - 340 * t, vy + 300 * t
            yc, yd = vy - 340 * (t + 0.09), vy + 300 * (t + 0.09)
            poly = [(xa, ya), (xb, yc), (xb, yd), (xa, yb)]
            shade = 22 + k * 3
            d.polygon(poly, fill=(shade, shade + 3, shade + 6), outline=(40, 46, 52))
            for j in range(1, 9):
                fy = j / 9
                y1, y2 = ya + (yb - ya) * fy, yc + (yd - yc) * fy
                d.line([(xa, y1), (xb, y2)], fill=(34, 40, 46), width=1)
                lx = xa + (xb - xa) * 0.82
                ly = y1 + (y2 - y1) * 0.82 - 6
                d.ellipse([lx - 2, ly - 2, lx + 2, ly + 2], fill=(0, 64 + k * 6, 92 + k * 8))
    # scontrino piccolo sul rack più vicino a destra: il dettaglio al secondo sguardo
    receipt(d, 905, 610, 46, 74)
    g = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(g).ellipse([860, 560, 1000, 740], fill=(26, 40, 46))
    g = g.filter(ImageFilter.GaussianBlur(40))
    import numpy as np
    return Image.fromarray(np.maximum(np.asarray(img), np.asarray(g)))


def lens(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=5)
    d.line([(cx + r * 0.7, cy + r * 0.7), (cx + r * 1.5, cy + r * 1.5)], fill=col, width=9)


# ---------- slide ----------
def s_cover(s, n, tot, rub):
    img, _ = base(n, tot, s["codice"], rub, glow=(10, 42, 66), header=False)
    img = corridor(img)
    d = ImageDraw.Draw(img)
    # velo scuro in basso per il titolo
    import numpy as np
    a = np.asarray(img).astype(float)
    ramp = np.clip((np.arange(H) - 560) / 380, 0, 0.82)[:, None, None]
    a = a * (1 - ramp) + np.array(BG) * ramp
    img = Image.fromarray(a.astype("uint8"))
    d = ImageDraw.Draw(img)
    d.rectangle([INSET, INSET, W - INSET, H - INSET], outline=FRAME, width=2)
    f = F("JetBrainsMono-Medium.ttf", 23)
    x = tracked(d, M, HEADER_Y, rub, f, ACC)
    tracked(d, x + 6, HEADER_Y, "· " + s["codice"], f, MUT)
    r = f"NEXUS 0.01 · {n}/{tot}"
    tracked(d, W - M - tracked_w(d, r, f), HEADER_Y, r, f, MUT)
    d.line([(M, PROG_Y), (W - M, PROG_Y)], fill=FRAME, width=2)
    d.line([(M, PROG_Y), (M + (W - 2 * M) * n // tot, PROG_Y)], fill=ACC, width=2)
    rule(d, 745)
    y = 780
    for parte in re.split(r"(?<=\.) ", s["titolo"]):
        y = draw_rich(d, M, y, parte, F("Inter-Bold.ttf", 70), BODY_W, 80)
    draw_rich(d, M, y + 18, s["sottotitolo"], F("Inter-Regular.ttf", 36), BODY_W, 48, base=MUT)
    return img


def s_fatto(s, n, tot, rub):
    img, d = base(n, tot, s["codice"], rub)
    # a sinistra il chatbot «0 €», a destra i rack con lo scontrino
    d.rounded_rectangle([M, 230, 470, 470], radius=28, outline=MUT, width=3)
    d.polygon([(150, 470), (190, 470), (150, 515)], fill=MUT)
    d.text((280, 350), "0 €", font=F("Inter-Bold.ttf", 96), fill=INK, anchor="mm")
    for i, x in enumerate((600, 740, 880)):
        rack(d, x, 210 + i * 8, x + 110, 520)
    receipt(d, 905, 300, 46, 74)
    d.text((M, 545), "per te", font=F("JetBrainsMono-Medium.ttf", 26), fill=MUT)
    d.text((600, 545), "per chi costruisce", font=F("JetBrainsMono-Medium.ttf", 26), fill=MUT)
    rule(d, 610)
    draw_rich(d, M, 660, s["corpo"], F("Inter-SemiBold.ttf", 46), BODY_W, 62)
    return img


def s_numero(s, n, tot, rub):
    img, d = base(n, tot, s["codice"], rub)
    d.text((M, 190), plain(s["numero"]), font=F("Inter-Bold.ttf", 230), fill=ACC)
    draw_rich(d, M, 450, s["corpo"], F("Inter-SemiBold.ttf", 48), BODY_W, 60)
    # barre: militare misurata (piena), AI prevista (tratteggiata, 95%)
    fl = F("JetBrainsMono-Medium.ttf", 26)
    y0, bw, bh = 610, BODY_W, 70
    d.text((M, y0), "Spesa militare 2025 · misurata", font=fl, fill=MUT)
    d.rectangle([M, y0 + 44, M + bw, y0 + 44 + bh], fill=(120, 128, 134))
    y1 = y0 + 170
    d.text((M, y1), "Spesa AI 2026 · prevista", font=fl, fill=MUT)
    w95 = int(bw * 2746 / 2887)
    d.rectangle([M, y1 + 44, M + w95, y1 + 44 + bh], outline=ACC, width=4)
    for x in range(M + 12, M + w95 - 10, 34):
        d.line([(x, y1 + 44 + bh - 6), (x + 22, y1 + 50)], fill=(0, 96, 130), width=3)
    draw_rich(d, M, 1010, s["fonte"], F("Inter-Regular.ttf", 28), BODY_W, 38, base=MUT)
    return img


def catena(d):
    """Quattro anelli attraversati dal denaro; i capannoni, il più grande, in luce."""
    nomi = ("investitori", "capannoni", "aziende", "utenti")
    xs, cy = (190, 420, 650, 880), 300
    d.line([(xs[0] + 36, cy), (xs[1] - 60, cy)], fill=ACC, width=5)
    d.polygon([(xs[1] - 72, cy - 13), (xs[1] - 50, cy), (xs[1] - 72, cy + 13)], fill=ACC)
    d.line([(xs[1] + 48, cy), (xs[2] - 36, cy)], fill=(0, 110, 150), width=4)
    for x in range(xs[2] + 36, xs[3] - 36, 18):
        d.line([(x, cy), (x + 9, cy)], fill=DIM, width=3)
    d.text(((xs[2] + xs[3]) / 2, cy - 30), "forse", font=F("JetBrainsMono-Medium.ttf", 22), fill=MUT, anchor="mm")
    fl = F("JetBrainsMono-Medium.ttf", 24)
    for x, nome in zip(xs, nomi):
        r = 48 if nome == "capannoni" else 36
        if nome == "capannoni":
            d.ellipse([x - r, cy - r, x + r, cy + r], fill=ACC)
        else:
            d.ellipse([x - r, cy - r, x + r, cy + r], fill=BG, outline=MUT, width=5)
        d.text((x, cy + 80), nome, font=fl, fill=ACC if nome == "capannoni" else MUT, anchor="mm")


def s_righe(s, n, tot, rub, title=None):
    img, d = base(n, tot, s["codice"], rub)
    y = 220
    if s["codice"] == "IL PUNTO ECONOMICO":
        catena(d)
        y = 410
    if s.get("corpo"):
        y = draw_rich(d, M, y, s["corpo"], F("Inter-SemiBold.ttf", 46), BODY_W, 60) + 40
    rule(d, y)
    y += 50
    for r in s["righe"]:
        if " — " in r:
            lab, txt = r.split(" — ", 1)
            d.rectangle([M, y + 20, M + 24, y + 24], fill=ACC)
            tracked(d, M + 46, y + 6, plain(lab), F("JetBrainsMono-Medium.ttf", 28), MUT, tr=2)
            y = draw_rich(d, M + 46, y + 52, txt, F("Inter-SemiBold.ttf", 42), BODY_W - 46, 54) + 34
        else:
            y = draw_rich(d, M, y, r, F("Inter-SemiBold.ttf", 42), BODY_W, 54) + 20
    if s.get("fonte"):
        draw_rich(d, M, 1185, s["fonte"], F("Inter-Regular.ttf", 26), BODY_W, 34, base=MUT)
    return img


def s_nonso(s, n, tot, rub):
    img, d = base(n, tot, s["codice"], rub)
    y = draw_rich(d, M, 210, s["corpo"], F("Inter-SemiBold.ttf", 46), BODY_W, 60) + 50
    tw, gap = 280, 30
    for i, r in enumerate(s["righe"]):
        lab, txt = r.split(" — ", 1)
        x = M + i * (tw + gap)
        if i < 2:
            d.rectangle([x, y, x + tw, y + 260], fill=(40, 46, 52))
            cx, cy = x + tw / 2, y + 130
            if i == 0:  # misura: segno di spunta
                d.line([(cx - 50, cy), (cx - 12, cy + 40), (cx + 55, cy - 45)], fill=INK, width=12)
            else:       # ipotesi: condizione «se»
                d.text((cx, cy), "se\u2026", font=F("Inter-Bold.ttf", 90), fill=INK, anchor="mm")
        else:
            for k in range(0, tw, 24):
                d.line([(x + k, y), (x + min(k + 12, tw), y)], fill=ACC, width=3)
                d.line([(x + k, y + 260), (x + min(k + 12, tw), y + 260)], fill=ACC, width=3)
            for k in range(0, 260, 24):
                d.line([(x, y + k), (x, y + min(k + 12, 260))], fill=ACC, width=3)
                d.line([(x + tw, y + k), (x + tw, y + min(k + 12, 260))], fill=ACC, width=3)
            d.text((x + tw / 2, y + 130), "?", font=F("Inter-Bold.ttf", 140), fill=ACC, anchor="mm")
        tracked(d, x, y + 290, plain(lab), F("JetBrainsMono-Medium.ttf", 26), ACC if i == 2 else MUT, tr=2)
        draw_rich(d, x, y + 334, plain(txt), F("Inter-Regular.ttf", 30), tw, 40)
    return img


def s_strumento(s, n, tot, rub):
    img, d = base(n, tot, s["codice"], rub)
    y = draw_rich(d, M, 220, s["corpo"], F("Inter-SemiBold.ttf", 48), BODY_W, 62) + 70
    for i, r in enumerate(s["righe"]):
        lens(d, M + 50, y + 50, 40, ACC)
        cx, cy = M + 50, y + 50
        if i == 0:
            for k in range(4):
                a = -20 + k * 10
                d.rectangle([cx - 18 + (k % 2) * 30, cy - 18 + (k // 2) * 30, cx - 12 + (k % 2) * 30, cy - 12 + (k // 2) * 30], fill=ACC)
        elif i == 1:
            d.rectangle([cx - 18, cy - 14, cx + 18, cy + 16], outline=ACC, width=3)
            d.line([(cx - 18, cy - 5), (cx + 18, cy - 5)], fill=ACC, width=3)
        else:
            d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=ACC, width=3)
            d.text((cx, cy), "\u20ac", font=F("Inter-Bold.ttf", 22), fill=ACC, anchor="mm")
        draw_rich(d, M + 170, y + 22, r, F("Inter-SemiBold.ttf", 44), BODY_W - 170, 56)
        y += 210
    return img


def s_prompt(s, firma, fonti, n, tot, rub, marchio):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([INSET, INSET, W - INSET, H - INSET], outline=FRAME, width=2)
    f = F("JetBrainsMono-Medium.ttf", 25)
    x0 = M
    if marchio:
        mk = Image.open(marchio).convert("RGBA")
        mk.thumbnail((40, 40))
        img.paste(mk, (M, HEADER_Y - 6), mk)
        x0 = M + 56
        wm = Image.open(marchio).convert("RGBA")
        wm.thumbnail((520, 520))
        alpha = wm.split()[3].point(lambda v: int(v * 0.075))
        wm.putalpha(alpha)
        img.paste(wm, ((W - wm.width) // 2, 640 - wm.height // 2), wm)
        d = ImageDraw.Draw(img)
    x = tracked(d, x0, HEADER_Y, "CANALE APERTO", f, ACC)
    tracked(d, x + 16, HEADER_Y, "— " + rub, f, MUT)
    r = f"NEXUS 0.01 · {n}/{tot}"
    tracked(d, W - M - tracked_w(d, r, f), HEADER_Y, r, f, MUT)
    fq = F("Inter-SemiBold.ttf", 52)
    d.text((M, 470), ">", font=fq, fill=ACC)
    lines = wrap_rich(d, [(plain(s["corpo"]), ACC)], fq, BODY_W - 200)
    y = 470
    for i, line in enumerate(lines):
        t = " ".join(w for w, _ in line)
        d.text((M + 50, y), t, font=fq, fill=ACC)
        if i == len(lines) - 1:
            cx = M + 50 + d.textlength(t, font=fq) + 12
            d.rectangle([cx, y + 8, cx + 26, y + 62], fill=ACC)
        y += 68
    fi = F("Inter-Regular.ttf", 32)
    y += 40
    d.text((M, y), ">", font=fi, fill=ACC)
    draw_rich(d, M + 36, y, s["righe"][0], fi, BODY_W - 36, 42, base=MUT)
    # zona bassa: firma compatta, tre righe sopra la barra
    fm = F("JetBrainsMono-Medium.ttf", 18)
    yb = 1040
    for line in firma:
        yb = draw_rich(d, M, yb, line, fm, BODY_W, 28, base=MUT) + 10
    d.line([(M, PROG_Y), (W - M, PROG_Y)], fill=FRAME, width=2)
    d.line([(M, PROG_Y), (W - M, PROG_Y)], fill=ACC, width=2)
    return img


def main():
    marchio = None
    if "--marchio" in sys.argv:
        marchio = sys.argv[sys.argv.index("--marchio") + 1]
    data = json.loads((QUI / "slide.json").read_text(encoding="utf-8"))
    rub = data["rubrica"]
    slides = [s for s in data["slides"] if s["codice"] != "FIRMA"]
    firma_s = next((s for s in data["slides"] if s["codice"] == "FIRMA"), None)
    tot = len(slides)
    firma = []
    if firma_s:
        if firma_s["corpo"]:
            firma.append(plain(firma_s["corpo"]))
        firma.extend(plain(r) for r in firma_s["righe"])
    OUT.mkdir(exist_ok=True)
    for i, s in enumerate(slides, 1):
        c = s["codice"]
        if c == "COPERTINA":
            img = s_cover(s, i, tot, rub)
        elif c == "IL FATTO":
            img = s_fatto(s, i, tot, rub)
        elif c == "IL NUMERO":
            img = s_numero(s, i, tot, rub)
        elif c == "IL NON-SO":
            img = s_nonso(s, i, tot, rub)
        elif c == "LO STRUMENTO":
            img = s_strumento(s, i, tot, rub)
        elif c == "IL PROMPT":
            img = s_prompt(s, firma, None, i, tot, rub, marchio)
        else:
            img = s_righe(s, i, tot, rub)
        img.save(OUT / f"slide-{i}.png", optimize=True)
    for nome, a, b, soglia in (("testo", INK, BG, 7), ("grigio", MUT, BG, 4.5), ("accento", ACC, BG, 3)):
        print(f"contrasto {nome}: {contrast(a, b):.2f}:1 (soglia {soglia}) {'OK' if contrast(a, b) >= soglia else 'NO'}")
    print(f"{tot} slide in {OUT}" + ("" if marchio else " — marchio Nexus assente: passa --marchio brand/nexus-mark-cyan.png"))


if __name__ == "__main__":
    main()
