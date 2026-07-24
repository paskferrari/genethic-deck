#!/usr/bin/env bash
# Installer one-shot della skill genethic-deck per Claude Code.
# Uso:  bash install.sh
set -e

DEST="$HOME/.claude/skills/genethic-deck"
REPO="https://github.com/paskferrari/genethic-deck.git"

echo "▸ Installazione skill GenEthic Deck per Claude Code…"

# 1) scarica / aggiorna la skill
if [ -d "$DEST/.git" ]; then
  echo "  • aggiorno la skill già presente"
  git -C "$DEST" pull --quiet
else
  mkdir -p "$HOME/.claude/skills"
  echo "  • clono la skill in $DEST"
  git clone --quiet "$REPO" "$DEST"
fi

# 2) dipendenze Python per generare il PDF
echo "▸ Installo le dipendenze Python (playwright + pillow)…"
python3 -m pip install --quiet --upgrade playwright pillow

# 3) controllo Chrome/Chromium
if command -v google-chrome >/dev/null 2>&1 || command -v chromium >/dev/null 2>&1 \
   || command -v chromium-browser >/dev/null 2>&1 \
   || [ -e "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ]; then
  echo "  • Chrome/Chromium trovato ✓"
else
  echo "  ⚠ Chrome/Chromium non trovato: installa Google Chrome per generare i PDF."
fi

echo ""
echo "✅ Fatto. La skill è in $DEST"
echo "   Apri Claude Code e scrivi, ad esempio:"
echo "     «trasforma questo documento in un deck stile GenEthic» (allega/indica il file)"
echo "   oppure invoca la skill con:  /genethic-deck"
