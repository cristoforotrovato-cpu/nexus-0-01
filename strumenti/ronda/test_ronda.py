"""Prove della ronda senza rete: python3 -m unittest strumenti/ronda/test_ronda.py"""
import json, os, re, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ronda  # noqa: E402

CAMPI = {"digitale", "dati", "scienza", "terra", "vita", "salute", "sviluppo", "pace", "diritti", "istituzioni", "cultura"}
AGENTI = {"filo", "lucien", "cassius", "ambrose", "pascal", "vesper", "zephyr"}
TIPI = {"rss", "deu", "ckan", "gh", "openalex", "doaj", "zenodo", "usgs", "ingv", "osf", "biorxiv", "gbif", "europepmc", "trials"}
CHIAVI = {"id", "fonte", "campo", "canale", "agente", "titolo", "link", "data", "luogo", "temi"}

# Risposte finte, una per tipo di fonte. Contengono di proposito nomi di autori: non devono uscire.
FINTE = {
    "rss": b'<?xml version="1.0"?><rss xmlns:georss="http://www.georss.org/georss"><channel><item><title>Allerta &amp; prova</title><link>http://esempio.eu/a</link><pubDate>Mon, 14 Dec 2026 10:00:00 GMT</pubDate><georss:point>45.1 9.2</georss:point><author>Mario Rossi</author></item></channel></rss>',
    "openalex": {"results": [{"display_name": "Studio", "doi": "https://doi.org/10.1/x", "publication_date": "2026-12-10", "authorships": [{"author": {"display_name": "Anna Bianchi"}}]}]},
    "doaj": {"results": [{"id": "abc", "created_date": "2026-12-11T00:00:00Z", "bibjson": {"title": "Articolo", "link": [{"url": "https://rivista.org/1"}], "author": [{"name": "X"}]}}]},
    "zenodo": {"hits": {"hits": [{"created": "2026-12-12T00:00:00", "doi_url": "https://doi.org/10.5281/z", "metadata": {"title": "Dataset", "creators": [{"name": "Y"}]}}]}},
    "usgs": {"features": [{"properties": {"title": "M 5.0 - Test", "url": "https://earthquake.usgs.gov/e", "time": 1797300000000}, "geometry": {"coordinates": [100.123, 30.456, 10]}}]},
    "ingv": b"#EventID|Time|Latitude|Longitude|Depth/Km|Author|Catalog|Contributor|ContributorID|MagType|Magnitude|MagAuthor|EventLocationName|EventType\n123|2026-12-14T08:00:00|39.52|16.39|10|SURVEY-INGV||||ML|4.1|--|Acri (CS)|earthquake\n",
    "osf": {"data": [{"attributes": {"title": "Preprint", "date_created": "2026-12-13T00:00:00"}, "links": {"html": "https://osf.io/p"}}]},
    "biorxiv": {"collection": [{"title": "Bio", "doi": "10.1101/1", "version": "2", "date": "2026-12-09", "authors": "Z"}]},
    "gbif": {"results": [{"title": "Nuova specie", "key": "k1", "created": "2026-12-15T00:00:00"}]},
    "europepmc": {"resultList": {"result": [{"title": "Med", "source": "MED", "id": "1", "firstPublicationDate": "2026-12-07", "authorString": "W"}]}},
    "trials": {"studies": [{"protocolSection": {"identificationModule": {"nctId": "NCT1", "briefTitle": "Trial"}, "statusModule": {"studyFirstPostDateStruct": {"date": "2026-12-15"}}}}]},
    "deu": {"result": {"results": [{"id": "d1", "title": {"en": "EU data"}, "issued": "2026-12-01"}]}},
    "ckan": {"result": {"results": [{"id": "c1", "title": "Dati IT", "metadata_created": "2026-12-02"}]}},
}


def finto_get(tipo):
    v = FINTE[tipo]
    return lambda url, prove=2: v if isinstance(v, bytes) else json.dumps(v).encode()


