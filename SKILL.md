---
name: genethic-deck
description: Trasforma qualsiasi documento (PDF, relazione, bolletta, Word, testo, pptx) in una presentazione/deck in stile GenEthic — keynote editoriale verde/lime, HTML→PDF pixel-perfect. Usa questa skill ogni volta che l'utente chiede di "abbellire", "impaginare", "fare un deck/una presentazione in stile GenEthic", o passa un documento da convertire. Mantiene TUTTO il contenuto, aggiunge immagini green luminose come asset.
---

# GenEthic Deck — da documento a presentazione

Converti un documento sorgente in un deck a slide (1280×720) nello stile **GenEthic**:
keynote editoriale, verde foglia + lime, bianco caldo, font Inter + Fraunces.
Output finale: **PDF pixel-perfect** (una pagina per slide).

## Quando usarla
Ogni volta che l'utente fornisce un contenuto (PDF, relazione tecnica, bolletta, analisi,
documento Word, testo incollato, vecchia pptx) e vuole trasformarlo in una presentazione
curata in brand GenEthic. Frasi tipo: «abbelliscimi questo», «fammi un deck GenEthic»,
«impagina in stile GenEthic», «converti questo documento».

## Workflow (segui in ordine)

1. **Leggi TUTTO il documento sorgente.** Estrai ogni dato: numeri, tabelle, importi,
   anomalie, note. **Non perdere né inventare nulla** — i numeri sono spesso reali e riservati.
   Se è un PDF con tabelle, riportale fedelmente.

2. **Mappa il contenuto in slide.** Una sezione logica = una slide. Tipico:
   - Slide 1 = **cover** (titolo grande, sottotitolo, dati identificativi chiave, foto).
   - Slide intermedie = una per sezione/tema (dati, costi, anomalie, calcoli, proposta…).
   - Ultima = **riepilogo / prossimi passi / disclaimer**.
   Punta a 8–14 slide. Se una slide è troppo densa, spezzala in due.

3. **Copia il template.** Duplica `assets/template.html` come `index.html` nella cartella di
   lavoro, e copia la cartella `assets/img/` accanto. Poi riempi le `<section class="slide">`
   con i componenti (tabelle, stats, card, box, formule, timeline) — vedi `reference/style-guide.md`.

4. **Immagini.** Servono foto **green, luminose, ottimistiche** (fotovoltaico, tetti solari,
   campi, comunità, energia pulita). Due strade:
   - **Riusa** un asset da `assets/img/` (già in brand): `solar-rooftop-hq.jpg` (cover ideale),
     `aerial-nodes.jpg`, `tech-roof.png`, `wind-solar.jpg`, `cer-village.png`,
     `youth-solar.jpg`, `community-crop.jpg`, `horizon.png`.
   - **Genera HQ nuove** se il tema lo richiede: usa Gemini (`gemini.google.com`, via browser)
     o un altro generatore. Prompt sempre in chiave **luminosa/green** (cielo azzurro, luce
     naturale). Scarica a grandezza originale, mettile in `img/`.
   - ⛔ **MAI foto dark/industriali cupe** (cabine elettriche buie, toni neri): non sono GenEthic.

5. **Genera il PDF:** `python3 build_pdf.py index.html Nome-Deck.pdf`
   (requisiti: `pip install playwright pillow` + Chrome/Chromium di sistema).

6. **Verifica.** Apri le PNG in `.shots/` e controlla ogni slide: niente testo tagliato,
   niente overflow, tabelle leggibili. Se una slide sfora, riduci font/righe o spezzala.

## Regole di stile (non negoziabili)
- **Slide prevalentemente CHIARE** (`class="slide"`, sfondo bianco caldo). Usa `.dark`
  (verde scuro) con parsimonia: **solo cover** (`.dark.on-photo`) **+ 1 slide "respiro"** per
  il messaggio chiave. Un deck tutto scuro NON è GenEthic.
- Palette: verde `--g-600 #1B7A3A`, lime `--lime #4FB22B` / `--lime-2 #7BD84A`, ink `#0A1F14`,
  paper `#F3F6F1`. Numeri/parole chiave con `.grad` (gradiente verde→lime).
- Font: **Inter** (testo) + **Fraunces** (`.serif`, per citazioni/formule).
- Box di segnalazione: `.box.warn` (ambra = attenzione/anomalia), `.box.opp` (verde = opportunità).
- Ogni slide (tranne cover/closing full) ha il footer `.ft` con nome progetto + numero pagina.
- **Fedeltà assoluta ai dati.** Replica tabelle e importi 1:1. Non arrotondare, non riassumere
  via i numeri.

## Componenti disponibili
Documentati con esempi in `reference/style-guide.md`. In breve:
`.tbl` tabella dati · `.stats` numeri grandi · `.cards .c2/.c3/.c4` schede · `.box.warn/.opp`
callout · `.fx` formula/codice · `.rows` elenco puntato · `.flow` 3 nodi valore ·
`.tl` timeline 3 step · `.split` testo+foto · `.chip` logo · `.pill` etichetta.

## File della skill
- `assets/template.html` — template con CSS completo + slide-esempio per ogni componente.
- `assets/build_pdf.py` — render HTML→PDF (Linux/macOS/Windows).
- `assets/img/` — libreria foto green riutilizzabili, in brand.
- `reference/style-guide.md` — palette, componenti, snippet copia-incolla, checklist.
