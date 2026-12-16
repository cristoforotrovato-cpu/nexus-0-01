#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANNESSO COMPUTAZIONALE del paper «Il conto» (Notizie #001) — calcoli di Pascal.
Redazione Nexus 0.01, 14/12/2026. Script riproducibile: input dichiarati in
testa, formule esplicite, nessuna dipendenza oltre la libreria standard.

Input (tutti dal dataset pubblicato col paper, CC BY 4.0:
paper/notizie/dati/serie-investimenti-2020-2026.csv e gartner-edizioni-2026.csv):
- Investimenti privati AI (Stanford AI Index 2026, dati Quid), mld USD, 2020-2025
- Investimenti corporate AI (idem), mld USD, 2020-2025
- Capex aggregato 4 hyperscaler (10-K SEC), mld USD, 2020-2025 + guidance 2026
- Edizioni Gartner per l'anno 2026 (gen/mag/set/nov 2026), mld USD
- Modello di Cahn (Substack, 8/07/2026 e serie 2023-2025): catena x2 x2
- Ancora ricavi dichiarati: ~30 mld USD di run-rate (OpenAI >20 + Anthropic ~9,
  fine 2025; dichiarazioni aziendali, NON auditate)
"""
import math, json

OUT = {}

# ---------------------------------------------------------------- input
privati   = {2020: 73.79, 2021: 145.40, 2022: 113.01, 2023: 104.34,
             2024: 151.48, 2025: 344.66}
corporate = {2020: 221.87, 2021: 360.73, 2022: 253.25, 2023: 201.00,
             2024: 253.02, 2025: 581.69}
capex     = {2020: 87.929, 2021: 119.348, 2022: 144.878, 2023: 135.536,
             2024: 211.926, 2025: 354.009}
CAPEX_2026_GUIDANCE = (720.0, 740.0)          # range dichiarato; centro 730
gartner_2026 = [  # (edizione, giorni dall'edizione di gennaio 15/01/2026, mld)
    ("2026-01-15",   0, 2527.845),
    ("2026-05-19", 124, 2595.667),
    ("2026-09-16", 244, 2670.460),
    ("2026-11-12", 301, 2746.0),
]
cahn_fabbisogno = {2023: 200.0, 2024: 600.0, 2025: 840.0, 2026: 1500.0}
CAHN_CAPEX_2026 = 750.0                        # stima Cahn del capex DC 2026
ANCORA_RICAVI = 30.0                           # run-rate dichiarato, fine 2025

def cagr(v0, v1, anni):
    return (v1 / v0) ** (1.0 / anni) - 1.0

def raddoppio(tasso):
    return math.log(2) / math.log(1.0 + tasso)

def fmt(x, dec=1):
    return f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")

# ================================================================ PUNTO 1
# REPLICA DEL MODELLO DI CAHN.
# Catena 2023-2025 (dai testi di Cahn): run-rate ricavi data centre NVIDIA
#   x2  -> costo totale del data centre (le GPU sono ~meta' del costo)
#   x2  -> ricavi di vita utile richiesti (margine lordo ~50%: ricavo = costo/(1-m))
# Annata 2026 (via alternativa dichiarata da Cahn): capex DC totale ~750
#   x2  -> fabbisogno (un solo raddoppio: il capex e' gia' il costo totale).
print("=" * 72)
print("PUNTO 1 — REPLICA DEL MODELLO DI CAHN")
print("=" * 72)
p1 = {"implied_nvidia_runrate": {}}
for anno in (2023, 2024, 2025):
    implied = cahn_fabbisogno[anno] / 4.0
    p1["implied_nvidia_runrate"][anno] = implied
    print(f"Annata {anno}: fabbisogno dichiarato {cahn_fabbisogno[anno]:.0f} mld "
          f"= run-rate NVIDIA implicito {implied:.0f} x2 (costo DC) x2 (margine 50%)")
r2026 = CAHN_CAPEX_2026 * 2.0
print(f"Annata 2026: capex DC stimato da Cahn {CAHN_CAPEX_2026:.0f} x2 (margine) "
      f"= {r2026:.0f} mld  (dichiarato: {cahn_fabbisogno[2026]:.0f}) -> "
      f"{'CONCORDA' if r2026 == cahn_fabbisogno[2026] else 'DIVERGE'}")
p1["annata_2026_replicata"] = r2026

# SENSIBILITA': R = C / m  (ricavi di vita utile);  A = C / (m * L) (annuo equiv.)
print("\nSensibilita' annata 2026 (C = 750 mld):")
print(f"{'margine':>8} | {'R vita utile':>12} | " +
      " | ".join(f"A, vita {L} anni" for L in (3, 4, 5)))
grid = {}
for m in (0.40, 0.50, 0.60):
    R = CAHN_CAPEX_2026 / m
    row = {L: CAHN_CAPEX_2026 / (m * L) for L in (3, 4, 5)}
    grid[m] = {"R": R, "A": row}
    print(f"{m:>7.0%} | {R:>12,.0f} | " +
          " | ".join(f"{row[L]:>13,.1f}" for L in (3, 4, 5)))
p1["griglia"] = {str(m): {"R": grid[m]["R"], "A": grid[m]["A"]} for m in grid}
print(f"\nCahn (1.500) cade sulla cella centrale della griglia R: margine 50%.")
print(f"Escursione di R al variare del margine: {grid[0.60]['R']:,.0f} -> "
      f"{grid[0.40]['R']:,.0f} mld (rapporto {grid[0.40]['R']/grid[0.60]['R']:.2f}x, "
      f"+/-25% sul valore centrale).")
print(f"Escursione di A al variare della vita (m=50%): {grid[0.50]['A'][3]:,.0f} -> "
      f"{grid[0.50]['A'][5]:,.0f} mld/anno (rapporto "
      f"{grid[0.50]['A'][3]/grid[0.50]['A'][5]:.2f}x).")
print(f"Escursione totale di A sulla griglia: {min(grid[m]['A'][5] for m in grid):,.0f}"
      f" -> {max(grid[m]['A'][3] for m in grid):,.0f} mld/anno (rapporto "
      f"{max(grid[m]['A'][3] for m in grid)/min(grid[m]['A'][5] for m in grid):.2f}x).")
OUT["punto1"] = p1

# ================================================================ PUNTO 2
print("\n" + "=" * 72)
print("PUNTO 2 — DINAMICA DELLE SERIE (CAGR, raddoppi, variazioni annue)")
print("=" * 72)
def dinamica(nome, serie, anni_extra=None):
    print(f"\n-- {nome}")
    print("YoY: " + "; ".join(
        f"{a}->{a+1} {(serie[a+1]/serie[a]-1)*100:+.1f}%"
        for a in sorted(serie)[:-1]))
    res = {}
    for (a, b) in ((2020, 2022), (2022, 2024), (2024, 2025)):
        t = cagr(serie[a], serie[b], b - a)
        res[f"CAGR {a}-{b}"] = t
        print(f"CAGR {a}-{b}: {t*100:+.1f}%/anno; tempo di raddoppio implicito "
              f"{raddoppio(t):.1f} anni")
    return res

p2 = {}
p2["privati"]   = dinamica("Investimenti privati AI (AI Index)", privati)
p2["corporate"] = dinamica("Investimenti corporate AI (AI Index)", corporate)
p2["capex"]     = dinamica("Capex 4 hyperscaler (10-K)", capex)

print("\n-- Verifica dell'affermazione del grafico: «x8 in sei anni»")
centro = sum(CAPEX_2026_GUIDANCE) / 2
checks = {
    "capex 2020->2025 (consuntivi)": capex[2025] / capex[2020],
    "capex 2020->2026 guidance (centro 730)": centro / capex[2020],
    "capex 2020->2026 guidance (min 720)": CAPEX_2026_GUIDANCE[0] / capex[2020],
    "capex 2020->2026 guidance (max 740)": CAPEX_2026_GUIDANCE[1] / capex[2020],
    "privati 2020->2025 (consuntivi)": privati[2025] / privati[2020],
    "corporate 2020->2025 (consuntivi)": corporate[2025] / corporate[2020],
}
for k, v in checks.items():
    print(f"  {k}: x{v:.2f}")
p2["x8_check"] = checks
OUT["punto2"] = p2

# ================================================================ PUNTO 3
print("\n" + "=" * 72)
print("PUNTO 3 — LA PREVISIONE COME SERIE (edizioni Gartner per il 2026)")
print("=" * 72)
p3 = {"incrementi": []}
for i in range(1, len(gartner_2026)):
    (d0, g0, v0), (d1, g1, v1) = gartner_2026[i - 1], gartner_2026[i]
    inc, pct = v1 - v0, (v1 / v0 - 1) * 100
    p3["incrementi"].append({"da": d0, "a": d1, "assoluto": inc, "pct": pct})
    print(f"{d0} -> {d1}: {v0:,.1f} -> {v1:,.1f}  (+{inc:,.1f} mld, +{pct:.2f}%)")
tot_pct = gartner_2026[-1][2] / gartner_2026[0][2] - 1
mesi = gartner_2026[-1][1] / 30.4375
tasso_mese = (gartner_2026[-1][2] / gartner_2026[0][2]) ** (1 / mesi) - 1
print(f"Revisione totale: +{gartner_2026[-1][2]-gartner_2026[0][2]:,.1f} mld "
      f"({tot_pct*100:+.2f}%) in {mesi:.1f} mesi")
print(f"Tasso di revisione medio: {(gartner_2026[-1][2]-gartner_2026[0][2])/mesi:,.1f}"
      f" mld/mese; {tasso_mese*100:.2f}%/mese (geometrico)")
# Estrapolazione dichiarata (NON previsione Nexus): applicare lo stesso tasso
# mensile al totale 2027 (4.050, edizione nov 2026) fino a novembre 2027.
for orizzonte in (mesi, 12.0):
    estr = 4050.0 * (1 + tasso_mese) ** orizzonte
    print(f"Estrapolazione pura su {orizzonte:.1f} mesi: totale 2027 -> {estr:,.0f} mld "
          f"(+{estr-4050:,.0f}) [estrapolazione dichiarata, non previsione]")
    p3[f"estrapolazione_{orizzonte:.0f}mesi"] = estr
p3["tasso_mensile_pct"] = tasso_mese * 100
p3["revisione_totale_pct"] = tot_pct * 100
OUT["punto3"] = p3

# ================================================================ PUNTO 4
print("\n" + "=" * 72)
print("PUNTO 4 — COPERTURA (ancora ricavi ~30 mld vs fabbisogno annata 2026)")
print("=" * 72)
print("Aritmetica su ancore dichiarate: NON e' una misura del totale ricavi AI")
print("(il totale non esiste — non-so invariato).")
p4 = {}
for m in (0.40, 0.50, 0.60):
    R = CAHN_CAPEX_2026 / m
    anni = R / ANCORA_RICAVI
    p4[str(m)] = {"R": R, "anni_a_ricavo_corrente": anni}
    print(f"Margine {m:.0%}: R = {R:,.0f} mld -> {anni:.1f} anni di run-rate "
          f"corrente (~30 mld/anno, costante) per coprire la sola annata 2026")
for m in (0.50,):
    for L in (3, 4, 5):
        A = CAHN_CAPEX_2026 / (m * L)
        print(f"Fabbisogno annuo equivalente (m=50%, vita {L} anni): {A:,.0f} "
              f"mld/anno; l'ancora ~30 mld ne copre il {ANCORA_RICAVI/A*100:.1f}%")
OUT["punto4"] = p4

with open("annesso-risultati-pascal.json", "w") as f:
    json.dump(OUT, f, indent=1, ensure_ascii=False, default=str)
print("\nRisultati salvati in annesso-risultati-pascal.json")
