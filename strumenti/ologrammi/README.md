# Ologrammi in rilievo dai ritratti

`prep.py` trasforma i ritratti ufficiali in ologrammi per la Watchtower 3D:
1. **Scontorno** con rembg, modello `isnet-anime`, fatto per i personaggi anime. Toglie lo sfondo e l'etichetta del nome.
2. **Profondità** con MiDaS v2.1 small, in formato ONNX (licenza MIT, `github.com/isl-org/MiDaS/releases`). La mappa viene unita a una «gonfiatura» della sagoma e poi sfumata.
3. **Uscita** in `app/torre/prova/olo/`: `<agente>-c.jpg` è il colore; `<agente>-d.png` ha nel canale R la profondità e nel canale G la trasparenza. Il formato è 512×1024.

Installazione: `pip install "rembg[cpu]" onnxruntime scipy`. Il modello MiDaS va scaricato a parte, accanto allo script, come `midas-small.onnx`.

Nell'app ogni ritratto è un piano suddiviso in 72×144 quadrati: i vertici si spostano secondo la profondità e lo shader aggiunge scansione, bordo nel colore d'accento, respiro e capelli che ondeggiano.

La Terra usa le immagini NASA Blue Marble e Black Marble, di pubblico dominio, prese dal pacchetto `three-globe` (licenza MIT) e ridotte a 2048×1024. Il giorno e la notte sono calcolati sull'ora reale.
