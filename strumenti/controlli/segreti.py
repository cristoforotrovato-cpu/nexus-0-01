#!/usr/bin/env python3
"""Cerca nel repository chiavi, token ed email personali prima che finiscano online.

Uso: python3 strumenti/controlli/segreti.py   -> esce con codice 1 se trova qualcosa.
Controlla solo i file tracciati da git. Le eccezioni consentite stanno in CONSENTITI.
"""
import re, subprocess, sys

REGOLE = {
    "chiave privata": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "token GitHub": r"\b(ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}",
    "chiave Anthropic": r"\bsk-ant-[A-Za-z0-9_-]{20,}",
    "chiave OpenAI": r"\bsk-(proj-)?[A-Za-z0-9]{32,}",
    "chiave Google": r"\bAIza[0-9A-Za-z_-]{35}",
    "chiave AWS": r"\bAKIA[0-9A-Z]{16}\b",
    "token Slack": r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    "password in chiaro": r"(?i)\b(password|passwd|api[_-]?key|secret)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}
# Indirizzi pubblici e voluti (attribuzioni dei commit, contatti istituzionali).
CONSENTITI = re.compile(r"noreply@|@anthropic\.com|@example\.|@users\.noreply\.github\.com|@(garanteprivacy|gpdp|istat|agid)\.it|@[a-z0-9.-]*europa\.eu", re.I)
SALTA = re.compile(r"\.(jpg|jpeg|png|gif|webp|pdf|ico|woff2?|ttf|zip|gz|min\.js)$|(^|/)lib/addons/|package-lock\.json$", re.I)


def main():
    file = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.split("\n")
    trovati = []
    for f in filter(None, file):
        if SALTA.search(f):
            continue
        try:
            righe = open(f, encoding="utf-8").read().splitlines()
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
            continue
        for n, riga in enumerate(righe, 1):
            for nome, rx in REGOLE.items():
                for m in re.finditer(rx, riga):
                    if nome == "email" and CONSENTITI.search(m.group(0)):
                        continue
                    trovati.append(f"{f}:{n}: {nome}: {m.group(0)[:6]}…")
    for t in trovati:
        print(t)
    print(f"{len(trovati)} problemi trovati" if trovati else "Nessun segreto né email personale nei file tracciati.")
    sys.exit(1 if trovati else 0)


if __name__ == "__main__":
    main()
