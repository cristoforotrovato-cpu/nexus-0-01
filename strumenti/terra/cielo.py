"""Il cielo vero per la Watchtower, da d3-celestial (BSD-3; stelle dal catalogo HYG, CC BY-SA).

Uso: python3 cielo.py <cartella data di d3-celestial> <cartella terra dell'app>
Scrive stelle.json: per ogni stella 4 interi (ascensione retta - 180 e declinazione in
centesimi di grado, magnitudine e indice di colore B-V in centesimi). La via lattea
resta generata nello shader, allineata al piano galattico vero.
"""
import sys, os, json

src, out = sys.argv[1], sys.argv[2]
st = json.load(open(os.path.join(src, 'stars.6.json')))['features']
buf = []
for f in st:
    ra, de = f['geometry']['coordinates']; p = f['properties']
    try: bv = float(p.get('bv') or .6)
    except ValueError: bv = .6
    buf += [round((ra % 360) * 100) - 18000, round(de * 100), round(p['mag'] * 100), round(bv * 100)]
json.dump(buf, open(os.path.join(out, 'stelle.json'), 'w'), separators=(',', ':'))

print(len(st), 'stelle;', os.path.getsize(os.path.join(out, 'stelle.json')), 'byte')
