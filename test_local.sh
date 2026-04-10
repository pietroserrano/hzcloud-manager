#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# test_local.sh — Simula l'invocazione di HzCloud Manager come GitHub Action
# Uso: ./test_local.sh
# ---------------------------------------------------------------------------

set -euo pipefail

# ── Configurazione ──────────────────────────────────────────────────────────
# Sostituisci con i tuoi valori reali oppure esportali prima di lanciare lo script:
#   export HCLOUD_TOKEN="il_tuo_token"

INPUT_TOKEN="${HCLOUD_TOKEN:-}"          # Legge da env o lascia vuoto
INPUT_SERVERS="your-server-name"            # Nomi dei server separati da virgola
INPUT_ACTION="power_on"                  # shutdown | power_on

# ── Validazione rapida ──────────────────────────────────────────────────────
if [[ -z "$INPUT_TOKEN" ]]; then
  echo "ERRORE: la variabile HCLOUD_TOKEN non è impostata."
  echo "Esportala prima di eseguire lo script:"
  echo "  export HCLOUD_TOKEN='il_tuo_token'"
  exit 1
fi

# ── Individua la directory dello script (funziona anche se invocato da altrove)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ── Attiva il virtualenv se presente ────────────────────────────────────────
if [[ -f "$SCRIPT_DIR/.venv/bin/activate" ]]; then
  # shellcheck disable=SC1091
  source "$SCRIPT_DIR/.venv/bin/activate"
  echo "[info] Virtualenv attivato: $SCRIPT_DIR/.venv"
fi

# ── Installa/aggiorna dipendenze ─────────────────────────────────────────────
echo "[info] Installazione dipendenze da requirements.txt..."
pip install -q -r "$SCRIPT_DIR/requirements.txt"

# ── Esecuzione ───────────────────────────────────────────────────────────────
echo ""
echo "======================================"
echo " HzCloud Manager — test locale"
echo "======================================"
echo " Action  : $INPUT_ACTION"
echo " Servers : $INPUT_SERVERS"
echo "======================================"
echo ""

export INPUT_TOKEN
export INPUT_SERVERS
export INPUT_ACTION

python "$SCRIPT_DIR/main.py"

