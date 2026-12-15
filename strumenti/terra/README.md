# Terra e cielo dal vivo

Strumenti gratuiti, senza chiavi, per la Terra e il cielo della Watchtower.

| Script | Cosa fa | Fonte e licenza |
|---|---|---|
| `terra_oggi.py <cartella terra>` | Nuvole reali del giorno prima (mediana di Aqua, NOAA-20, NOAA-21, S-NPP e Terra, se disponibili; la mediana toglie il riflesso del Sole); dove non ci sono dati (notte polare) usa `nuvole-base.jpg`. Scrive `nuvole.jpg` e `oggi.json` con la data e gli elementi orbitali della ISS. | NASA GIBS (dati pubblici NASA), CelesTrak |
| `cielo.py <data d3-celestial> <cartella terra>` | Scrive `stelle.json`: 5 044 stelle fino alla magnitudine 6 (posizione, luminosità, colore). | d3-celestial (BSD-3), catalogo HYG (CC BY-SA 4.0) |

- La pagina dell'artifact non può scaricare nulla da fuori: i dati entrano come file pubblicati.
- La ISS si muove lo stesso in tempo reale, perché il browser ne calcola la posizione dagli elementi orbitali con satellite.js (MIT). Restano precisi per qualche giorno.
- L'aggiornamento è affidato alla ronda del lunedì (attività programmata). Serve il connettore degli artifact per pubblicare i file.
- Host di rete richiesti nell'ambiente: `gibs.earthdata.nasa.gov`, `celestrak.org`.
