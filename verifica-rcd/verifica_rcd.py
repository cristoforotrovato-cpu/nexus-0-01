#!/usr/bin/env python3
"""
Verifica computazionale del risultato rCD di Nexus 6.00 (Collana Nexus).

Ricalcola, dai soli dati in dati_flussi.csv, le statistiche dichiarate in
Nexus 6.00 §4.1 per l'ipotesi H1 (discriminazione):
  - medie rCD dei flussi perseguiti (n=9) e non perseguiti (n=5)
  - Mann-Whitney U (una coda): griglia delle varianti (asintotica scipy con
    e senza correzione di continuita', asintotica manuale senza correzione
    per i pari merito, esatta) — la Collana non dichiara la convenzione
    usata, quindi si riportano tutte e si identifica quale riproduce il
    valore pubblicato
  - Welch t
  - Cohen d: pooled pesato per numerosita' (convenzione standard) e
    pooled non pesato (variante che riproduce il valore dichiarato)
  - separazione alla soglia rCD >= 2,25
  - leave-one-out: p Mann-Whitney massimo sulle 14 esclusioni
  - sensibilita': test ripetuto escludendo i due procedimenti pendenti
    (Adobe, SiriusXM), come dichiarato in Nexus 6.00 §4.1
  - cross-check: test di permutazione Monte Carlo, seed fissato

Classificazione H1 (Nexus 6.00 §2 e nota sui casi in corso): i procedimenti
pendenti Adobe e SiriusXM sono contati nel gruppo "perseguiti", perche'
l'ipotesi riguarda la decisione di perseguire, non l'esito del giudizio.

Questo script NON dimostra nulla in senso matematico: verifica che i numeri
pubblicati nella Collana siano quelli che i dati pubblicati producono.
Il risultato resta una discriminazione retrospettiva su n=14, con campione
selezionato sull'esito e soglia derivata dagli stessi dati (Nexus 6.00 §4.4).

Uso:  python3 verifica_rcd.py
Output: stampa leggibile + risultati_verifica.json
Requisiti: Python >= 3.10, scipy (versione fissata in requirements.txt).
Seed Monte Carlo: 20261212 (dichiarato, riproducibile).
"""

import csv
import json
import math
import random
import statistics as st
from pathlib import Path

from scipy import stats

SEED = 20261212
SOGLIA = 2.25
BASE = Path(__file__).resolve().parent

DICHIARATO = {
    "media_perseguiti": 4.22,
    "media_non_perseguiti": 1.60,
    "mann_whitney_U": 45.0,
    "mann_whitney_p_una_coda": 0.0014,
    "welch_t": 7.01,
    "cohen_d": 3.51,
    "soglia_separazione": 2.25,
    "loo_p_max": 0.0030,
}


def carica_dati():
    with open(BASE / "dati_flussi.csv", newline="", encoding="utf-8") as f:
        righe = list(csv.DictReader(f))
    perseguiti, non_perseguiti, pendenti = [], [], []
    for r in righe:
        # Controllo di coerenza: rCD tabellare == CD uscita / CD ingresso
        atteso = float(r["cd_uscita"]) / float(r["cd_ingresso"])
        assert abs(atteso - float(r["rcd"])) < 1e-9, f"rCD incoerente: {r['flusso']}"
        if r["esito_regolatore"] == "non_perseguito":
            non_perseguiti.append(float(r["rcd"]))
        else:
            perseguiti.append(float(r["rcd"]))
            if r["esito_regolatore"] == "perseguito_in_corso":
                pendenti.append(float(r["rcd"]))
    return perseguiti, non_perseguiti, pendenti


