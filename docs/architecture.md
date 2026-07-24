# Garuda Architecture

Garuda is an explainable AI investigation platform for Karnataka State Police. The system is intentionally modular so investigation search, analytics, networks, maps, reports, and AI copilot workflows can evolve without collapsing into one dashboard or one chatbot.

## High-Level Structure

- `frontend/`: React, TypeScript, Vite, TailwindCSS, React Router, TanStack Query, Axios.
- `backend/`: FastAPI, SQLAlchemy, Pydantic, service-layer business logic, AI provider abstraction.
- `database/`: PostgreSQL schema and seed data.
- `docs/`: Architecture and setup documentation.

## Backend Flow

Request -> API route -> service layer -> SQLAlchemy model/session -> PostgreSQL.

Routes validate and return responses. Services own business logic, analytics, AI orchestration, and workflow coordination. Database models define persistence and relationships. AI providers are isolated under `app/ai`.

## AI Boundary

Gemini is responsible for language understanding, summarization, explanation, report drafting, and structured assistance. Backend services remain responsible for analytics, trend calculations, graph generation, similarity scoring, risk scoring, hotspot logic, and SQL validation.

AI responses must distinguish:

- database facts
- backend analytical findings
- AI-generated summaries
- AI-generated investigative hypotheses

## Security Posture

- Secrets are environment-driven.
- API responses use a consistent envelope.
- AI SQL validation allows only read-only `SELECT` or `WITH` statements.
- SQLAlchemy is used for database access.
- Audit logs capture important user and system actions.
- Demo JWT-style access tokens use HMAC signing and role permissions. This is suitable for hackathon demonstration, but production deployment should replace it with hardened OAuth2/OIDC identity infrastructure.
- A lightweight in-memory rate limiter protects local demo APIs. Production deployment should move rate limiting to gateway or distributed cache infrastructure.

## Implemented Feature Slices

- Natural language copilot endpoint and UI with English/Kannada mode.
- Browser Speech-to-Text and Text-to-Speech controls where supported.
- Conversation persistence and backend-generated PDF transcript export.
- Backend-computed analytics, hotspots, and early-warning observations.
- Evidence-backed criminal network API and visualization.
- Audit trail persistence and restricted audit log route.
- RBAC-ready users, roles, permissions, and demo login.
