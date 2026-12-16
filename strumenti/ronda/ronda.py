#!/usr/bin/env python3
"""Ronda della Watchtower: legge canali ufficiali e tiene solo le novita.

Nessuna AI qui dentro, quindi zero token. Uso:
  python3 strumenti/ronda/ronda.py            -> scrive radar.json con i nuovi elementi
  python3 strumenti/ronda/ronda.py --segna    -> come sopra e li segna come visti
  python3 strumenti/ronda/ronda.py --giorni 2 --out /tmp/oggi.json   -> solo gli ultimi 2 giorni (briefing del mattino)
Le fonti stanno in fonti.json (42 canali ufficiali, gratuiti, senza chiavi), divise per campo.
Solo fonti istituzionali o di ricerca; si salvano titolo, link e data, mai i testi ne i nomi delle persone.
"""
import hashlib, html, json, os, re, ssl, subprocess, sys, time, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

QUI = os.path.dirname(os.path.abspath(__file__))
VISTI = os.path.join(QUI, "visti.txt")
OUT = os.path.join(QUI, "radar.json")
CATALOGO = os.path.join(QUI, "fonti.json")
MAX = 5  # elementi per fonte

FILTRI = {
    "DIGITALE": r"digital|artificial intelligence|\bAI\b|\bIA\b|intelligenza artificiale|\bdata\b|\bdati\b|cyber|algoritm|platform|piattaform|online|internet|software|cloud|privacy|semiconductor|interoperab|identit",
    "STRETTO": r"digital|artificial intelligence|cyber|data protection|personal data|electronic communications|online platform|semiconductor|interoperab|\bdata act\b",
}
FRESCO = 45  # giorni: piu vecchio di cosi non e una novita
TEMI = []  # temi da seguire (vedi --temi)
# Privacy: si salvano solo titolo, link, data, fonte (e luogo per eventi naturali).
# Mai nomi di autori, affiliazioni, abstract o dati di persone.


def fonti():
    oggi = datetime.now(timezone.utc).date()
    sost = {"{DA}": (oggi - timedelta(days=FRESCO)).isoformat(), "{DA7}": (oggi - timedelta(days=7)).isoformat(),
            "{OGGI}": oggi.isoformat(), "{ANNO}": str(oggi.year)}
    out = []
    with open(CATALOGO) as fc:
        catalogo = json.load(fc)
    for f in catalogo:
        for k, v in sost.items():
            f["url"] = f["url"].replace(k, v)
        f["filtro"] = FILTRI.get(f["filtro"], f["filtro"])
        out.append(f)
    return out


def ctx():
    c = ssl.create_default_context()
    if os.path.exists("/root/.ccr/ca-bundle.crt"):
        c.load_verify_locations("/root/.ccr/ca-bundle.crt")
    return c


def get(url, prove=2):
    r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 NexusRonda"})
    for i in range(prove):
        try:
            with urllib.request.urlopen(r, timeout=60, context=ctx()) as f:
                return f.read()
        except Exception:
            if i == prove - 1:
                raise
            time.sleep(3)


