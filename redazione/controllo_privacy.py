"""Controllo privacy dei file di un ciclo di ricerca (carta etica, §1).

Cerca nei file di testo indicati possibili dati personali: email, numeri di
telefono, codici fiscali, IBAN, handle social. Un riscontro NON è una condanna:
è un punto che Cassius deve giustificare (es. contatto istituzionale pubblico)
o togliere. Nel dubbio si toglie.

Uso:   python3 redazione/controllo_privacy.py <file o cartella> [...]
Esito: codice 0 se nessun riscontro, 1 se ci sono punti da giustificare.
"""
import re
import sys
from pathlib import Path

ESTENSIONI = {".md", ".txt", ".csv", ".json", ".py", ".html", ".yml", ".yaml"}

CONTROLLI = {
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
    "telefono": re.compile(r"(?<![\w.])(?:\+39[\s.-]?)?(?:3\d{2}[\s.-]?\d{3}[\s.-]?\d{4}|3\d{2}[\s.-]?\d{6,7}|0\d{1,3}[\s.-]?\d{6,8})(?![\w.])"),
    "codice fiscale": re.compile(r"\b[A-Z]{6}\d{2}[A-EHLMPR-T]\d{2}[A-Z]\d{3}[A-Z]\b", re.I),
    "IBAN": re.compile(r"\bIT\d{2}[A-Z]\d{10}[0-9A-Z]{12}\b", re.I),
    "handle social": re.compile(r"(?<![\w.@/])@[A-Za-z0-9_.]{3,30}\b"),
}

# Ammessi perché pubblici e della testata, o tecnici.
AMMESSI = {
    "@nexus_0.01", "@umanista.digitale", "noreply@anthropic.com",
}


def file_da_controllare(percorsi):
    for p in map(Path, percorsi):
        if p.is_dir():
            yield from (f for f in sorted(p.rglob("*")) if f.is_file() and f.suffix.lower() in ESTENSIONI)
        elif p.is_file():
            yield p


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    riscontri = 0
    for f in file_da_controllare(argv):
        try:
            righe = f.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as e:
            print(f"! non leggibile: {f} ({e})")
            continue
        for n, riga in enumerate(righe, 1):
            for tipo, rx in CONTROLLI.items():
                for m in rx.finditer(riga):
                    valore = m.group(0)
                    if valore.lower() in AMMESSI:
                        continue
                    if tipo == "handle social" and valore[1:].lower() in {"param", "dataclass", "property", "staticmethod",
                                                                          "media", "import", "keyframes", "font-face", "supports", "page"}:
                        continue
                    riscontri += 1
                    print(f"{f}:{n}: [{tipo}] {valore}")
    if riscontri:
        print(f"\n{riscontri} punto/i da giustificare o togliere (carta etica §1). Nel dubbio si toglie.")
        return 1
    print("Nessun possibile dato personale trovato.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
