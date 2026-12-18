"""Slide «Verifica»: l'ultima slide di ogni carosello, il ponte dal post al repo.

Dice a chi legge dove controllare ogni numero del post: il percorso esatto nel
repository e l'indice dei post raggiungibile dal link nel profilo. Stesso
formato visivo del kit Notizie #001 (1080x1350, blu notte -> nero, cornice
sottile, intestazione mono, trattino ciano, Inter Bold), font OFL in kit/fonts.

Uso:
    python3 pipeline/slide_verifica.py --rubrica "NOTIZIE #001" \
        --percorso paper/notizie/001-il-conto.md \
        --voce "il paper con ogni numero alla fonte" \
        --voce "il verdetto del revisore" --voce "l'errata pubblica" \
        --out kit/verifica/notizie-001.png

Controlla che il percorso esista nel repo e che il contrasto del testo sia
almeno 4.5:1 (WCAG AA); altrimenti si ferma senza scrivere.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "kit" / "fonts"
MARCHIO = ROOT / "brand" / "nexus-mark-cyan.png"
REPO = "github.com/cristoforotrovato-cpu/nexus-0-01"

W, H = 1080, 1350
TOP, BG = (11, 31, 48), (0, 0, 0)
INK, ACC, MUT = (232, 232, 232), (0, 191, 255), (184, 194, 200)
FRAME, BOX = (42, 46, 50), (14, 22, 30)
M, INSET = 90, 55


def F(nome, size):
    return ImageFont.truetype(str(FONTS / nome), size)


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrasto(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def a_capo(d, testo, font, larghezza):
    righe, riga = [], ""
    for parola in testo.split(" "):
        prova = f"{riga} {parola}".strip()
        if d.textlength(prova, font=font) <= larghezza:
            riga = prova
        else:
            righe.append(riga)
            riga = parola
    righe.append(riga)
    return righe


def a_capo_percorso(d, percorso, font, larghezza):
    """Spezza un percorso solo dopo una barra, così resta leggibile e copiabile."""
    righe, riga = [], ""
    for pezzo in percorso.replace("/", "/\x00").split("\x00"):
        if riga and d.textlength(riga + pezzo, font=font) > larghezza:
            righe.append(riga)
            riga = pezzo
        else:
            riga += pezzo
    righe.append(riga)
    return righe


def sfondo():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(round(TOP[i] * (1 - t) + BG[i] * t) for i in range(3)))
    d.rectangle([INSET, INSET, W - INSET, H - INSET], outline=FRAME, width=2)
    return img


def disegna(rubrica, percorso, voci):
    img = sfondo()
    d = ImageDraw.Draw(img)
    mono, mono_s = F("JetBrainsMono-Medium.ttf", 26), F("JetBrainsMono-Medium.ttf", 30)
    titolo, corpo, semi = F("Inter-Bold.ttf", 92), F("Inter-Regular.ttf", 38), F("Inter-SemiBold.ttf", 38)
    larg = W - 2 * M

    d.text((M, 104), f"{rubrica}  ·  VERIFICA", font=mono, fill=MUT)
    y = 230
    d.rectangle([M, y, M + 64, y + 8], fill=ACC)
    y += 40
    d.text((M, y), "Controlla tu.", font=titolo, fill=INK)
    y += 130
    for riga in a_capo(d, "Ogni numero di questo post ha una fonte. Nel repository trovi:", corpo, larg):
        d.text((M, y), riga, font=corpo, fill=INK)
        y += 52
    y += 14
    for voce in voci:
        for i, riga in enumerate(a_capo(d, voce, corpo, larg - 44)):
            if i == 0:
                d.text((M, y), "→", font=semi, fill=ACC)
            d.text((M + 44, y), riga, font=corpo, fill=INK)
            y += 52
    y += 40

    righe = [REPO + "/"] + a_capo_percorso(d, percorso, mono_s, larg - 60)
    alto = 40 + 46 * len(righe) + 30
    d.rounded_rectangle([M, y, W - M, y + alto], radius=16, fill=BOX, outline=ACC, width=2)
    ty = y + 34
    for i, riga in enumerate(righe):
        d.text((M + 30, ty), riga, font=mono_s, fill=MUT if i == 0 else ACC)
        ty += 46
    y += alto + 48

    d.text((M, y), "Link nel profilo → indice dei post", font=semi, fill=INK)
    if MARCHIO.exists():
        marchio = Image.open(MARCHIO).convert("RGBA")
        marchio.thumbnail((84, 84))
        img.paste(marchio, (W - M - marchio.width, H - INSET - 40 - marchio.height), marchio)
    if y + 60 > H - INSET - 140:
        raise SystemExit("ERRORE: testo troppo lungo per la slide; accorcia voci o percorso")
    return img


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--rubrica", required=True)
    p.add_argument("--percorso", required=True, help="file o cartella del repo da cui partire")
    p.add_argument("--voce", action="append", required=True, help="cosa trova chi apre il percorso (da 1 a 3)")
    p.add_argument("--out", required=True)
    a = p.parse_args()

    if not (ROOT / a.percorso).exists():
        print(f"ERRORE: {a.percorso} non esiste nel repo", file=sys.stderr)
        return 1
    if not 1 <= len(a.voce) <= 3:
        print("ERRORE: servono da 1 a 3 voci", file=sys.stderr)
        return 1
    for nome, colore in (("testo", INK), ("secondario", MUT), ("accento", ACC)):
        c = contrasto(colore, TOP)
        if c < 4.5:
            print(f"ERRORE: contrasto {nome} {c:.1f}:1 sotto 4.5:1", file=sys.stderr)
            return 1
    out = ROOT / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    disegna(a.rubrica, a.percorso.rstrip("/") + ("/" if (ROOT / a.percorso).is_dir() else ""), a.voce).save(out)
    print(f"OK: {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
