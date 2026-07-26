# Garuda Investigation Copilot

Garuda is an explainable AI investigation platform for Karnataka State Police, built for the Hack2Skill Datathon 2026 problem statement. It combines investigation search, analytics, criminal network visualization, audit-backed AI assistance, and role-based access into one production-oriented hackathon prototype.

## What Garuda Does

- Natural language AI copilot with English and Kannada mode.
- Browser voice input and spoken AI summaries where Web Speech APIs are supported.
- Context-aware investigation conversations persisted in PostgreSQL.
- Direct PDF export of conversation transcripts through the backend.
- FIR search, filtering, and case detail workflows.
- Crime trends, hotspot detection, predictive early-warning indicators, and district risk scoring.
- Criminal network visualization from evidence-backed entities and cases.
- Explainable AI response structure with evidence, reasoning, confidence, limitations, and audit logs.
- Role-based login with demo users and permission-aware backend dependencies.

## Tech Stack

- Frontend: React, TypeScript, Vite, TailwindCSS, React Router, TanStack Query, Axios, ECharts, Cytoscape.js-ready network UI, Leaflet-ready analytics UI.
- Backend: Python, FastAPI, SQLAlchemy, Pydantic.
- Database: PostgreSQL.
- AI: Gemini 2.5 Flash through an isolated provider layer. The current demo runs safely without a Gemini key by using evidence-backed local responses.
- Deployed on Zoho Catalyst.

## Repository Structure

```text
backend/     FastAPI application, service layer, models, schemas, AI boundaries
database/    PostgreSQL schema and seed data
docs/        Architecture notes
frontend/    React TypeScript application
```

## Prerequisites

- Python 3.11 or newer
- Node.js 20 or newer
- PostgreSQL 16 or newer
- Git

## Backend Setup

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Update `backend/.env` if your PostgreSQL credentials differ:

```env
APP_ENV=development
DATABASE_URL=postgresql+psycopg://garuda:garuda@localhost:5432/garuda
FRONTEND_ORIGIN=http://localhost:5173
GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.5-flash
JWT_SECRET=replace-this-for-any-shared-environment
```

Run the backend:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API base URL is `http://127.0.0.1:8000/api/v1`.

## Database Setup

Create the database and user in PostgreSQL:

```sql
CREATE USER garuda WITH PASSWORD 'garuda';
CREATE DATABASE garuda OWNER garuda;
```

Load schema and demo data from the project root:

```bash
psql -U garuda -d garuda -f database/schema.sql
psql -U garuda -d garuda -f database/seed.sql
```

Demo users:

- `admin@garuda.local` / `garuda`
- `investigator@garuda.local` / `garuda`

These credentials are for local demonstration only.

## Frontend Setup

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

The app runs at `http://127.0.0.1:5173`.

## Verification

Backend:

```bash
cd backend
.venv\Scripts\python.exe -m compileall app
```

Frontend:

```bash
cd frontend
npm run check
npm run build
```

Health check:

```bash
curl http://127.0.0.1:8000/api/v1/health
```

## AI And Safety Notes

Garuda follows an investigation-first AI boundary:

- Backend services compute analytics, risk scoring, trend detection, network edges, and database retrieval.
- AI responses must separate database facts, backend analytics, AI summaries, hypotheses, confidence, and limitations.
- SQL execution is constrained by a read-only validator.
- Audit trails record AI requests, login activity, export actions, and security-relevant workflows.
- No operational recommendation should be treated as final without human investigator review.

## Production Hardening Checklist

Before any real deployment:

- Replace demo JWT handling with hardened OAuth2/OIDC identity.
- Rotate `JWT_SECRET` and database credentials.
- Add HTTPS, gateway-level rate limiting, and centralized audit retention.
- Store secrets in a managed secret store.
- Add migration tooling such as Alembic.
- Add automated backend and frontend test suites.
- Connect a vetted Gemini API key only through environment variables.
