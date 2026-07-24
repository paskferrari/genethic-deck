# GenEthic Deck — Style Guide & snippet

Slide 1280×720. CSS completo già in `assets/template.html` (`:root` variabili + classi).
Copia i blocchi qui sotto dentro una `<section class="slide">…</section>`.

## Palette
| Ruolo | Var | Hex |
|---|---|---|
| Verde primario | `--g-600` | `#1B7A3A` |
| Verde scuro (slide dark / header tabelle) | `--g-800` | `#0E3A26` |
| Lime accento | `--lime` / `--lime-2` | `#4FB22B` / `#7BD84A` |
| Ink (testo) | `--ink` | `#0A1F14` |
| Paper (sfondo chiaro) | `--paper` | `#F3F6F1` |
| Ambra (attenzione) | `--amber` | `#B8860B` |
| Rosso (esito negativo) | `--red` | `#B0341F` |

Testo/numero evidenziato: `<span class="grad">…</span>` (gradiente verde→lime).

## Anatomia di una slide chiara
```html
<section class="slide">
  <div class="pad">
    <div class="kick">01 · Sezione</div>
    <h1 style="margin-top:14px;font-size:40px">Titolo</h1>
    <!-- contenuto -->
  </div>
  <div class="ft"><span><b>Nome progetto</b> · sottotitolo</span><span>02</span></div>
</section>
```

## Cover (foto full-bleed)
```html
<section class="slide dark on-photo">
  <div class="photo" style="background-image:url('img/solar-rooftop-hq.jpg')"></div>
  <div class="scrim" style="background:linear-gradient(180deg,rgba(4,25,15,.12),rgba(4,25,15,.28) 46%,rgba(4,25,15,.9))"></div>
  <div class="pad" style="position:relative;justify-content:space-between">
    <div class="chip"><span class="dot"></span>PROGETTO · GenEthic</div>
    <div>
      <div class="kick">Sottotitolo</div>
      <h1 style="font-size:66px;margin-top:20px">Titolo <span class="grad">chiave</span>.</h1>
      <p class="lead" style="margin-top:22px">Contesto: chi, cosa, quando.</p>
    </div>
    <div style="font-size:16px;color:rgba(255,255,255,.78)">Autore · nota</div>
  </div>
</section>
```
Scrim: se la foto è **luminosa**, tieni il gradiente leggero in alto e più scuro in basso
(così il testo in basso resta leggibile). Non annerire tutta l'immagine.

## Tabella dati
```html
<table class="tbl sm">
  <tr><th style="width:42%">Campo</th><th>Valore</th></tr>
  <tr><td>Voce</td><td class="val">123 €</td></tr>
  <tr class="hi"><td>Totale</td><td class="val">456 <span class="u">€/anno</span></td></tr>
</table>
```
`.tbl.sm` = versione compatta (usala quando ci sono molte righe). `tr.hi` = riga evidenziata.
Due tabelle affiancate: wrappale in `style="display:grid;grid-template-columns:1.15fr .85fr;gap:22px"`.

## Numeri grandi
```html
<div class="stats">
  <div class="stat"><div class="n grad">118.942</div><div class="l">didascalia</div></div>
  <div class="stat"><div class="n grad">1,27<span style="font-size:30px">M</span></div><div class="l">didascalia</div></div>
</div>
```

## Schede
```html
<div class="cards c3">
  <div class="card"><div class="ic">⚡</div><div class="t">Titolo</div><div class="d">Testo.</div></div>
</div>
```
`.c2 .c3 .c4` = 2/3/4 colonne. Numero grande in card: `<div class="big grad">30%</div>`.

## Box di segnalazione
```html
<div class="box warn"><span class="bi">⚠</span><div><b>ATTENZIONE:</b> …</div></div>
<div class="box opp"><span class="bi">✦</span><div><b>OPPORTUNITÀ:</b> …</div></div>
```

## Formula / valore calcolato
```html
<span class="fx">I = P·1000 / (√3·400·cos φ) = <b style="color:var(--g-600)">1.148 A</b></span>
```

## Elenco puntato (riepilogo)
```html
<div class="rows">
  <div class="rw"><div class="n">!</div><div class="t"><b>Punto</b> — dettaglio.</div></div>
</div>
```
Su due colonne: wrappa in `style="display:grid;grid-template-columns:1fr 1fr;gap:14px 44px"`
con due `.rows` dentro.

## Slide "respiro" (dark) — una sola per deck
```html
<section class="slide dark">
  <div class="pad">
    <div class="kick">Messaggio chiave</div>
    <h1 style="margin-top:14px;font-size:44px">Il <span class="grad">beneficio</span> in una frase</h1>
    <p class="lead" style="margin-top:16px">Frase forte e sintetica.</p>
  </div>
  <div class="ft"><span><b>Progetto</b></span><span>05</span></div>
</section>
```

## Checklist finale (prima di consegnare)
- [ ] Ogni dato del sorgente è presente e corretto (numeri 1:1, niente inventati).
- [ ] Slide prevalentemente chiare; al massimo cover + 1 dark.
- [ ] Nessun testo tagliato / overflow (controlla le PNG in `.shots/`).
- [ ] Foto solo green/luminose. Nessuna foto dark industriale.
- [ ] Footer con numero pagina su tutte le slide interne.
- [ ] Titolo `<title>` e nome PDF sensati.
```
