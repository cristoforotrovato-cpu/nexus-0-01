"""Espressioni degli ologrammi: da un foglio 3x2 (originale + 5 varianti) a un atlante
di occhi e bocca allineato all'ologramma olo/<id>-c.jpg.

Uso: python3 espressioni.py <cartella_fogli> <cartella_olo>
I fogli si chiamano <id>.png o <id>.jpg; riquadri: 0 originale, 1 occhi chiusi,
2 occhi socchiusi, 3 «a», 4 «e», 5 «o».
Uscita: <cartella_olo>/<id>-v.jpg (5 celle CxC affiancate) e il riquadro del volto
(stampato come JSON) da copiare in FB dentro index.html.
"""
import sys, json, glob, os
import numpy as np
from PIL import Image, ImageFilter

W, H, C = 512, 1024, 176          # misure dell'ologramma e lato della cella
# occhi (v) e bocca (u,v) in coordinate dell'immagine, misurati sui ritratti
LM = {'filo': (.122, .502, .149), 'lucien': (.175, .47, .2), 'cassius': (.109, .498, .142),
      'ambrose': (.101, .467, .127), 'pascal': (.122, .502, .158), 'vesper': (.117, .503, .145),
      'zephyr': (.137, .478, .163)}

def arr(im): return np.asarray(im, dtype=np.float32)

def blur(a, r):
    return arr(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)))

def main(src, olo):
    out = {}
    for f in sorted(glob.glob(os.path.join(src, '*.*'))):
        a = os.path.splitext(os.path.basename(f))[0]
        if a not in LM: continue
        S = Image.open(f).convert('RGB'); tw, th = S.width // 3, S.height // 2
        T = [arr(S.crop(((i % 3) * tw, (i // 3) * th, (i % 3) * tw + tw, (i // 3) * th + th)).resize((W, H), Image.LANCZOS)) for i in range(6)]
        O = arr(Image.open(os.path.join(olo, a + '-c.jpg')).convert('RGB'))
        ev, mu, mv = LM[a]
        cx, cy = int(mu * W), int((ev + mv) / 2 * H)
        x0, y0 = max(0, cx - C // 2), max(0, cy - C // 2)
        sl = (slice(y0, y0 + C), slice(x0, x0 + C))
        # correzione di colore a bassa frequenza tra il foglio e l'ologramma
        corr = blur(O[sl], 6) - blur(T[0][sl], 6)
        cells = []
        for k in range(1, 6):
            d = np.abs(T[k][sl] - T[0][sl]).mean(2)
            m = (blur(d, 1.5) > 18).astype(np.float32)
            yy = np.arange(C, dtype=np.float32)[:, None]
            m = np.clip(blur(blur(m * 255, 3), 3) / 255 * 1.8, 0, 1)   # dilata e sfuma
            ey, my = ev * H - y0, mv * H - y0
            win = np.clip((ey + 18 - yy) / 8, 0, 1) if k <= 2 else np.clip((yy - (my - 16)) / 7, 0, 1)
            m = (m * win)[..., None]                     # occhi sopra, bocca sotto
            V = T[k][sl] + corr
            V = arr(Image.fromarray(np.clip(V, 0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.2, 70, 2)))
            cells.append(O[sl] * (1 - m) + V * m)
        atlas = np.concatenate(cells, 1)
        Image.fromarray(np.clip(atlas, 0, 255).astype(np.uint8)).save(os.path.join(olo, a + '-v.jpg'), quality=86)
        out[a] = [round(x0 / W, 4), round(y0 / H, 4), round(C / W, 4), round(C / H, 4)]
    print(json.dumps(out))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
