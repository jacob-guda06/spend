# spend

A personal, offline-first expense tracker built around one shared source of truth (**Python API + SQLite/SQL**) and two lightweight clients: an **Ubuntu terminal CLI** (`spend`) and a **mobile-first PWA** for your phone.

## Goals

- Log daily expenses in under two seconds from either the terminal or phone.
- Work cleanly offline using a local SQLite cache and outbox queue.
- Stay modular: domain rules live in one place (`core/`), decoupled from I/O, HTTP, and UI.
- Use integer minor units (centavos) for all storage and transport to avoid floating-point drift; format as `₱` only at the presentation layer.

---

## Architecture

```text
~/projects/spend/
├── core/               # Shared Python domain rules (no I/O, no HTTP, no CLI)
│   ├── models.py       # Validation, centavo math, date/month checks
│   └── schema.sql      # Shared SQLite/SQL table definitions
├── api/                # Python backend server (FastAPI or Flask)
│   ├── main.py         # HTTP routes (expenses, budgets, sync)
│   ├── auth.py         # Bearer token / API key check
│   └── db.py           # Server database connection & queries
├── cli/                # Ubuntu terminal tool (`spend`)
│   ├── cli.py          # Arg parsing, fixed-width tables, exit codes
│   ├── local_db.py     # Local SQLite cache + outbox queue
│   └── sync.py         # HTTP client pushing/pulling JSON to the API
├── web/                # Phone PWA (HTML/CSS + TypeScript or JS)
│   ├── manifest.json   # Enables "Add to Home Screen"
│   ├── sw.js           # Service worker for fast offline shell loading
│   └── app.ts          # Simple logging form & monthly summary view
└── tests/              # Unit tests for core rules, API routes, and sync logic
```
