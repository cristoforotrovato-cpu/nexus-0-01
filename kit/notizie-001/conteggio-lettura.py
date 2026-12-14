#!/usr/bin/env python3
"""Riga «Lettura» di Notizie #001 (metodo dell'addendum 14/12/2026).

Parole = testi resi sulle slide (slide.json: titolo, sottotitolo, corpo,
numero, fonte, righe; NON il campo «visivo») + caption (testi.md, tra i
marcatori CAPTION), esclusi la riga «Lettura» e gli hashtag.
Parole = token con almeno una lettera o cifra (punteggiatura esclusa). Secondi = parole / 8,33. Uso: python3 conteggio-lettura.py
"""
import json, re, pathlib

here = pathlib.Path(__file__).resolve().parent
data = json.loads((here / "slide.json").read_text(encoding="utf-8"))
testi = (here / "testi.md").read_text(encoding="utf-8")


def parole(s):
    # i token di sola punteggiatura («—», «$», «·») non sono parole (verdetto Cassius, 14/12/2026)
    return sum(1 for w in s.replace("*", "").split() if re.search(r"\w", w))


tot_slide = 0
for s in data["slides"]:
    t = [s["titolo"], s["sottotitolo"], s["corpo"], s["numero"], s["fonte"]] + s["righe"]
    n = sum(parole(x) for x in t)
    tot_slide += n
    lim = "" if s["n"] == 8 else ("  (>45!)" if n > 45 else "")
    print(f"slide {s['n']}: {n} parole{lim}")

m = re.search(r"<!--CAPTION-->(.*?)<!--/CAPTION-->", testi, re.S)
righe = [r for r in m.group(1).strip().splitlines()]
righe = [r for r in righe if not r.strip().lower().startswith("lettura")
         and not re.match(r"^\s*(#\w+\s*)+$", r)]
caption = "\n".join(righe)
tot_cap = parole(caption)
tot = tot_slide + tot_cap
print(f"slide: {tot_slide} · caption: {tot_cap} (caratteri caption con hashtag e Lettura: {len(m.group(1).strip())})")
print(f"totale: {tot} parole / 8,33 = {tot/8.33:.1f} s -> «Lettura: {round(tot/8.33)} secondi.»")