def pulisci(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def data_iso(s):
    if not s:
        return ""
    try:
        return parsedate_to_datetime(s).date().isoformat()
    except Exception:
        return s[:10]


def leggi_rss(raw):
    root = ET.fromstring(raw)
    out = []
    for it in root.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        f = {c.tag.split("}")[-1]: c for c in it}
        link = f.get("link")
        href = (link.get("href") or link.text) if link is not None else ""
        d = next((f[k].text for k in ("pubDate", "date", "updated", "published") if k in f), "")
        pt = f.get("point")
        luogo = None
        if pt is not None and pt.text:
            try:
                luogo = [round(float(x), 2) for x in pt.text.split()[:2]]
            except ValueError:
                pass
        out.append((pulisci(f["title"].text if "title" in f else ""), (href or "").strip(), data_iso(d), luogo))
    return out


def J(url):
    return json.loads(get(url))


def leggi(tipo, url):
    """Ritorna tuple (titolo, link, data, luogo|None)."""
    if tipo == "rss":
        return leggi_rss(get(url))
    if tipo == "deu":
        js = J(url)["result"]["results"]
        return [((r.get("title") or {}).get("it") or (r.get("title") or {}).get("en") or "", "https://data.europa.eu/data/datasets/" + r["id"], (r.get("issued") or "")[:10], None) for r in js]
    if tipo == "ckan":
        js = J(url)["result"]["results"]
        return [(r["title"], "https://www.dati.gov.it/view-dataset/dataset?id=" + r["id"], (r.get("metadata_created") or "")[:10], None) for r in js]
    if tipo == "gh":
        da = (datetime.now(timezone.utc) - timedelta(days=FRESCO)).date().isoformat()
        js = []
        for t in url.split():
            q = f"topic:{t} stars:>10 pushed:>{da}"
            js += json.loads(subprocess.run(["gh", "api", "-X", "GET", "search/repositories", "-f", "q=" + q, "-f", "sort=stars", "-f", "per_page=3"], capture_output=True, text=True, check=True).stdout)["items"]
        return [(f'{r["full_name"]}: {r.get("description") or ""}'[:200], r["html_url"], (r.get("pushed_at") or "")[:10], None) for r in js if r.get("license")]
    if tipo == "openalex":
        return [(r.get("display_name") or "", r.get("doi") or (r.get("primary_location") or {}).get("landing_page_url") or r["id"], r.get("publication_date") or "", None) for r in J(url)["results"]]
    if tipo == "doaj":
        out = []
        for r in J(url)["results"]:
            b = r.get("bibjson") or {}
            ln = next((l.get("url") for l in b.get("link") or [] if l.get("url")), "") or "https://doaj.org/article/" + r["id"]
            out.append((b.get("title") or "", ln, (r.get("created_date") or "")[:10], None))
        return out
    if tipo == "zenodo":
        return [((r.get("metadata") or {}).get("title") or "", r.get("doi_url") or (r.get("links") or {}).get("self_html") or "", (r.get("created") or "")[:10], None) for r in J(url)["hits"]["hits"]]
    if tipo == "usgs":
        out = []
        for f in J(url)["features"]:
            p, c = f["properties"], f["geometry"]["coordinates"]
            d = datetime.fromtimestamp(p["time"] / 1000, timezone.utc).date().isoformat()
            out.append(("Terremoto " + (p.get("title") or ""), p.get("url") or "", d, [round(c[1], 2), round(c[0], 2)]))
        return out
    if tipo == "ingv":
        out = []
        for riga in get(url).decode("utf-8", "replace").splitlines():
            if riga.startswith("#") or "|" not in riga:
                continue
            c = riga.split("|")
            out.append((f"Terremoto M{c[10]} · {c[12]}", "https://terremoti.ingv.it/event/" + c[0], c[1][:10], [round(float(c[2]), 2), round(float(c[3]), 2)]))
        return out
    if tipo == "osf":
        return [(r["attributes"].get("title") or "", (r.get("links") or {}).get("html") or "", (r["attributes"].get("date_created") or "")[:10], None) for r in J(url)["data"]]
    if tipo == "biorxiv":
        srv = url.split("/details/")[1].split("/")[0]
        js = sorted(J(url).get("collection") or [], key=lambda r: r.get("date") or "", reverse=True)
        return [(r.get("title") or "", f"https://www.{srv}.org/content/{r['doi']}v{r.get('version', '1')}", r.get("date") or "", None) for r in js]
    if tipo == "gbif":
        return [(r.get("title") or "", "https://www.gbif.org/dataset/" + r["key"], (r.get("created") or "")[:10], None) for r in J(url)["results"]]
    if tipo == "europepmc":
        return [(r.get("title") or "", f"https://europepmc.org/article/{r.get('source')}/{r.get('id')}", r.get("firstPublicationDate") or "", None) for r in J(url)["resultList"]["result"]]
    if tipo == "trials":
        out = []
        for st in J(url)["studies"]:
            p = st["protocolSection"]
            i, s = p["identificationModule"], p.get("statusModule") or {}
            out.append((i.get("briefTitle") or "", "https://clinicaltrials.gov/study/" + i["nctId"], (s.get("studyFirstPostDateStruct") or {}).get("date") or "", None))
        return out
    return []


def opzioni():
    """--giorni N: solo le novita degli ultimi N giorni (briefing). --out FILE: dove scrivere.
    --temi FILE: i temi da seguire del Direttore ({"lista": [{"nome", "parole"}]}), letti dal database privato
    dell'app e passati in un file temporaneo: non stanno nel repository."""
    global FRESCO, OUT, TEMI
    a = sys.argv
    if "--giorni" in a:
        FRESCO = max(1, int(a[a.index("--giorni") + 1]))
    if "--out" in a:
        OUT = os.path.abspath(a[a.index("--out") + 1])
    if "--temi" in a:
        with open(a[a.index("--temi") + 1]) as ft:
            TEMI = [t for t in (json.load(ft).get("lista") or []) if isinstance(t, dict) and t.get("nome")]


def norm(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", str(t).lower()) if unicodedata.category(c) != "Mn")


def temi_di(testo):
    tx = " " + norm(testo) + " "
    out = []
    for t in TEMI:
        for p in t.get("parole") or [t["nome"]]:
            q = norm(p).strip()
            if len(q) > 1 and re.search(r"(^|[^a-z0-9])" + re.escape(q) + r"([^a-z0-9]|$)", tx):
                out.append(t["nome"])
                break
    return out


def main():
    opzioni()
    visti = set()
    if os.path.exists(VISTI):
        with open(VISTI) as fv:
            visti = set(fv.read().split())
    nuovi, esiti = [], {}
    limite = (datetime.now(timezone.utc) - timedelta(days=FRESCO)).date().isoformat()
    for fo in fonti():
        nome, filtro = fo["nome"], fo["filtro"]
        try:
            el = leggi(fo["tipo"], fo["url"])
        except Exception as e:
            esiti[nome] = f"errore: {type(e).__name__}"
            continue
        n = 0
        for titolo, link, d, luogo in el:
            titolo = pulisci(titolo)
            if not d or d < limite:
                continue
            if not titolo or not link or (filtro and not re.search(filtro, titolo, re.I)):
                continue
            link = re.sub(r"^http://", "https://", link)
            h = hashlib.sha1(link.encode()).hexdigest()[:12]
            if h in visti:
                continue
            visti.add(h)
            x = {"id": h, "fonte": nome, "campo": fo["campo"], "canale": fo["canale"], "agente": fo["agente"], "titolo": titolo[:220], "link": link, "data": d}
            if luogo:
                x["luogo"] = luogo
            tt = temi_di(titolo + " " + nome)
            if tt:
                x["temi"] = tt
            nuovi.append(x)
            n += 1
            if n >= MAX:
                break
        esiti[nome] = n
    with open(OUT, "w") as fo:
        json.dump({"giro": datetime.now(timezone.utc).isoformat(timespec="minutes"), "esiti": esiti, "nuovi": nuovi}, fo, ensure_ascii=False, indent=1)
    if "--segna" in sys.argv:
        with open(VISTI, "a") as f:
            f.writelines(x["id"] + "\n" for x in nuovi)
    print(json.dumps(esiti, ensure_ascii=False, indent=1), f"\ntotale nuovi: {len(nuovi)}")


if __name__ == "__main__":
    main()
