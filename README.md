# 🔐 SecureVault

**A zero-knowledge secrets & environment variable manager with end-to-end encryption.**

Self-hostable. Open-source. Your server never sees your plaintext secrets.

---

## What is SecureVault?

SecureVault lets developers securely store, share, and inject `.env` secrets across projects — like a lightweight, self-hostable alternative to Doppler or 1Password Secrets.

The key design principle: **zero-knowledge encryption**. Secrets are encrypted on your machine before they ever touch the server. The server stores only ciphertext. Even if the server is compromised, your secrets remain safe.

```
┌──────────────────────────────────────────────────────┐
│                    YOUR MACHINE                       │
│                                                       │
│   vault set DB_URL postgres://...                     │
│        │                                              │
│        ▼                                              │
│   [AES-256 Encrypt with your Master Key]              │
│        │                                              │
│        ▼                                              │
│   ciphertext: Zm9vYmFyYmF6...  ──────────────────►  SERVER │
│                                                       │
│   Server stores ONLY ciphertext. Never plaintext.     │
└──────────────────────────────────────────────────────┘
```

---

## Features

- 🔐 **Zero-knowledge encryption** — AES-256 / Fernet; master key never leaves your machine
- 🖥️ **Python CLI** — full workflow: `register`, `init`, `login`, `create`, `set`, `get`, `push`, `pull`
- 🌐 **Web Dashboard** — React + TypeScript UI to manage vaults and secrets visually
- 🔑 **JWT Authentication** — secure login with refresh token rotation
- 🐳 **One-command Docker setup** — `docker compose up` runs the entire stack
- ✅ **Tested** — Pytest (backend + CLI) + Vitest (frontend)

---

## Tech Stack

| Layer        | Technology                                              |
|--------------|---------------------------------------------------------|
| CLI          | Python 3.12+, Typer, `cryptography` (Fernet / AES-256) |
| Back-end     | FastAPI, SQLAlchemy, PostgreSQL, Pytest                 |
| Front-end    | React 18, TypeScript, Vite, Tailwind CSS, Zustand, Vitest |
| Auth         | JWT (access + refresh tokens), bcrypt password hashing |
| DevOps       | Docker, Docker Compose                                  |

---

## Project Structure

```
securevault/
│
├── backend/                        # FastAPI server
│   ├── app/
│   │   ├── main.py                 # App entry point, CORS, router registration
│   │   ├── core/
│   │   │   ├── config.py           # Settings via pydantic-settings
│   │   │   ├── security.py         # JWT creation/verification, bcrypt
│   │   │   └── database.py         # SQLAlchemy engine + session factory
│   │   ├── models/
│   │   │   ├── user.py             # User ORM model
│   │   │   ├── vault.py            # Vault ORM model
│   │   │   └── secret.py           # Secret ORM model (stores ciphertext only)
│   │   ├── schemas/
│   │   │   ├── user.py             # Pydantic request/response schemas
│   │   │   ├── vault.py
│   │   │   └── secret.py
│   │   ├── routers/
│   │   │   ├── auth.py             # POST /auth/register, /auth/login, /auth/refresh
│   │   │   ├── vaults.py           # CRUD /vaults
│   │   │   └── secrets.py          # CRUD /vaults/{id}/secrets
│   │   └── services/
│   ├── tests/
│   │   ├── conftest.py             # Pytest fixtures (test DB, test client)
│   │   ├── test_auth.py            # Unit + integration tests for auth endpoints
│   │   ├── test_vaults.py          # Tests for vault CRUD
│   │   └── test_secrets.py         # Tests for secret CRUD
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/                       # React + TypeScript SPA
│   ├── src/
│   │   ├── main.tsx                # Vite entry point
│   │   ├── App.tsx                 # Router setup (React Router v6)
│   │   ├── index.css               # Tailwind CSS entry point
│   │   ├── lib/
│   │   │   ├── api.ts              # Axios instance for JWT auth
│   │   │   └── crypto.ts           # Web Crypto API: encrypt/decrypt in browser
│   │   ├── store/
│   │   │   └── authStore.ts        # Zustand store: user session, tokens
│   │   ├── pages/
│   │   │   ├── LoginPage.tsx
│   │   │   ├── DashboardPage.tsx   # List all vaults
│   │   │   └── VaultPage.tsx       # Individual vault: list/add/delete secrets
│   ├── public/
│   ├── index.html
│   ├── Dockerfile
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── tsconfig.json
│   └── package.json
│
├── cli/                            # Python CLI tool
│   ├── vault/
│   │   ├── __init__.py
│   │   ├── main.py                 # Typer app entry point
│   │   ├── crypto.py               # Fernet encryption/decryption + key generation
│   │   ├── config.py               # Local config (~/.vault/config.json)
│   │   ├── api.py                  # HTTP client to talk to back-end
│   │   └── commands/
│   │       ├── auth.py             # vault login, vault logout
│   │       ├── secrets.py          # vault set, vault get, vault delete
│   │       └── sync.py             # vault push, vault pull, vault export
│   ├── tests/
│   │   ├── test_crypto.py          # Unit tests for encryption primitives
│   │   ├── test_commands.py        # CLI command tests with mocked API
│   │   └── conftest.py
│   ├── requirements.txt
│   └── setup.py
│
├── docker-compose.yml              # One command: backend + frontend + postgres
├── .gitignore
└── README.md                       # This file
```

---

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.12+ (for CLI)

### 1. Clone and configure

```bash
git clone https://github.com/rakes-dev/securevault.git
cd securevault
```

Create a `.env` file in the project root (see `.env.example` for all options):

