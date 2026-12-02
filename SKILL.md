---
name: genethic-deck
description: Trasforma qualsiasi documento o brief (PDF, relazione, bolletta, Word, testo, pptx, appunti) in una presentazione/deck in stile GenEthic — lo stesso stile «Giardino» dell'app soci (panna, tessere salvia/sole/cielo/pesca, Bricolage Grotesque + DM Sans, pill nera), HTML→PDF pixel-perfect. Usala ogni volta che si chiede di "abbellire", "impaginare", "fare un deck/una presentazione GenEthic", o si passa un documento da convertire. Mantiene TUTTO il contenuto.
---

# GenEthic Deck — stile app «Giardino»

Dal 02/12/2026 il deck GenEthic **usa la grafica dell'app soci** (`app.genethic.it`), non più lo stile
keynote verde/lime con foto (archiviato in `assets/template-classico-2026-11.html` e
`reference/style-guide-classico-2026-11.md`: si usa solo se Piero lo chiede esplicitamente).
Token presi 1:1 dal CSS dell'app soci GenEthic.
Installazione/aggiornamento: `bash install.sh` (oppure `git -C ~/.claude/skills/genethic-deck pull`).

## Workflow
1. **Leggi tutto il sorgente.** Ogni numero 1:1, niente inventato. Cita fonte e data dei numeri in piccolo sulla slide.
2. **Mappa in slide** (8–12): cover → sezioni → (1 slide «respiro» scura) → prossimi passi.
3. **Copia** `assets/template.html` come `index.html`, la cartella `assets/img/` (con `app/`) accanto e
   `assets/build_pdf.py`. Il template ha 7 slide d'esempio con un componente ciascuna:
   duplica e sostituisci i testi.
4. **PDF:** `python3 build_pdf.py index.html Nome.pdf` (su **Windows**: `py build_pdf.py …`, perché
   `python3` lì è il collegamento al Microsoft Store) (serve solo `playwright`; Pillow è
   facoltativo; usa il Chromium di `~/.cache/ms-playwright` se non c'è Chrome di sistema).
5. **Verifica ogni PNG in `.shots/`**: niente overflow, niente testo sotto il footer, niente
   card mezze vuote. Correggi e rigenera.

## Regole di stile (non negoziabili)
- Fondo **panna** `#fbf8f0`, testo **inchiostro** `#143224`. Una sola slide `.notte` (scura) per deck.
- Contenuto in **tessere a tinta** arrotondate (28px): `.salvia` `.cielo` `.sole` `.pesca` `.crema`
  `.bianca`, e `.profondo`/`.verde` con testo bianco. Mai due tessere adiacenti dello stesso colore.
- Titoli **Bricolage Grotesque** 700 stretti; testo **DM Sans**; codici/URL **DM Mono** (`.mono`).
- Etichetta di sezione = **pill nera** della nav (`.pill-nav` con numero nel pallino giallo).
- Stati come nell'app: `.chip` (verde = Misurato/c'è), `.chip.stima` (blu), `.chip.attesa` (ambra).
- Decoro = **sole giallo + foglie** (`.deco .sun/.leaf`), non foto stock. Immagini ammesse:
  illustrazioni dell'app in `img/app/` (`onb-*`, `pianta-*`, `vuoto-*`),
  schermate dell'app dentro `.phone`.
- Bottone/CTA `.btn` verde `#1f6b2c`. Footer `.ft`: logo GenEthic + numero pagina in pillola.
- **Privacy**: nelle schermate dell'app copri nome, avatar e codice del socio con `.oscura`
  (blur) se il deck va a esterni. Mai «versato» per il capitale: «sottoscritto».
- Fedeltà assoluta ai dati; una frase non verificata si ammorbidisce o si toglie.

## File
- `assets/template.html` — CSS completo + 7 slide d'esempio (cover salvia, testo+tessere, flusso a 3,
  respiro scuro, 4 tappe, elenco+telefoni, chi-fa-cosa).
- `assets/build_pdf.py` — HTML→PNG 2x→PDF.
- `assets/img/app/` — logo, marchio, illustrazioni e schermate dell'app (senza dati personali).
- `assets/img/` — le foto dello stile classico.
- `reference/style-guide.md` — token e snippet.
