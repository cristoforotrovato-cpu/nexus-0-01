#!/usr/bin/env python3
"""Ciclo 2026-12-15-16-o-32. Ricalcolo da dati/eurostat-isoc_eb_ai-E_AI_TANY.csv
Query originale (Lucien, scheda 1): OPENSDMX_PROVIDER=eurostat opensdmx -o csv get isoc_eb_ai --freq A
 --nace_r2 C10-S951_X_K --geo IT --geo EU27_2020 --indic_is E_AI_TANY --unit PC_ENT --size_emp <GE10|10-49|50-249|GE250>
Uso: python3 -I calcoli.py"""
import csv, hashlib, os
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, "dati", "eurostat-isoc_eb_ai-E_AI_TANY.csv")
ATTESO = "367e8af1cec8d59fee98884ea253ca270cf94955b8d1d30aa231a6e22ad349df"
h = hashlib.sha256(open(P, "rb").read()).hexdigest()
print("sha256 CSV:", h, "OK" if h == ATTESO else "DIVERSO DALLA SCHEDA - STOP")
assert h == ATTESO
v = {}
for r in csv.DictReader(open(P)):
    v[(r["size_emp"], r["geo"], int(r["TIME_PERIOD"]))] = float(r["OBS_VALUE"])
def g(s, geo, y): return v.get((s, geo, y))
IT, UE = "IT", "EU27_2020"
ANNI = [2021, 2022, 2023, 2024, 2025]
f = lambda x: "n.d." if x is None else f"{x:.2f}"

print("\n=== SOGLIE (fissate prima di leggere i risultati) ===")
S = 2.0
print(f"S1 Il CSV non riporta errore campionario (OBS_FLAG vuoto): nessun test di significativita'. (L'Istat pubblica intervalli di confidenza: 2025 [15,5; 17,3]; 2026 [28,2; 30,8], verificati da Cassius, non nel CSV.)")
print(f"S2 Soglia convenzionale (ipotesi dichiarata, non margine d'errore della fonte): |variazione| >= {S} punti => 'cresce'/'scende'; sotto => 'stabile'.")
print(f"S3 Divario Italia-UE27 'diverso da zero' solo se |differenza| >= {S} punti; 'si chiude/si allarga' se il divario varia di >= {S} punti.")
print("S4 Confronto tra anni consecutivi solo se esiste la rilevazione di entrambi (2022 assente) e solo a definizione costante; altrimenti etichetta NON OMOGENEO.")
print("S5 Confronto tra fonti solo se soglia addetti, settori, periodo e definizione coincidono.")

print("\n=== (1) SERIE GE10, % imprese, NACE C10-S951_X_K ===")
print("anno  Italia  UE27")
for y in ANNI: print(y, f(g("GE10", IT, y)).rjust(7), f(g("GE10", UE, y)).rjust(6))

def var(geo, a, b, s="GE10"):
    x, z = g(s, geo, a), g(s, geo, b)
    if x is None or z is None: return None
    return z - x, z / x
def lab(d): return "cresce" if d >= S else ("scende" if d <= -S else "stabile")

print("\n=== (2) VARIAZIONI GE10: punti = b - a ; rapporto = b / a ===")
for geo, nome in [(IT, "Italia"), (UE, "UE27")]:
    for a, b in [(2021, 2023), (2023, 2024), (2024, 2025), (2021, 2025)]:
        r = var(geo, a, b)
        d, q = r
        extra = "  [2021->2023: 2 anni, 2022 assente]" if (a, b) == (2021, 2023) else ""
        print(f"{nome} {a}->{b}: {d:+.2f} punti; rapporto {q:.3f} ({(q-1)*100:+.1f}%); soglia S2: {lab(d)}{extra}")
for geo, nome in [(IT, "Italia"), (UE, "UE27")]:
    print(f"{nome} 2025/2024 = {g('GE10',geo,2025)}/{g('GE10',geo,2024)} = {g('GE10',geo,2025)/g('GE10',geo,2024):.4f}")

print("\n=== (3) DIVARIO UE27 - Italia, GE10 (punti; rapporto IT/UE) ===")
div = {}
for y in ANNI:
    a, b = g("GE10", IT, y), g("GE10", UE, y)
    if a is None: print(y, "n.d."); continue
    div[y] = b - a
    print(f"{y}: {b:.2f} - {a:.2f} = {b-a:.2f} punti; IT/UE = {a/b:.3f}; soglia S3: {'diverso' if b-a>=S else 'non distinguibile'}")
