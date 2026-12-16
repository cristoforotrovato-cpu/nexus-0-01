#!/usr/bin/env python3
"""Validatore NXP v1 (Nexus 0.01).
Uso:
  python3 -I nxp_valida.py --hash template.md            # stampa l'impronta (8 caratteri)
  python3 -I nxp_valida.py messaggio.json [--template template.md]
Controlla: struttura chiusa (campi non previsti = errore), campi obbligatori per tipo,
tag [M]/[D]/[S] con fonte e incertezza, ID di regola esistenti, impronta del template.
Codice di uscita 0 = valido, 1 = errori. Non verifica la verità dei contenuti: solo la forma."""
import hashlib, json, re, sys

def impronta(path):
    t = "\n".join(l.rstrip() for l in open(path, encoding="utf-8").read().splitlines()).strip() + "\n"
    return hashlib.sha256(t.encode("utf-8")).hexdigest()[:8]

COMUNI = {"nxp", "id", "da", "a", "tipo", "template", "rif", "lettura"}
PER_TIPO = {
    "ORDINE": ({"scopo", "materiali", "formato", "scadenza", "vincoli"}, {"non_puo_ora"}),
    "CONSEGNA": ({"chiesto", "lavoro", "affermazioni", "verificato", "non_verificato", "scelte",
                  "problemi", "non_stabilisce", "falsa_se"}, set()),
    "SCHEDA": ({"regola", "testo_nuovo", "perche", "scambio", "verifica"}, set()),
    "CAPACITA": ({"elenco"}, set()),
}
AFF_REQ = {"id", "testo", "tag", "fonte", "accesso", "incertezza"}
AFF_OPT = {"data_fonte", "ipotesi"}
CAP_REQ = {"id", "descrizione", "stato", "data"}
CAP_OPT = {"prova"}
SOGGETTI = {"CL": "claude", "MU": "muse", "DI": "direttore"}

def regole_del_template(path):
    t = open(path, encoding="utf-8").read()
    return set(re.findall(r"\*\*([NA-E]\d{1,2})[.\s]", t))

def valida(m, template=None):
    err = []
    if not isinstance(m, dict):
        return ["il messaggio non è un oggetto JSON"]
    tipo = m.get("tipo")
    if tipo not in PER_TIPO:
        return [f"tipo non valido: {tipo!r} (ammessi {sorted(PER_TIPO)})"]
    req, opt = PER_TIPO[tipo]
    ammessi = COMUNI | req | opt
    for k in m:
        if k not in ammessi:
            err.append(f"campo non previsto: {k} (struttura chiusa)")
    PUO_ESSERE_VUOTO = {"scelte", "problemi"}  # presenti ma vuoti = "nessuno"
    for k in COMUNI | req:
        if k not in m or m[k] is None or m[k] == "":
            err.append(f"campo obbligatorio mancante: {k}")
        elif m[k] in ([], {}) and k not in PUO_ESSERE_VUOTO:
            err.append(f"campo obbligatorio vuoto: {k}")
    if m.get("nxp") != 1:
        err.append("nxp deve essere 1")
    mid = m.get("id", "")
    mm = re.fullmatch(r"(\d{8})-(CL|MU|DI)-(\d{3})", mid) if isinstance(mid, str) else None
    if not mm:
        err.append("id non nel formato AAAAMMGG-CL|MU|DI-NNN")
    else:
        if SOGGETTI[mm.group(2)] != m.get("da"):
            err.append("il codice mittente dell'id non coincide con 'da'")
    if m.get("da") not in {"claude", "muse", "direttore"}:
        err.append("da: ammessi claude, muse, direttore")
    if m.get("a") not in {"claude", "muse", "direttore"}:
        err.append("a: ammessi claude, muse, direttore")
    if m.get("da") == m.get("a"):
        err.append("da e a coincidono")
    if not re.fullmatch(r"v\d+\.\d+#([0-9a-f]{8}|n/d)", str(m.get("template", ""))):
        err.append("template nel formato vX.Y#<8 hex> oppure vX.Y#n/d")
    elif template:
        att = impronta(template)
        dichiarata = m["template"].split("#")[1]
        if dichiarata == "n/d":
            err.append(f"AVVISO impronta non dichiarata; quella del template fornito è {att}")
        elif dichiarata != att:
            err.append(f"impronta del template diversa: dichiarata {dichiarata}, attesa {att} (allineare prima di procedere)")
    if not isinstance(m.get("rif"), list) or not all(isinstance(x, str) for x in m.get("rif", [])):
        err.append("rif deve essere un elenco di ID di regola")
    elif template:
        noti = regole_del_template(template)
        for x in m["rif"]:
            if x not in noti:
                err.append(f"rif sconosciuto nel template: {x}")
    L = m.get("lettura", "")
    if not isinstance(L, str) or len(L) > 200:
        err.append("lettura: stringa di al massimo 200 caratteri")
    if tipo == "CONSEGNA":
        aff = m.get("affermazioni")
        if not isinstance(aff, list):
            err.append("affermazioni deve essere un elenco (anche vuoto con 'problemi' che lo spiega)")
            aff = []
        for i, a in enumerate(aff):
            for k in a:
                if k not in AFF_REQ | AFF_OPT:
                    err.append(f"affermazioni[{i}]: campo non previsto {k}")
            for k in AFF_REQ:
                if not a.get(k):
                    err.append(f"affermazioni[{i}]: manca {k}")
            tg = a.get("tag")
            if tg not in {"M", "D", "S"}:
                err.append(f"affermazioni[{i}]: tag deve essere M, D o S")
            if tg == "D" and not a.get("data_fonte"):
                err.append(f"affermazioni[{i}]: [D] richiede data_fonte")
            if tg == "S" and not a.get("ipotesi"):
                err.append(f"affermazioni[{i}]: [S] richiede ipotesi")
            if a.get("accesso") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(a["accesso"])):
                err.append(f"affermazioni[{i}]: accesso nel formato AAAA-MM-GG")
    if tipo == "CAPACITA":
        el = m.get("elenco")
        if not isinstance(el, list) or not el:
            err.append("elenco: almeno una capacità")
            el = []
        for i, c in enumerate(el):
            for k in c:
                if k not in CAP_REQ | CAP_OPT:
                    err.append(f"elenco[{i}]: campo non previsto {k}")
            for k in CAP_REQ:
                if not c.get(k):
                    err.append(f"elenco[{i}]: manca {k}")
            if c.get("stato") not in {"VERIFICATA", "DICHIARATA", "NON_DISPONIBILE"}:
                err.append(f"elenco[{i}]: stato = VERIFICATA | DICHIARATA | NON_DISPONIBILE")
            if c.get("stato") == "VERIFICATA" and not c.get("prova"):
                err.append(f"elenco[{i}]: VERIFICATA richiede una prova ripetibile")
    return err

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--hash":
        print(impronta(a[1])); sys.exit(0)
    tpl = None
    if "--template" in a:
        i = a.index("--template"); tpl = a[i + 1]; del a[i:i + 2]
    if len(a) != 1:
        print(__doc__); sys.exit(2)
    try:
        msg = json.load(open(a[0], encoding="utf-8"))
    except Exception as e:
        print("JSON non valido:", e); sys.exit(1)
    e = valida(msg, tpl)
    gravi = [x for x in e if not x.startswith("AVVISO")]
    for x in e:
        print(("  ! " if x in gravi else "  ~ ") + x)
    print("VALIDO" if not gravi else f"NON VALIDO ({len(gravi)} errori)")
    sys.exit(1 if gravi else 0)
