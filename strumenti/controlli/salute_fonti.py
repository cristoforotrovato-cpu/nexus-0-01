#!/usr/bin/env python3
"""Riassume l'esito di un giro della ronda e fallisce se qualche fonte non risponde.

Uso: python3 strumenti/controlli/salute_fonti.py strumenti/ronda/radar.json
"""
import json, sys

with open(sys.argv[1]) as f:
    esiti = json.load(f)["esiti"]
errori = {k: v for k, v in esiti.items() if isinstance(v, str)}
print(f"## Salute delle fonti\n\n{len(esiti) - len(errori)} su {len(esiti)} rispondono.\n")
print("| Fonte | Novità |\n|---|---|")
for k, v in esiti.items():
    print(f"| {k} | {'❌ ' + v if isinstance(v, str) else v} |")
if errori:
    print(f"\n**Da controllare:** {', '.join(errori)}", file=sys.stderr)
sys.exit(1 if errori else 0)