def cohen_d_pesato(a, b):
    """Cohen d standard: deviazione standard pooled pesata per numerosita'."""
    n1, n2 = len(a), len(b)
    v1, v2 = st.variance(a), st.variance(b)
    sp = math.sqrt(((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2))
    return (st.mean(a) - st.mean(b)) / sp


def cohen_d_non_pesato(a, b):
    """Variante con pooled = media semplice delle due varianze."""
    sp = math.sqrt((st.variance(a) + st.variance(b)) / 2)
    return (st.mean(a) - st.mean(b)) / sp


def p_asintotico_manuale(a, b):
    """Approssimazione normale di U senza correzione per i pari merito
    (convenzione di molti pacchetti e dei calcoli manuali)."""
    n1, n2 = len(a), len(b)
    U = stats.mannwhitneyu(a, b, alternative="greater", method="asymptotic").statistic
    mu = n1 * n2 / 2
    sigma = math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
    return 1 - stats.norm.cdf((U - mu) / sigma)


def mann_whitney(a, b):
    """Restituisce U e la griglia dei p a una coda per convenzione."""
    base = dict(alternative="greater")
    no_cc = stats.mannwhitneyu(a, b, method="asymptotic", use_continuity=False, **base)
    con_cc = stats.mannwhitneyu(a, b, method="asymptotic", use_continuity=True, **base)
    esatto = stats.mannwhitneyu(a, b, method="exact", **base)
    return no_cc.statistic, {
        "asintotico_scipy_senza_cc": no_cc.pvalue,
        "asintotico_scipy_con_cc": con_cc.pvalue,
        "asintotico_manuale_no_ties": p_asintotico_manuale(a, b),
        "esatto": esatto.pvalue,
    }


def loo_p_max(a, b):
    """p massimo per convenzione, escludendo un caso alla volta."""
    chiavi = ["asintotico_scipy_senza_cc", "asintotico_scipy_con_cc",
              "asintotico_manuale_no_ties", "esatto"]
    massimi = {k: 0.0 for k in chiavi}
    for i in range(len(a)):
        _, p = mann_whitney(a[:i] + a[i + 1:], b)
        for k in chiavi:
            massimi[k] = max(massimi[k], p[k])
    for j in range(len(b)):
        _, p = mann_whitney(a, b[:j] + b[j + 1:])
        for k in chiavi:
            massimi[k] = max(massimi[k], p[k])
    return massimi


def permutazione_mc(a, b, n_perm=200_000):
    """Cross-check Monte Carlo del p a una coda sulla differenza delle medie."""
    rng = random.Random(SEED)
    tutti = a + b
    diff_oss = st.mean(a) - st.mean(b)
    conteggio = 0
    for _ in range(n_perm):
        rng.shuffle(tutti)
        if st.mean(tutti[:len(a)]) - st.mean(tutti[len(a):]) >= diff_oss - 1e-12:
            conteggio += 1
    return (conteggio + 1) / (n_perm + 1)


def main():
    pers, non, pendenti = carica_dati()
    assert len(pers) == 9 and len(non) == 5, (len(pers), len(non))

    media_p, media_n = st.mean(pers), st.mean(non)
    U, p_grid = mann_whitney(pers, non)
    welch = stats.ttest_ind(pers, non, equal_var=False)
    d_pesato = cohen_d_pesato(pers, non)
    d_non_pesato = cohen_d_non_pesato(pers, non)

    separazione = min(pers) >= SOGLIA > max(non)
    loo = loo_p_max(pers, non)
    p_mc = permutazione_mc(pers, non)

    # Sensibilita': senza i due procedimenti pendenti (dichiarata in 6.00 §4.1)
    pers_senza_pendenti = pers.copy()
    for v in pendenti:
        pers_senza_pendenti.remove(v)
    U_s, p_s_grid = mann_whitney(pers_senza_pendenti, non)
    sep_s = min(pers_senza_pendenti) >= SOGLIA > max(non)

    risultati = {
        "n_perseguiti": len(pers), "n_non_perseguiti": len(non),
        "media_perseguiti": round(media_p, 4),
        "media_non_perseguiti": round(media_n, 4),
        "mann_whitney_U": U,
        "mann_whitney_p_una_coda_per_convenzione":
            {k: round(v, 6) for k, v in p_grid.items()},
        "welch_t": round(welch.statistic, 4),
        "welch_p_due_code": welch.pvalue,
        "cohen_d_pesato_standard": round(d_pesato, 4),
        "cohen_d_non_pesato": round(d_non_pesato, 4),
        "soglia": SOGLIA, "separazione_perfetta": separazione,
        "loo_p_max_per_convenzione": {k: round(v, 6) for k, v in loo.items()},
        "permutazione_mc_p_seed_20261212": round(p_mc, 6),
        "sensibilita_senza_pendenti": {
            "n_perseguiti": len(pers_senza_pendenti),
            "media_perseguiti": round(st.mean(pers_senza_pendenti), 4),
            "mann_whitney_U": U_s,
            "p_una_coda_per_convenzione":
                {k: round(v, 6) for k, v in p_s_grid.items()},
            "separazione_perfetta": sep_s,
        },
        "dichiarato_in_collana": DICHIARATO,
    }
    (BASE / "risultati_verifica.json").write_text(
        json.dumps(risultati, indent=2, ensure_ascii=False), encoding="utf-8")

    print("VERIFICA rCD — Nexus 6.00 §4.1 (H1, discriminazione)")
    print(f"  n perseguiti = {len(pers)} · n non perseguiti = {len(non)}")
    print(f"  Media rCD perseguiti:      {media_p:.2f}   (dichiarato 4,22)")
    print(f"  Media rCD non perseguiti:  {media_n:.2f}   (dichiarato 1,60)")
    print(f"  Mann-Whitney U:            {U:.1f}   (dichiarato 45,0)")
    print("  p una coda, per convenzione (dichiarato 0,0014):")
    for k, v in p_grid.items():
        print(f"    {k:32s} {v:.4f}")
    print(f"  Welch t:                   {welch.statistic:.2f}   (dichiarato 7,01)")
    print(f"  Cohen d pesato (standard): {d_pesato:.2f}   (dichiarato 3,51)")
    print(f"  Cohen d non pesato:        {d_non_pesato:.2f}   (variante prossima al dichiarato)")
    print(f"  Separazione a 2,25:        {'perfetta' if separazione else 'NO'}")
    print("  LOO p max, per convenzione (dichiarato 0,0030):")
    for k, v in loo.items():
        print(f"    {k:32s} {v:.4f}")
    print(f"  Permutazione MC (seed {SEED}): p = {p_mc:.4f}")
    print(f"  Senza pendenti: U = {U_s:.0f}, separazione "
          f"{'perfetta' if sep_s else 'NO'}, p esatto = {p_s_grid['esatto']:.4f}")
    print("\nRisultati salvati in risultati_verifica.json")


if __name__ == "__main__":
    main()
