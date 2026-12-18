#!/usr/bin/env python3
"""Controlla torre/eventi.jsonl e ne ricava torre/stato.json e torre/progresso.json.

Uso:
    python3 torre/rigenera.py              # controlla e rigenera
    python3 torre/rigenera.py --base HEAD  # in più: il registro deve estendere quello di HEAD
    python3 torre/rigenera.py --solo-controllo

Se un controllo fallisce, esce con codice 1 e non scrive niente.
Schema e regole: torre/README.md.
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
RADICE = CARTELLA.parent
REGISTRO = CARTELLA / "eventi.jsonl"
PERCORSO_NEL_REPO = "torre/eventi.jsonl"

AGENTI = ["filo", "cassius", "ambrose", "lucien", "vesper", "pascal", "zephyr"]
CHI = set(AGENTI) | {"direttore", "sistema"}
STATI = {"lavora", "attende", "pausa", "dorme"}
ESITI = {"APPROVED", "EDITABILE", "EDITABILE — al Direttore"}
ORIGINI = {"sessione", "watchtower", "migrazione"}
CAMPI = {"id", "t", "chi", "tipo", "origine", "testo", "dati", "rif"}
OBBLIGATORI = {"id", "t", "chi", "tipo", "origine", "testo"}
# tipo -> (chi ammessi, campi obbligatori in dati, rif obbligatorio)
# Il Direttore non ha un tipo a testo libero: ogni suo evento pubblico rimanda a un file del repo.
TIPI = {
    "stato_agente": (set(AGENTI), {"stato", "attivita"}, False),
    "verdetto": ({"cassius"}, {"cosa", "esito"}, False),
    "nota": (set(AGENTI) | {"sistema"}, set(), False),
    "decisione": ({"direttore"}, set(), True),
    "strumento": (CHI, {"uso"}, True),
    "fonte": ({"lucien", "direttore"}, {"ente", "url"}, False),
    "correzione": (CHI, {"corregge", "motivo"}, False),
}
# Dall'app arrivano solo contributi utili a tutti, e solo con il consenso esplicito alla pubblicazione.
TIPI_DA_WATCHTOWER = {"decisione", "strumento", "fonte"}
ULTIMI = 12


def carica_controlli_privacy():
    """Riusa i controlli della carta etica (redazione/controllo_privacy.py): una sola definizione."""
    spec = importlib.util.spec_from_file_location("controllo_privacy", RADICE / "redazione" / "controllo_privacy.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo.CONTROLLI, modulo.AMMESSI


CONTROLLI_PRIVACY, AMMESSI_PRIVACY = carica_controlli_privacy()


def dato_personale(testo):
    for tipo, rx in CONTROLLI_PRIVACY.items():
        for m in rx.finditer(testo):
            if m.group(0).lower() not in AMMESSI_PRIVACY:
                return f"{tipo} ({m.group(0)})"
    return None


class Errore(Exception):
    pass


def leggi(testo):
    eventi = []
    for n, riga in enumerate(testo.splitlines(), 1):
        if not riga.strip():
            raise Errore(f"riga {n}: vuota (il registro non ha righe vuote)")
        try:
            e = json.loads(riga)
        except json.JSONDecodeError as x:
            raise Errore(f"riga {n}: JSON non valido ({x.msg})")
        if not isinstance(e, dict):
            raise Errore(f"riga {n}: non è un oggetto")
        eventi.append((n, e))
    return eventi


def controlla(eventi):
    visti, t_prec = {}, None
    for i, (n, e) in enumerate(eventi, 1):
        dove = f"riga {n}"
        mancano = OBBLIGATORI - e.keys()
        if mancano:
            raise Errore(f"{dove}: mancano {sorted(mancano)}")
        estranei = e.keys() - CAMPI
        if estranei:
            raise Errore(f"{dove}: campi non previsti {sorted(estranei)}")
        if e["id"] != f"E{i:06d}":
            raise Errore(f"{dove}: id {e['id']!r}, atteso E{i:06d}")
        try:
            t = datetime.fromisoformat(e["t"])
        except (TypeError, ValueError):
            raise Errore(f"{dove}: t {e['t']!r} non è ISO 8601")
        if t.tzinfo is None:
            raise Errore(f"{dove}: t senza fuso orario")
        if t_prec and t < t_prec:
            raise Errore(f"{dove}: t torna indietro nel tempo")
        t_prec = t
        if e["chi"] not in CHI:
            raise Errore(f"{dove}: chi {e['chi']!r} non ammesso")
        if e["origine"] not in ORIGINI:
            raise Errore(f"{dove}: origine {e['origine']!r} non ammessa")
        if e["tipo"] not in TIPI:
            raise Errore(f"{dove}: tipo {e['tipo']!r} non ammesso")
        ammessi, richiesti, serve_rif = TIPI[e["tipo"]]
        if e["chi"] not in ammessi:
            raise Errore(f"{dove}: {e['chi']!r} non può scrivere un evento {e['tipo']!r}")
        if not isinstance(e["testo"], str) or not e["testo"].strip() or len(e["testo"]) > 200:
            raise Errore(f"{dove}: testo vuoto o oltre 200 caratteri")
        dati = e.get("dati", {})
        if not isinstance(dati, dict):
            raise Errore(f"{dove}: dati non è un oggetto")
        if richiesti - dati.keys():
            raise Errore(f"{dove}: in dati mancano {sorted(richiesti - dati.keys())}")
        if e["tipo"] == "stato_agente":
            if dati["stato"] not in STATI:
                raise Errore(f"{dove}: stato {dati['stato']!r} non ammesso")
            if len(str(dati["attivita"])) > 120:
                raise Errore(f"{dove}: attivita oltre 120 caratteri")
        if e["tipo"] == "verdetto" and dati["esito"] not in ESITI:
            raise Errore(f"{dove}: esito {dati['esito']!r} non ammesso")
        if e["tipo"] == "strumento" and len(str(dati["uso"])) > 160:
            raise Errore(f"{dove}: uso oltre 160 caratteri")
        if e["tipo"] == "fonte" and not str(dati["url"]).startswith("https://"):
            raise Errore(f"{dove}: url della fonte deve iniziare con https://")
        if e["origine"] == "watchtower":
            if e["tipo"] not in TIPI_DA_WATCHTOWER:
                raise Errore(f"{dove}: dall'app entrano solo {sorted(TIPI_DA_WATCHTOWER)}, non {e['tipo']!r}")
            if dati.get("pubblico") is not True:
                raise Errore(f"{dove}: evento dall'app senza consenso esplicito (dati.pubblico = true)")
        if serve_rif and "rif" not in e:
            raise Errore(f"{dove}: un evento {e['tipo']!r} deve rimandare a un file del repo (rif)")
        if e["tipo"] == "correzione" and dati["corregge"] not in visti:
            raise Errore(f"{dove}: corregge {dati['corregge']!r}, che non esiste prima di questa riga")
        if "rif" in e:
            if not isinstance(e["rif"], str) or e["rif"].startswith(("/", "http")) or ".." in e["rif"]:
                raise Errore(f"{dove}: rif deve essere un percorso relativo dentro il repo")
            if not (RADICE / e["rif"]).exists():
                raise Errore(f"{dove}: rif {e['rif']!r} non esiste nel repo")
        trovato = dato_personale(json.dumps(e, ensure_ascii=False))
        if trovato:
            raise Errore(f"{dove}: possibile dato personale, {trovato} (carta etica §1)")
        visti[e["id"]] = e
    return [e for _, e in eventi]


def controlla_base(testo, ref):
    try:
        prima = subprocess.run(
            ["git", "show", f"{ref}:{PERCORSO_NEL_REPO}"],
            cwd=CARTELLA, capture_output=True, text=True, check=True,
        ).stdout
    except subprocess.CalledProcessError:
        return  # il registro non esisteva in quel commit: niente da confrontare
    if not testo.startswith(prima):
        raise Errore(f"il registro non estende quello di {ref}: righe già scritte sono state modificate o cancellate")


def ora_breve(t, giorno=False):
    d = datetime.fromisoformat(t)
    return d.strftime("%d/%m/%Y %H:%M") if giorno else d.strftime("%d/%m %H:%M")


def ricava(eventi):
    corretti = {e["dati"]["corregge"] for e in eventi if e["tipo"] == "correzione"}
    validi = [e for e in eventi if e["id"] not in corretti]

    agenti, verdetto = {}, None
    for e in validi:
        if e["tipo"] == "stato_agente":
            agenti[e["chi"]] = {"attivita": e["dati"]["attivita"], "stato": e["dati"]["stato"]}
        elif e["tipo"] == "verdetto":
            verdetto = {"cosa": e["dati"]["cosa"], "esito": e["dati"]["esito"]}

    cronaca = [e for e in validi if e["tipo"] != "stato_agente"]
    stato = {
        "agenti": {a: agenti[a] for a in AGENTI if a in agenti},
        "aggiornato": ora_breve(eventi[-1]["t"], giorno=True) if eventi else None,
        "eventi": [{"chi": e["chi"], "t": ora_breve(e["t"]), "testo": e["testo"]} for e in cronaca[-ULTIMI:]],
        "verdetto": verdetto,
        "fonte": f"{PERCORSO_NEL_REPO} fino a {eventi[-1]['id']}" if eventi else PERCORSO_NEL_REPO,
    }

    giorni = {}
    for e in validi:
        g = giorni.setdefault(e["t"][:10], {"eventi": 0, "verdetti": [], "agenti_al_lavoro": set()})
        g["eventi"] += 1
        if e["tipo"] == "verdetto":
            g["verdetti"].append({"cosa": e["dati"]["cosa"], "esito": e["dati"]["esito"]})
        if e["chi"] in AGENTI:
            g["agenti_al_lavoro"].add(e["chi"])
    progresso = {
        "fonte": stato["fonte"],
        "totali": {
            "eventi": len(validi),
            "corretti": len(corretti),
            "verdetti": sum(len(g["verdetti"]) for g in giorni.values()),
            "approved": sum(v["esito"] == "APPROVED" for g in giorni.values() for v in g["verdetti"]),
            "strumenti": sum(e["tipo"] == "strumento" for e in validi),
            "fonti": sum(e["tipo"] == "fonte" for e in validi),
        },
        "giorni": {
            k: {**v, "agenti_al_lavoro": sorted(v["agenti_al_lavoro"])} for k, v in sorted(giorni.items())
        },
    }
    return stato, progresso


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--base", help="commit di riferimento: il registro deve estendere quello di questo commit")
    p.add_argument("--solo-controllo", action="store_true", help="controlla senza scrivere")
    a = p.parse_args()

    testo = REGISTRO.read_text(encoding="utf-8") if REGISTRO.exists() else ""
    try:
        eventi = controlla(leggi(testo))
        if a.base:
            controlla_base(testo, a.base)
    except Errore as x:
        print(f"ERRORE: {x}", file=sys.stderr)
        return 1

    stato, progresso = ricava(eventi)
    if not a.solo_controllo:
        for nome, dati in (("stato.json", stato), ("progresso.json", progresso)):
            (CARTELLA / nome).write_text(json.dumps(dati, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK: {len(eventi)} eventi controllati" + ("" if a.solo_controllo else "; stato.json e progresso.json rigenerati"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
