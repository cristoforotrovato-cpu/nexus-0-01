# ricerche/ — la catena di produzione delle ricerche

Qui la redazione lavora da sola: ogni **ciclo di ricerca** apre una cartella in `cicli/` e passa per i sette agenti, in quest'ordine:

```
Ambrose (controllo di novità) → Zephyr (deviazioni) + Lucien (ricognizione)
   → Filo (brief e sintesi) → Pascal (numeri riproducibili)
   → Cassius (APPROVED / EDITABILE) → [Filo corregge → Cassius]
   → Vesper (brief di regia, solo se APPROVED) → Ambrose (registri)
```

| File | Chi lo tiene | A cosa serve |
|---|---|---|
| `registro-ricerche.md` | Ambrose | tutto ciò che è stato ricercato: serve a non ripetersi |
| `coda-temi.md` | Ambrose | temi candidati, da Lucien, Zephyr, domande aperte, Direttore |
| `registro-estro.md` | Ambrose | idee di Zephyr non usate, in attesa del loro tempo |
| `domande-aperte.md` | Ambrose | i non-so, con data di ricontrollo |
| `cicli/AAAA-MM-GG-tema/` | tutti | un ciclo: `00-novita` → `09-chiusura` |

Avvio: in Claude Code, `/ciclo-ricerca` (tema scelto dalla redazione) oppure `/ciclo-ricerca <tema>`.
Gli agenti sono definiti in `.claude/agents/`; i loro volti in `redazione/`.

**Nulla di ciò che sta qui è pubblicato:** un ciclo APPROVED è materiale pronto per il Direttore, che ha l'ultima parola su cosa diventa post o paper.
