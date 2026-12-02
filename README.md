# SecureVault

**A self-hosted secrets management prototype for developers.**

SecureVault explores client-side encryption, authenticated API access and centralized storage of encrypted environment variables through a Python CLI and a React dashboard.

> Development status: Experimental. SecureVault has not undergone an independent security audit and should not be used to store production credentials.

## Features

- Client-side encryption of secret values.
- Python command-line interface for managing environment variables.
- React dashboard for vault and secret management.
- JWT-based authentication.
- Vault ownership and access checks.
- PostgreSQL-backed ciphertext storage.
- Docker Compose development environment.
- Backend, CLI and frontend test suites.

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy |
| Database | PostgreSQL |
| Frontend | React, TypeScript, Vite, Zustand |
| CLI | Python, Typer |
| Encryption | Fernet and Web Crypto AES-GCM |
| Authentication | JWT, bcrypt |
| Testing | Pytest, Vitest |
| Infrastructure | Docker Compose, GitHub Actions |

## Architecture

```mermaid
flowchart TD
    A[Python CLI] --> B[Client-side Fernet]
    C[React Dashboard] --> D[Client-side AES-GCM]
    B --> E[FastAPI REST API]
    D --> E
    E --> F[Authentication and Authorization]
    F --> G[PostgreSQL]
```

Secret values are encrypted by the client before being submitted to the API. The backend stores ciphertext alongside secret names and vault metadata.

The current CLI and browser encryption implementations use different formats. Cross-client interoperability is planned but is not yet supported.

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.12 or later for CLI development
- Node.js for frontend development

### Local Installation

```bash
git clone https://github.com/rakes-dev/securevault.git
cd securevault
```

Create a local `.env` file with the backend configuration.

```env
SECRET_KEY=replace_with_a_random_secret
DATABASE_URL=postgresql://postgres:postgres@db:5432/securevault
ALLOWED_ORIGINS=http://localhost:5173
VITE_API_BASE_URL=http://localhost:8000
```

Generate a unique signing secret for each installation.

Start the development environment:

```bash
docker compose up --build
```

| Service | Address |
|---|---|
| Web Dashboard | http://localhost:5173 |
| API | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

The bundled Compose configuration is intended for local development only.

## Project Structure

```text
securevault/
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── models/
│   │   ├── routers/
│   │   └── schemas/
│   └── tests/
├── cli/
│   ├── vault/
│   └── tests/
├── frontend/
│   └── src/
├── .github/workflows/
└── docker-compose.yml
```

## Security Model

SecureVault is designed to reduce server exposure to plaintext secret values through client-side encryption.

The current implementation does not guarantee protection against compromised clients, malicious frontend code, stolen master keys or all server-side attacks. Secret names and associated metadata are not encrypted.

## Security Roadmap

- Standardized cross-client authenticated encryption.
- Strict access-token validation.
- Refresh-token revocation and replay detection.
- Operating-system credential storage.
- Safe and atomic environment-file synchronization.
- Authentication rate limiting.
- Production deployment configuration.
- Independent security review.

## Testing

The repository includes backend API tests, CLI cryptography tests and frontend tests. GitHub Actions workflow definitions are provided for backend and frontend continuous integration.

## Author

Rakesh Sardar

[GitHub](https://github.com/rakes-dev) · [LinkedIn](https://linkedin.com/in/rakesh-sardar-763a40217)
