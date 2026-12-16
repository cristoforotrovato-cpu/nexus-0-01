#!/bin/sh
# Rifà e verifica tutto ciò che si può rifare senza rete. Esce con errore al primo problema.
set -e
cd "$(dirname "$0")/.."
python3 -m unittest strumenti/ronda/test_ronda.py strumenti/fili/test_fili.py
python3 strumenti/controlli/segreti.py
python3 strumenti/app/indice.py
( cd strumenti/controlli/lint && { [ -d node_modules ] || npm ci --ignore-scripts -s; } && node lint.mjs )
node app/torre/test/smoke.js
echo "Tutto rifatto e verificato."
