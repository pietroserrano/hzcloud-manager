# HzCloud Manager — GitHub Action

GitHub Action per gestire i server **Hetzner Cloud** direttamente dai tuoi workflow.

---

## ✨ Funzionalità supportate

| Azione | Descrizione |
|---|---|
| `shutdown` | Spegne uno o più server (graceful shutdown) |
| `power_on` | Accende uno o più server |

---

## 📥 Input

| Nome | Obbligatorio | Default | Descrizione |
|---|---|---|---|
| `token` | ✅ | — | API token di Hetzner Cloud |
| `servers` | ✅ | — | Nomi dei server separati da virgola (es. `"web-01,db-01"`) |
| `action` | ✅ | `shutdown` | Azione da eseguire: `shutdown` oppure `power_on` |

---

## 🔐 Prerequisiti

Aggiungi il token API di Hetzner Cloud come **secret** nel tuo repository GitHub:

1. Vai su **Settings → Secrets and variables → Actions**
2. Clicca su **New repository secret**
3. Nome: `HCLOUD_TOKEN` — Valore: il tuo token Hetzner Cloud

> Puoi generare un token dalla [Hetzner Cloud Console](https://console.hetzner.cloud/) → progetto → **Security → API Tokens**.

---

## 🚀 Esempi d'uso

### Spegnere server al termine di una pipeline

```yaml
name: Deploy & Shutdown

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      # ... altri step di deploy ...

      - name: Spegni server di staging
        uses: pietroserrano/hzcloud-manager@v1.0
        with:
          token: ${{ secrets.HCLOUD_TOKEN }}
          servers: "staging-01,staging-02"
          action: shutdown
```

---

### Accendere un server prima del deploy e spegnerlo dopo

```yaml
name: Deploy con gestione server

on:
  workflow_dispatch:

jobs:
  manage-server:
    runs-on: ubuntu-latest
    steps:
      - name: Accendi il server
        uses: pietroserrano/hzcloud-manager@v1.0
        with:
          token: ${{ secrets.HCLOUD_TOKEN }}
          servers: "prod-01"
          action: power_on

      # ... step di deploy ...

      - name: Spegni il server
        uses: pietroserrano/hzcloud-manager@v1.0
        with:
          token: ${{ secrets.HCLOUD_TOKEN }}
          servers: "prod-01"
          action: shutdown
```

---

### Spegnimento programmato (cron)

```yaml
name: Spegnimento notturno

on:
  schedule:
    - cron: '0 22 * * 1-5'  # Ogni giorno feriale alle 22:00 UTC

jobs:
  shutdown:
    runs-on: ubuntu-latest
    steps:
      - name: Spegni server di sviluppo
        uses: pietroserrano/hzcloud-manager@v1.0
        with:
          token: ${{ secrets.HCLOUD_TOKEN }}
          servers: "dev-01,dev-02,dev-03"
          action: shutdown
```

---

## 🛠 Test in locale

Per testare l'action sul tuo PC senza passare da GitHub:

```bash
# 1. Imposta il token
export HCLOUD_TOKEN="il_tuo_token"

# 2. (Opzionale) Personalizza server e azione inline
INPUT_SERVERS="dev-01" INPUT_ACTION="shutdown" ./test_local.sh

# oppure modifica direttamente test_local.sh e lancia:
./test_local.sh
```

---

## 📦 Struttura del progetto

```
hzcloud-manager/
├── action.yml        # Definizione della GitHub Action
├── main.py           # Logica principale
├── requirements.txt  # Dipendenze Python (hcloud)
├── test_local.sh     # Script per test in locale
└── README.md
```

---

## 📄 Licenza

MIT

