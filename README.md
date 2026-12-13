# TeamDesk API
Multi-tenant task management backend (FastAPI, PostgreSQL, Redis).

## What it demonstrates
- JWT auth with refresh-token rotation and revocation
- RBAC + per-organization data isolation
- Background jobs, rate limiting, webhooks
- 90% test coverage, CI on every PR

## Architecture
(diagram or 5-line explanation)

## Run it
docker compose up -d && uv run fastapi dev src/teamdesk/main.py

## API docs
Live: https://teamdesk.example.com/docs

## Decisions and trade-offs
- Why Postgres RLS for tenant isolation
- Why Argon2 over bcrypt
