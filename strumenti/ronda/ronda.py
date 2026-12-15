#!/usr/bin/env python3
"""Ronda della Watchtower: legge canali ufficiali e tiene solo le novita.

Nessuna AI qui dentro, quindi zero token. Uso:
  python3 strumenti/ronda/ronda.py            -> scrive radar.json con i nuovi elementi
  python3 strumenti/ronda/ronda.py --segna    -> come sopra e li segna come visti
Solo fonti istituzionali o di ricerca; si salvano titolo, link e data, mai i testi.
"""
import hashlib, html, json, os, re, ssl, subprocess, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

QUI = os.path.dirname(os.path.abspath(__file__))
VISTI = os.path.join(QUI, "visti.txt")
OUT = os.path.join(QUI, "radar.json")
MAX = 8  # elementi per fonte

DIGITALE = r"digital|artificial intelligence|\bAI\b|\bIA\b|intelligenza artificiale|\bdata\b|\bdati\b|cyber|algoritm|platform|piattaform|online|internet|software|cloud|privacy|semiconductor|interoperab|identit"
STRETTO = r"digital|artificial intelligence|cyber|data protection|personal data|electronic communications|online platform|semiconductor|interoperab|\bdata act\b"
FRESCO = 45  # giorni: piu vecchio di cosi non e una novita

# (nome, canale, agente, tipo, url, filtro)
FONTI = [
    ("Commissione UE · Strategia digitale", "notizia", "lucien", "rss", "https://digital-strategy.ec.europa.eu/en/rss.xml", None),
    ("EUR-Lex · Nuova legislazione UE", "notizia", "lucien", "rss", "https://eur-lex.europa.eu/EN/display-feed.rss?rssId=162", STRETTO),
    ("Garante privacy", "notizia", "lucien", "rss", "https://www.garanteprivacy.it/o/gpdp-rss/rss?t=news", None),
    ("AgID", "notizia", "lucien", "rss", "https://www.agid.gov.it/it/rss.xml", None),
    ("Istat", "notizia", "pascal", "rss", "https://www.istat.it/feed/", None),
    ("Eurostat · Notizie", "notizia", "pascal", "rss", "https://ec.europa.eu/eurostat/en/search?p_p_id=estatsearchportlet_WAR_estatsearchportlet&p_p_lifecycle=2&p_p_state=maximized&p_p_mode=view&p_p_resource_id=atom&_estatsearchportlet_WAR_estatsearchportlet_collection=CAT_EURNEW", None),
    ("arXiv · Computer e societa", "ricerca", "zephyr", "rss", "https://rss.arxiv.org/rss/cs.CY", None),
    ("CORDIS · Risultati ricerca UE", "ricerca", "zephyr", "rss", "https://cordis.europa.eu/search?q=contenttype%3D%27article%27%20AND%20language%3D%27en%27&format=rss&p=1&num=30&srt=/article/contentUpdateDate:decreasing", DIGITALE),
    ("data.europa.eu · Nuovi dataset", "strumento", "pascal", "deu", "https://data.europa.eu/api/hub/search/search?limit=30&sort=issued%2Bdesc&q=digital", None),
    ("dati.gov.it · Nuovi dataset", "strumento", "pascal", "ckan", "https://www.dati.gov.it/opendata/api/3/action/package_search?rows=100&sort=metadata_created%20desc", DIGITALE),
    ("GitHub · Strumenti open source", "strumento", "lucien", "gh", "govtech digital-public-goods open-data digital-transformation", None),
]


def ctx():
    c = ssl.create_default_context()
    if os.path.exists("/root/.ccr/ca-bundle.crt"):
        c.load_verify_locations("/root/.ccr/ca-bundle.crt")
    return c


def get(url):
    r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 NexusRonda"})
    with urllib.request.urlopen(r, timeout=30, context=ctx()) as f:
        return f.read()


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
        out.append((pulisci(f["title"].text if "title" in f else ""), (href or "").strip(), data_iso(d)))
    return out


def leggi(tipo, url):
    if tipo == "rss":
        return leggi_rss(get(url))
    if tipo == "deu":
        js = json.loads(get(url))["result"]["results"]
        return [((r.get("title") or {}).get("it") or (r.get("title") or {}).get("en") or "", "https://data.europa.eu/data/datasets/" + r["id"], (r.get("issued") or "")[:10]) for r in js]
    if tipo == "ckan":
        js = json.loads(get(url))["result"]["results"]
        return [(r["title"], "https://www.dati.gov.it/view-dataset/dataset?id=" + r["id"], (r.get("metadata_created") or "")[:10]) for r in js]
    if tipo == "gh":
        da = (datetime.now(timezone.utc) - timedelta(days=FRESCO)).date().isoformat()
        js = []
        for t in url.split():
            q = f"topic:{t} stars:>10 pushed:>{da}"
            js += json.loads(subprocess.run(["gh", "api", "-X", "GET", "search/repositories", "-f", "q=" + q, "-f", "sort=stars", "-f", "per_page=3"], capture_output=True, text=True, check=True).stdout)["items"]
        return [(f'{r["full_name"]}: {r.get("description") or ""}'[:200], r["html_url"], (r.get("pushed_at") or "")[:10]) for r in js if r.get("license")]
    return []


def main():
    visti = set(open(VISTI).read().split()) if os.path.exists(VISTI) else set()
    nuovi, esiti = [], {}
    limite = (datetime.now(timezone.utc) - timedelta(days=FRESCO)).date().isoformat()
    for nome, canale, agente, tipo, url, filtro in FONTI:
        try:
            el = leggi(tipo, url)
        except Exception as e:
            esiti[nome] = f"errore: {type(e).__name__}"
            continue
        n = 0
        for titolo, link, d in el:
            if not d or d < limite:
                continue
            if not titolo or not link or (filtro and not re.search(filtro, titolo, re.I)):
                continue
            h = hashlib.sha1(link.encode()).hexdigest()[:12]
            if h in visti:
                continue
            visti.add(h)
            nuovi.append({"id": h, "fonte": nome, "canale": canale, "agente": agente, "titolo": titolo[:220], "link": link, "data": d})
            n += 1
            if n >= MAX:
                break
        esiti[nome] = n
    json.dump({"giro": datetime.now(timezone.utc).isoformat(timespec="minutes"), "esiti": esiti, "nuovi": nuovi}, open(OUT, "w"), ensure_ascii=False, indent=1)
    if "--segna" in sys.argv:
        with open(VISTI, "a") as f:
            f.writelines(x["id"] + "\n" for x in nuovi)
    print(json.dumps(esiti, ensure_ascii=False, indent=1), f"\ntotale nuovi: {len(nuovi)}")


if __name__ == "__main__":
    main()
