# GenEthic Deck — style guide «Giardino» (come l'app soci)

Slide 1280×720. CSS completo in `assets/template.html`.

## Token
| Ruolo | Var | Hex |
|---|---|---|
| Fondo | `--panna` / `--panna-2` | `#fbf8f0` / `#f1ede1` |
| Testo | `--inchiostro` | `#143224` (secondario `.7`, su tinta `.78`) |
| Pill nav | `--nero-pill` | `#16201a` |
| Primario / bottone | `--verde` | `#1f6b2c` |
| Tessere | `--salvia` `--sole` `--cielo` `--pesca` | `#d6e8c6` `#f7e7a8` `#d5e6ee` `#f6d9c7` |
| Tessera con testo bianco | `--cielo-profondo` | `#3e7c9b` |
| Decoro | `--giallo-sole` `--foglia` `--foglia-2` | `#f7d65a` `#7cbf5a` `#4fa63a` |
| Stato | `--ambra` `--rosso` | `#e0a058` `#a8362a` |
Font: Bricolage Grotesque (titoli, numeri) · DM Sans (testo) · DM Mono (codici). Raggi 28/24/16px.

## Snippet
```html
<section class="slide"><div class="pad">
  <span class="pill-nav"><span class="n">1</span>Sezione</span>
  <h2 style="margin-top:22px">Titolo che dice la cosa.</h2>
  <div class="grid g2" style="margin-top:26px">
    <div class="tile salvia"><div class="k">Etichetta</div><div class="num" style="margin-top:18px">64</div><div class="d">didascalia</div></div>
    <div class="tile cielo"><div class="k">Potenza</div><div class="num">3.367<small>kWp</small></div></div>
  </div>
</div><div class="ft"><img src="img/app/genethic-logo.webp" alt=""><span class="pg">02</span></div></section>
```
- Chip: `<span class="chip"><i></i>Misurato</span>` · `.chip.stima` · `.chip.attesa` · `.chip.vuoto`
- Elenco: `.lista > .r > .b(numero) + testo`
- Telefono: `.phone > .scr > img` (+ `.oscura` posizionate per coprire dati personali)
- Respiro: `<section class="slide notte">` con `.deco` sole+foglie a destra
- Griglie: `.grid.g2/.g3/.g4`

## Checklist
- [ ] Numeri 1:1 con fonte e data · [ ] una sola slide `.notte` · [ ] niente overflow nelle PNG
- [ ] colori tessere alternati · [ ] dati del socio oscurati per esterni
