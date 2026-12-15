"""La Terra di ieri per la Watchtower: nuvole reali dai satelliti NASA e orbita della ISS.

Uso: python3 terra_oggi.py <cartella terra dell'app>   (es. app/torre/prova/terra)
Scarica da NASA GIBS (servizio pubblico, senza chiave) le immagini a colori veri del
giorno prima di tre satelliti (Aqua, NOAA-20, NOAA-21), ne ricava le nuvole togliendo
la superficie della Blue Marble e riempie le zone senza dati (notte polare) con la
mappa di base. Scrive nuvole.jpg e oggi.json (data, fonti, elementi orbitali ISS
presi da CelesTrak).
"""
import sys, os, io, json, datetime, urllib.request
import numpy as np
from PIL import Image, ImageFilter

QUI = os.path.dirname(os.path.abspath(__file__))
STRATI = ['MODIS_Aqua_CorrectedReflectance_TrueColor', 'VIIRS_NOAA20_CorrectedReflectance_TrueColor',
          'VIIRS_NOAA21_CorrectedReflectance_TrueColor', 'VIIRS_SNPP_CorrectedReflectance_TrueColor',
          'MODIS_Terra_CorrectedReflectance_TrueColor']
W, H = 2048, 1024

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'watchtower-terra'}), timeout=90) as r:
        return r.read()

def main(out):
    giorno = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)).strftime('%Y-%m-%d')
    bm = np.asarray(Image.open(os.path.join(out, 'giorno.jpg')).convert('RGB').resize((W, H)), np.float32) / 255
    bmin = bm.min(2)
    pile = []; usati = []
    for L in STRATI:
        u = ('https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.3.0'
             f'&LAYERS={L}&CRS=EPSG:4326&BBOX=-90,-180,90,180&WIDTH={W}&HEIGHT={H}&FORMAT=image/jpeg&TIME={giorno}')
        try: b = get(u)
        except Exception as e: print('salto', L, e); continue
        if len(b) < 60000: continue                       # strato vuoto per quel giorno
        im = np.asarray(Image.open(io.BytesIO(b)).convert('RGB'), np.float32) / 255
        v = im.max(2) > .04                               # zone con dati
        mn, mx = im.min(2), im.max(2)
        x = np.clip((mn - bmin * .9 - .12) / .43, 0, 1); x = x * x * (3 - 2 * x)
        bianco = x * np.clip(1 - (mx - mn) / .25, 0, 1)
        pile.append(np.where(v, bianco, np.nan)); usati.append(L.split('_')[1])
    if not usati: sys.exit('nessun dato NASA per ' + giorno)
    import warnings; warnings.simplefilter('ignore')
    P = np.stack(pile); valid = ~np.isnan(P).all(0)
    best = np.nan_to_num(np.nanmedian(P, 0))           # la mediana toglie il riflesso del Sole
    base = np.asarray(Image.open(os.path.join(QUI, 'nuvole-base.jpg')).convert('L').resize((W, H)), np.float32) / 255
    m = np.asarray(Image.fromarray((valid * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12)), np.float32) / 255
    nuv = best * m + base * (1 - m)
    nuv = np.asarray(Image.fromarray((np.clip(nuv, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)))
    Image.fromarray(nuv).save(os.path.join(out, 'nuvole.jpg'), quality=82)
    info = {'giorno': giorno, 'satelliti': usati, 'copertura': round(float(valid.mean()), 3)}
    try:
        t = get('https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE').decode().strip().splitlines()
        info['iss'] = [t[1].strip(), t[2].strip()]
    except Exception as e: print('ISS non aggiornata', e)
    old = os.path.join(out, 'oggi.json')
    if 'iss' not in info and os.path.exists(old): info['iss'] = json.load(open(old)).get('iss')
    json.dump(info, open(old, 'w'), ensure_ascii=False)
    print(json.dumps(info))

if __name__ == '__main__':
    main(sys.argv[1])
