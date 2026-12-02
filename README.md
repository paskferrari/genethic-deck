# genethic-deck — Claude Code skill

Trasforma **qualsiasi documento** (PDF, relazione, bolletta, Word, testo, vecchia pptx) in una
**presentazione in stile GenEthic**, con la stessa grafica dell'app soci («Giardino»: fondo panna,
tessere salvia/sole/cielo/pesca, Bricolage Grotesque + DM Sans, pill nera). Output: **PDF pixel-perfect** (1280×720, una pagina per slide).

Basta dare a Claude Code un documento e chiedere «fammi un deck GenEthic» / «abbelliscimi questo»:
la skill legge il contenuto integrale, lo mappa in slide, riempie il template, usa le illustrazioni
dell'app (incluse in `assets/img/app/`), e genera il PDF — mantenendo **tutti i dati 1:1**.

> **Aggiornamento dicembre 2026:** nuovo stile come l'app. Lo stile precedente resta in
> `assets/template-classico-2026-11.html`. Per aggiornare: `git -C ~/.claude/skills/genethic-deck pull`.

## Installazione

Claude Code carica in automatico le skill che trova in `~/.claude/skills/`.

```bash
git clone https://github.com/paskferrari/genethic-deck.git ~/.claude/skills/genethic-deck
```

Poi, in una sessione Claude Code, la skill compare fra quelle disponibili e si attiva quando
chiedi un deck/una conversione in stile GenEthic (o invocala: `/genethic-deck`).

### Dipendenze per generare il PDF
```bash
pip install playwright pillow
```
Serve un **Chrome/Chromium di sistema** (non serve scaricare browser Playwright):
- Linux: `chromium-browser` / `chromium` / `google-chrome`
- macOS: Google Chrome in `/Applications`
- Windows: `chrome.exe` (o imposta la variabile `CHROME_PATH`)

## Uso manuale (senza Claude)
```bash
cp assets/template.html index.html
cp -r assets/img .   # include img/app/
# ...edita index.html con i tuoi contenuti...
python3 assets/build_pdf.py index.html Mio-Deck.pdf
```

## Cosa c'è dentro
| File | Ruolo |
|---|---|
| `SKILL.md` | istruzioni che Claude Code esegue (workflow doc→deck) |
| `assets/template.html` | template con CSS GenEthic + slide-esempio per ogni componente |
| `assets/build_pdf.py` | render HTML→PDF (Linux/macOS/Windows) |
| `assets/img/` | libreria foto green riutilizzabili, già in brand |
| `reference/style-guide.md` | palette, componenti, snippet copia-incolla, checklist |

## Regole di stile chiave
- Slide **prevalentemente chiare**; verde scuro solo per cover + 1 slide "respiro".
- Foto **solo green/luminose** (fotovoltaico, campi, comunità). Mai foto dark industriali cupe.
- **Fedeltà assoluta ai dati** del documento sorgente: numeri e tabelle 1:1.
