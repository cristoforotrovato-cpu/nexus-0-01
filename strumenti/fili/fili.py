#!/usr/bin/env python3
"""Fili della settimana: incroci tra fonti ufficiali, con ricorrenza nei giorni.

Stesso motore della vista «Fili» della Watchtower (concetti in concetti.json).
Nessuna rete, nessun costo: legge l'uscita di ronda.py e scrive un JSON.
Uso: python3 strumenti/fili/fili.py /tmp/settimana.json --out app/torre/fili/settimana.json
"""
import json, re, sys, unicodedata, pathlib
from datetime import datetime, timezone
from itertools import combinations

R = pathlib.Path(__file__).resolve().parents[2]
CONC = json.loads((R / 'strumenti/fili/concetti.json').read_text())
for c in CONC:
    c['rx'] = re.compile(c['re'], re.A)
NOME = {c['id']: c['nome'] for c in CONC}


def norm(t):
    return unicodedata.normalize('NFD', str(t or '').lower()).encode('ascii', 'ignore').decode()


def concetti(x):
    o = f"{x.get('titolo', '')} {x.get('perche', '')}"
    t = f' {norm(o)} '
    return [c['id'] for c in CONC if c['rx'].search(t) or (c['id'] == 'ia' and re.search(r'\bAI\b', o))]


def giorno(x):
    d = str(x.get('data') or '')
    m = re.match(r'(\d{4}-\d{2}-\d{2})', d)
    return m[1] if m else None


def paper_titoli():
    out = []
    for f in (R / 'paper').glob('*/[0-9][0-9][0-9]-*.md'):
        m = re.search(r'^# (.+)$', f.read_text(), re.M)
        if m:
            out.append(m[1].strip())
    return out


def calcola(items, n=8):
    M = {}
    for x in items:
        k = concetti(x)
        for a in k:
            M.setdefault(a, []).append(x)
        for a, b in combinations(sorted(k), 2):
            M.setdefault(f'{a}+{b}', []).append(x)
    pt = paper_titoli()
    out = []
    for key, s in M.items():
        ks = key.split('+')
        fonti = sorted({x.get('fonte', '') for x in s})
        campi = sorted({x.get('campo') or x.get('canale') or 'altro' for x in s})
        giorni = sorted({g for g in map(giorno, s) if g})
        if (len(ks) == 2 and len(s) < 2) or (len(ks) == 1 and len(fonti) < 3):
            continue
        sc = (len(fonti) * 2 + len(campi) * 1.5 + len(s) * .5 + len(giorni)) * (1 if len(ks) == 2 else .7)
        cop = next((p for p in pt if all(next(c for c in CONC if c['id'] == k)['rx'].search(f' {norm(p)} ') for k in ks)), None)
        out.append({'k': key, 'nome': ' × '.join(NOME[k] for k in ks), 'segnali': len(s), 'fonti': fonti[:8], 'n_fonti': len(fonti),
                    'campi': campi, 'giorni': len(giorni), 'paper_vicino': cop, 'sc': round(sc, 1),
                    'esempi': [{'fonte': x.get('fonte'), 'titolo': x.get('titolo', '')[:160], 'link': x.get('link')} for x in s[:4]],
                    '_ids': {x.get('id') or x.get('link') for x in s}})
    out.sort(key=lambda o: -o['sc'])
    fin = []
    for o in out:
        if any(o['_ids'] <= g['_ids'] and len(g['k'].split('+')) >= len(o['k'].split('+')) for g in fin):
            continue
        fin.append(o)
        if len(fin) >= n:
            break
    for o in fin:
        del o['_ids']
    return fin


def main():
    a = sys.argv[1:]
    src = json.loads(pathlib.Path(a[0]).read_text())
    items = src.get('nuovi') or src.get('schede') or []
    j = {'generato': datetime.now(timezone.utc).isoformat(timespec='minutes'), 'letti': len(items), 'fili': calcola(items)}
    if '--out' in a:
        p = pathlib.Path(a[a.index('--out') + 1])
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(j, ensure_ascii=False, indent=1))
    for o in j['fili']:
        print(f"{o['nome']}: {o['segnali']} segnali, {o['n_fonti']} fonti, {o['giorni']} giorni" + (f" · paper vicino: {o['paper_vicino']}" if o['paper_vicino'] else ''))


if __name__ == '__main__':
    main()