for a, b in [(2021, 2023), (2023, 2024), (2024, 2025), (2021, 2025)]:
    d = div[b] - div[a]
    print(f"variazione divario {a}->{b}: {d:+.2f} punti => {'si allarga' if d>=S else ('si chiude' if d<=-S else 'stabile')}")

print("\n=== (4) PROFILO PER CLASSE DI ADDETTI, 2025 ===")
print("classe   Italia   UE27   UE-IT(pt)  IT/UE")
for s in ["10-49", "50-249", "GE250", "GE10"]:
    a, b = g(s, IT, 2025), g(s, UE, 2025)
    print(f"{s:7} {a:7.2f} {b:6.2f} {b-a:9.2f} {a/b:7.3f}")
print(f"Rapporto GE250/10-49: IT {g('GE250',IT,2025)/g('10-49',IT,2025):.2f}; UE27 {g('GE250',UE,2025)/g('10-49',UE,2025):.2f}")
print(f"Differenza GE250 - 10-49 (punti): IT {g('GE250',IT,2025)-g('10-49',IT,2025):.2f}; UE27 {g('GE250',UE,2025)-g('10-49',UE,2025):.2f}")
print("Nota: la classe GE50/GE20 non esiste nel dataset; nessuna media ponderata ricostruibile (mancano i pesi).")

print("\n=== (6) CONFRONTI NON OMOGENEI ===")
print("6a) 16% (Eurostat/Istat) contro 32% (Invind, Banca d'Italia): NON CONFRONTABILI come differenza o rapporto.")
print("    soglia addetti: >=10 contro >=20 | periodo: 2025 contro inizio 2026 | indagine: ICT UE/Istat contro Invind |")
print("    definizione: 'almeno una di 8 tecnologie elencate' contro 'strumenti di IA' (testo QEF non la riporta) | settori Invind: non noti.")
print("    Calcolo NON eseguito: 32/16,4 e 32-16,4 non sarebbero grandezze interpretabili.")
print("    Solo bracketing qualitativo (ipotesi dichiarata): 32 cade tra 10-49 e GE250 del 2025 Eurostat:")
x = 32.0
for s in ["10-49", "50-249", "GE250"]:
    a = g(s, IT, 2025); print(f"      {s}: {a:.2f} -> 32 {'>' if x>a else '<'} {a:.2f}")
print("    Non e' una stima del valore Eurostat per >=20: nessuna ricomposizione.")
print("6b) Invind 27% (2025) -> 32% (inizio 2026): stessa fonte, stesso perimetro dichiarato; "
      f"+5 punti (dati del QEF, non ricalcolabili da CSV); soglia S2: {lab(5)}; definizione costante NON verificata.")
d, q = var(IT, 2024, 2025)
print(f"6c) Italia GE10 2024->2025: {d:+.2f} punti, rapporto {q:.3f}. ETICHETTA: NON OMOGENEO (confermato).")
print("    Fonti: Istat Statreport ICT 2025 (glossario, Figura 1): aggiunta una tecnologia (IA generativa di immagini, video, audio);")
print("    8 tecnologie: Istat 2026 (nota vii) e news Eurostat 11/12/2025; 7 nel 2024: edizione Istat 2024. Nessuna stima 2025 a definizione 2024.")
print("    Nessuna nota formale di rottura di serie in Istat; nel CSV OBS_FLAG vuoto (nessun flag 'b'). Assenza di flag NON significa serie omogenea.")
print("    La variazione mescola crescita reale e definizione piu' larga: la quota non e' scomponibile coi dati qui presenti.")
d2, q2 = var(UE, 2024, 2025)
print(f"    Stesso scarto UE27: {d2:+.2f} punti, rapporto {q2:.3f}: NON OMOGENEO (confermato). Dichiarazione Eurostat (news 11/12/2025):")
print("    la categoria 'generating pictures, videos, sound/audio' e' nuova nel questionario 2025 e non ha dati 2024. Misura; resta non-so la sua entita'.")
print("    2021 e 2023: definizione non verificata; il calo italiano 2021->2023 puo' essere effetto di domanda/questionario (ipotesi).")
print("    Il 2026 (Istat, 15/12/2026) NON e' nel CSV Eurostat: nessuna differenza 2026-2025 calcolata qui.")
print("6d) UE27 GE10 2025: dataset 19.95 vs news Eurostat 20,0: arrotondamento; Italia-UE 'quattro punti' (QEF) = 19.95-16.40 =", f"{19.95-16.40:.2f}", "arrotondato.")
