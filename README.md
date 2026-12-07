# Enterprise Healthcare Management Platform

A full-stack portfolio application demonstrating senior-level software engineering practices through a healthcare operations use case.

**Stack:** Python 3.12, FastAPI, SQLAlchemy, PostgreSQL, React, TypeScript, Vite, JWT, Pytest, Docker Compose, GitHub Actions.

> **Important:** This is a learning and portfolio project, not a clinical system. Do not enter real patient data. It is not HIPAA-certified and must not be represented as compliant or production-ready without a formal security, privacy, legal, and regulatory program.

## Features

- Dashboard with patient, appointment, doctor, and hospital summaries
- Patient registration, search, filtering, update, and controlled deletion
- Doctor directory and specialty information
- Hospital and department directory
- Appointment scheduling, status lifecycle, and provider slot conflict protection
- JWT authentication and role-based access control
- Server-side validation and consistent HTTP errors
- SQLAlchemy persistence with PostgreSQL; SQLite is supported for local development
- React + TypeScript responsive dashboard
- Automated API tests and GitHub Actions CI
- Docker Compose development environment

## Architecture

```text
React + TypeScript (Vite)
          |
       REST / JSON
          |
FastAPI routers -> Pydantic schemas -> Service/business rules
          |                                |
     Auth / RBAC                       SQLAlchemy ORM
                                           |
                                      PostgreSQL
```

## Quick start: Docker

1. Install Docker Desktop.
2. Clone this repository.
3. From the project root run:

```bash
docker compose up --build
```

4. Open:
   - Frontend: http://localhost:5173
   - Swagger API docs: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

The API creates demo tables at startup. For real deployment, use Alembic migrations rather than `create_all`.

## Local backend setup

Requires Python 3.11+.

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The default local database is SQLite (`healthcare.db`). Configure PostgreSQL by setting `DATABASE_URL`.

## Local frontend setup

```bash
cd frontend
npm install
npm run dev
```

Set `VITE_API_URL=http://localhost:8000/api/v1` in `frontend/.env.local` if needed.

## First login / demo account

Register a user through `POST /api/v1/auth/register` in Swagger. Registration creates a staff account. For local demo administration, promote a demo user to `admin` directly in the database. Public self-service role assignment is intentionally not exposed.

Example register body:

```json
{
  "email": "demo@example.com",
  "full_name": "Demo User",
  "password": "StrongPass123!"
}
```

Then use `POST /api/v1/auth/login` with form fields `username` (email) and `password`. Copy the returned token and authorize Swagger using `Bearer <token>`.

## Main API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Liveness check |
| POST | `/api/v1/auth/register` | Register user |
| POST | `/api/v1/auth/login` | Login |
| GET/POST | `/api/v1/patients/` | List / create patients |
| GET/PATCH/DELETE | `/api/v1/patients/{id}` | Read / update / delete patient |
| GET/POST | `/api/v1/doctors/` | List / create doctors |
| GET/POST | `/api/v1/hospitals/` | List / create hospitals |
| GET/POST | `/api/v1/departments/` | List / create departments |
| GET/POST | `/api/v1/appointments/` | List / schedule appointments |
| GET | `/api/v1/reports/dashboard` | Dashboard metrics |

## Tests

```bash
cd backend
pytest -q
```

Tests use an isolated in-memory database.

## GitHub upload

Create a public repository named `enterprise-healthcare-management-platform`, extract/upload the project files, and commit the complete folder structure. Never commit `.env`, real secrets, database dumps, or patient information.

## Engineering roadmap

This repository is a substantial portfolio foundation. To make it genuinely senior-level, continue with:
- Alembic migrations and rollback strategy
- Service/repository layers and domain events
- Audit trail and privacy-by-design threat model
- Refresh token rotation, revocation, MFA, rate limiting
- Fine-grained permissions and tenant isolation
- Observability, tracing, structured logs, metrics and alerts
- Redis caching and background task processing
- Contract tests, coverage thresholds, load testing and security scanning
- Cloud deployment with infrastructure-as-code and secrets management
- Accessibility, frontend component tests and end-to-end tests

Do not claim these roadmap items are implemented until you implement and test them.