```env
# Backend
SECRET_KEY=your-super-secret-jwt-signing-key
DATABASE_URL=postgresql://postgres:postgres@db:5432/securevault
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
ALLOWED_ORIGINS=http://localhost:5173

# Frontend
VITE_API_BASE_URL=http://localhost:8000
```

### 2. Start the stack

```bash
docker compose up --build
```

This starts:
- **PostgreSQL** on port 5432
- **FastAPI back-end** on port 8000 (API docs: http://localhost:8000/docs)
- **React front-end** on port 5173

### 3. Install the CLI

```bash
cd cli
pip install -e .
```

### 4. Full workflow

```bash
# Step 1 — Create an account (stores JWT tokens locally)
vault register

# Step 2 — Generate your local master key for encryption
vault init

# Step 3 — Create a vault
vault create my-project

# Step 4 — Store an encrypted secret
vault set DATABASE_URL "postgres://user:pass@localhost/mydb"

# Step 5 — Retrieve and decrypt a secret
vault get DATABASE_URL

# Step 6 — Export all secrets as .env (decrypted locally)
vault export > .env

# Step 7 — Push local .env changes to the server
vault push

# Step 8 — Pull latest secrets from the server to .env
vault pull

# List vaults and switch active vault
vault list
vault use 1
```

---

## CLI Reference

| Command            | Description                                        |
|--------------------|----------------------------------------------------|
| `vault register`   | Create a new account (prompts for email/password)  |
| `vault init`       | Generate a local Fernet master key for encryption  |
| `vault login`      | Log in with existing credentials                   |
| `vault logout`     | Clear local session tokens                         |
| `vault create`     | Create a new vault                                 |
| `vault list`       | List all vaults (marks the active one)             |
| `vault use <id>`   | Set the active vault                               |
| `vault set <k> <v>`| Encrypt and store a secret                         |
| `vault get <k>`    | Retrieve and decrypt a secret                      |
| `vault delete <k>` | Delete a secret by key                             |
| `vault export`     | Print all secrets as KEY=VALUE lines               |
| `vault push`       | Push local .env file to the active vault           |
| `vault pull`       | Pull all secrets from vault to .env                |

---

## How the Encryption Works

SecureVault uses **client-side encryption only**. Here's the flow:

```
STORE a secret:
  1. You run: vault set DB_URL "postgres://..."
  2. CLI reads your Master Key from ~/.vault/config.json
  3. CLI encrypts "postgres://..." with AES-256 (Fernet)
  4. CLI sends only the ciphertext to the FastAPI server
  5. Server stores ciphertext in PostgreSQL — never sees plaintext

RETRIEVE a secret:
  1. You run: vault get DB_URL
  2. CLI fetches ciphertext from server
  3. CLI decrypts locally with your Master Key
  4. Plaintext is printed to stdout — never logged server-side
```

The same principle applies in the web dashboard using the **Web Crypto API** in the browser.

---

## API Reference

Full interactive docs available at `http://localhost:8000/docs` (Swagger UI) when running locally.

| Method | Endpoint                          | Description                    |
|--------|-----------------------------------|--------------------------------|
| POST   | `/auth/register`                  | Create account                 |
| POST   | `/auth/login`                     | Get access + refresh tokens    |
| POST   | `/auth/refresh`                   | Rotate refresh token           |
| GET    | `/vaults`                         | List user's vaults             |
| POST   | `/vaults`                         | Create a new vault             |
| DELETE | `/vaults/{vault_id}`              | Delete a vault                 |
| GET    | `/vaults/{vault_id}/secrets`      | List secrets (ciphertext only) |
| POST   | `/vaults/{vault_id}/secrets`      | Store encrypted secret         |
| DELETE | `/vaults/{vault_id}/secrets/{id}` | Delete a secret                |

---

## Running Tests

**Backend (Pytest):**
```bash
cd backend
pytest tests/ -v --cov=app --cov-report=term-missing
```

**Frontend (Vitest):**
```bash
cd frontend
npm run test
npm run type-check
```

**CLI (Pytest):**
```bash
cd cli
pytest tests/ -v
```

---

## Environment Variables

Copy `.env.example` to `.env` and fill in:

```env
# Backend
SECRET_KEY=your-super-secret-jwt-signing-key
DATABASE_URL=postgresql://postgres:postgres@db:5432/securevault
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
ALLOWED_ORIGINS=http://localhost:5173

# Frontend
VITE_API_BASE_URL=http://localhost:8000
```

---

## Design Decisions & Trade-offs

**Why Fernet (AES-128-CBC + HMAC-SHA256) and not raw AES-256?**
Fernet from Python's `cryptography` library is an authenticated encryption scheme — it guarantees both confidentiality *and* integrity. Raw AES-256-CBC without authentication is vulnerable to padding oracle attacks. Fernet's 128-bit key is still computationally infeasible to brute-force; the trade-off vs. AES-256 is theoretical, not practical.

**Why FastAPI over Django?**
FastAPI's async-first design, automatic OpenAPI docs, and Pydantic integration make it ideal for a clean REST API with minimal boilerplate. Django would add unnecessary overhead for a project where we control the schema entirely.

**Why Zustand over Redux?**
Redux adds meaningful complexity (actions, reducers, selectors) that only pays off in very large applications. Zustand provides the same reactive store with a fraction of the boilerplate — right-sized for this project.

**Why PostgreSQL over SQLite?**
SQLite is fine for local development but doesn't support concurrent writes in a multi-user server context. PostgreSQL is the production-appropriate choice and runs identically in Docker.

---

## About

Built by **Rakesh Sardar** as a portfolio project demonstrating full-stack engineering across Python, TypeScript, React, FastAPI, and Docker — with a focus on security-conscious architecture.

> Inspired by the zero-knowledge design of [Bitwarden](https://bitwarden.com/) and the developer ergonomics of [Doppler](https://www.doppler.com/).