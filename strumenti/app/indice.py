#!/usr/bin/env python3
"""Indice della Redazione per la Watchtower: paper, caroselli, calendario.

Legge solo file del repo (nessuna rete) e scrive:
  app/torre/prova/dati/redazione.json
  app/torre/prova/dati/slide/<kit>/<n>.webp   (miniature 540 px, leggere)
Uso: python3 strumenti/app/indice.py
"""
import json, re, pathlib
from datetime import datetime, timezone

R = pathlib.Path(__file__).resolve().parents[2]
OUT = R / 'app/torre/prova/dati'
MESI = {m: i + 1 for i, m in enumerate('gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre'.split())}


def data_it(s):
    """Prima data del testo, «13 dicembre 2026» o «15/12/2026» → ISO."""
    m = re.search(r'(\d{1,2})\s+(' + '|'.join(MESI) + r')\s+(\d{4})', s or '')
    if m:
        return f'{m[3]}-{MESI[m[2]]:02d}-{int(m[1]):02d}'
    m = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', s or '')
    return f'{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}' if m else None


def riga(testo, chiave):
    m = re.search(r'^\|\s*\*\*' + chiave + r'\*\*\s*\|\s*(.+?)\s*\|\s*$', testo, re.M)
    return m[1] if m else ''


def pulito(s, n=160):
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s or '')
    s = re.sub(r'[*_`]', '', s).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def errata(prog):
    f = R / 'paper' / prog / 'errata' / 'errata.md'
    if not f.exists():
        return []
    return [pulito(t, 120) for t in re.findall(r'^### (E-\d+ — .+)$', f.read_text(), re.M)]


def programmi():
    t = (R / 'paper/README.md').read_text()
    out = {}
    for m in re.finditer(r'^\|\s*\[([^\]]+)\]\(([\w-]+)/\)\s*\|\s*([^|]+)\|\s*([^|]+)\|', t, re.M):
        out[m[2]] = {'nome': m[1], 'tema': pulito(m[3], 140), 'stato': pulito(m[4], 90)}
    return out


def paper():
    progs = programmi()
    lista = []
    for f in sorted((R / 'paper').glob('*/[0-9][0-9][0-9]-*.md')):
        t = f.read_text()
        prog = f.parent.name
        tit = re.search(r'^# (.+)$', t, re.M)
        ver = riga(t, 'Versione')
        doi = riga(t, r'DOI di questa versione')
        post = riga(t, 'Post collegati')
        ers = errata(prog)
        lista.append({
            'id': f'{prog}-{f.stem[:3]}', 'programma': prog,
            'titolo': pulito(tit[1] if tit else f.stem, 140),
            'versione': (re.match(r'v[\d.]+', ver) or [''])[0],
            'data': data_it(ver) or data_it(riga(t, 'Data')),
            'doi': (re.search(r'10\.\d{4,}/\S+', doi) or [None])[0],
            'post': pulito(re.sub(r',?\s*Instagram.*$', '', post), 90) if data_it(post) else None,
            'uscita': data_it(post),
            'errata': len(ers), 'ultime_errata': ers[-2:],
            'file': str(f.relative_to(R)),
        })
    return lista, progs


def stato_kit(d):
    v = sorted(d.glob('cassius-verdetto*.md'), key=lambda p: (len(p.stem), p.stem))
    if not v:
        return 'in lavoro', None
    t = v[-1].read_text()
    m = re.findall(r'\*\*(APPROVED|EDITABILE)\*\*', t)
    return ('approvato' if m and m[-1] == 'APPROVED' else 'da correggere'), v[-1].stem.replace('cassius-verdetto', 'r1').lstrip('-') or 'r1'


def caroselli():
    from PIL import Image
    out = []
    for d in sorted((R / 'kit').glob('*/slide.json')):
        k = d.parent
        j = json.loads(d.read_text())
        st, giro = stato_kit(k)
        dest = OUT / 'slide' / k.name
        dest.mkdir(parents=True, exist_ok=True)
        sl = []
        for s in j.get('slides', []):
            png = k / 'slide' / f"slide-{s['n']}.png"
            if not png.exists():  # slide previste ma non nel post finale
                continue
            img = None
            if True:
                im = Image.open(png).convert('RGB')
                im.thumbnail((540, 675))
                img = f"dati/slide/{k.name}/{s['n']}.webp"
                im.save(OUT.parent / img, 'WEBP', quality=72, method=6)
            sl.append({'n': s['n'], 'codice': pulito(s.get('codice'), 40), 'titolo': pulito(s.get('titolo'), 140), 'img': img})
        out.append({'id': k.name, 'rubrica': pulito(j.get('rubrica'), 40), 'stato': st, 'giro': giro, 'slide': sl})
    return out


def main():
    p, progs = paper()
    c = caroselli()
    cal = sorted(({'data': x['uscita'], 'titolo': x['post'], 'paper': x['id']} for x in p if x['uscita'] and x['post']), key=lambda x: x['data'])
    conc = json.loads((R / 'strumenti/fili/concetti.json').read_text())
    j = {'generato': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), 'programmi': progs, 'paper': p, 'caroselli': c, 'calendario': cal, 'concetti': conc}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'redazione.json').write_text(json.dumps(j, ensure_ascii=False, separators=(',', ':')))
    print(f"paper {len(p)} · caroselli {len(c)} · uscite {len(cal)}")


if __name__ == '__main__':
    main()