class Catalogo(unittest.TestCase):
    def test_fonti_valide(self):
        with open(ronda.CATALOGO) as f:
            F = json.load(f)
        self.assertGreaterEqual(len(F), 40)
        self.assertEqual(len({f["nome"] for f in F}), len(F), "nomi doppi")
        for f in F:
            self.assertIn(f["campo"], CAMPI, f["nome"])
            self.assertIn(f["agente"], AGENTI, f["nome"])
            self.assertIn(f["tipo"], TIPI, f["nome"])
            self.assertTrue(f.get("licenza"), f["nome"] + ": manca la licenza")
            if f["tipo"] not in ("gh", "osf", "biorxiv"):
                self.assertTrue(f["url"].startswith("https://"), f["nome"])

    def test_ogni_campo_ha_fonti(self):
        with open(ronda.CATALOGO) as f:
            self.assertEqual({x["campo"] for x in json.load(f)}, CAMPI)

    def test_segnaposto_sostituiti(self):
        for f in ronda.fonti():
            self.assertNotRegex(f["url"], r"\{[A-Z0-9]+\}", f["nome"])
            if f["filtro"]:
                re.compile(f["filtro"])


class Adattatori(unittest.TestCase):
    def test_ogni_tipo_legge(self):
        for tipo in FINTE:
            with self.subTest(tipo=tipo), mock.patch.object(ronda, "get", finto_get(tipo)):
                url = "https://api.biorxiv.org/details/biorxiv/a/b/0" if tipo == "biorxiv" else "https://x"
                el = ronda.leggi(tipo, url)
                self.assertEqual(len(el), 1)
                titolo, link, data, luogo = el[0]
                self.assertTrue(titolo and link.startswith("http") and re.match(r"\d{4}-\d\d-\d\d", data))

    def test_luogo_dei_terremoti(self):
        with mock.patch.object(ronda, "get", finto_get("ingv")):
            self.assertEqual(ronda.leggi("ingv", "https://x")[0][3], [39.52, 16.39])
        with mock.patch.object(ronda, "get", finto_get("usgs")):
            self.assertEqual(ronda.leggi("usgs", "https://x")[0][3], [30.46, 100.12])
        with mock.patch.object(ronda, "get", finto_get("rss")):
            self.assertEqual(ronda.leggi("rss", "https://x")[0][3], [45.1, 9.2])


class Temi(unittest.TestCase):
    def test_riconosce_i_temi(self):
        with mock.patch.object(ronda, "TEMI", [{"nome": "AI Act", "parole": ["AI Act", "intelligenza artificiale"]}, {"nome": "Calabria", "parole": ["Calabria", "Acri"]}]):
            self.assertEqual(ronda.temi_di("Nuove linee guida sull'AI Act"), ["AI Act"])
            self.assertEqual(ronda.temi_di("Terremoto M4.1 · 4 km N Acri (CS)"), ["Calabria"])
            self.assertEqual(ronda.temi_di("L'Intelligenza Artificiale in Calabria"), ["AI Act", "Calabria"])
            self.assertEqual(ronda.temi_di("Paint act and acrylic"), [])


class Privacy(unittest.TestCase):
    def test_uscita_minima(self):
        """radar.json contiene solo i campi ammessi: mai autori, abstract o affiliazioni."""
        url = lambda t: ("https://api.biorxiv.org/details/biorxiv/a/b/0" if t == "biorxiv" else "https://x/") + "#" + t
        cat = [{"campo": "terra", "nome": t, "canale": "notizia", "agente": "lucien", "tipo": t, "url": url(t), "filtro": None, "licenza": "test"} for t in FINTE]
        get = lambda u, prove=2: finto_get(u.rsplit("#", 1)[1])(u)
        with tempfile.TemporaryDirectory() as d:
            cf, out = os.path.join(d, "fonti.json"), os.path.join(d, "radar.json")
            with open(cf, "w") as f:
                json.dump(cat, f)
            with mock.patch.multiple(ronda, CATALOGO=cf, OUT=out, VISTI=os.path.join(d, "visti.txt"), FRESCO=36500, get=get), \
                 mock.patch.object(sys, "argv", ["ronda.py"]), mock.patch("builtins.print"):
                ronda.main()
            with open(out) as f:
                nuovi = json.load(f)["nuovi"]
        self.assertEqual(len(nuovi), len(cat))
        testo = json.dumps(nuovi, ensure_ascii=False)
        for vietato in ("Mario Rossi", "Anna Bianchi", "creators", "author"):
            self.assertNotIn(vietato, testo)
        for x in nuovi:
            self.assertLessEqual(set(x), CHIAVI)
            self.assertTrue(x["link"].startswith("https://"), "i link http vanno portati a https")


if __name__ == "__main__":
    unittest.main()
