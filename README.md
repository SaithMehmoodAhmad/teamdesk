# TeamDesk — Multi-Tenant Task Management API

A production-oriented task management platform built with **Python, FastAPI, and PostgreSQL**. TeamDesk is designed to help multiple organizations manage their projects, tasks, users, and team permissions through a secure REST API.

The project is being developed step by step, with an emphasis on backend engineering, database design, security, scalability, and maintainable architecture.

---

## 1. Project Overview

TeamDesk is a multi-tenant task management system.

Multi-tenancy means multiple organizations can use the same application while keeping their data isolated from one another.

### Main objectives

- Build a RESTful API using FastAPI.
- Understand professional backend project architecture.
- Implement PostgreSQL database design and relationships.
- Support multiple organizations and their members.
- Implement authentication and role-based access control.
- Maintain organization-level data isolation.
- Develop a scalable and maintainable backend.

### Planned technology stack

| Technology | Purpose |
|---|---|
| Python 3.15+ | Backend programming language |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | Python ORM and database toolkit |
| asyncpg | Asynchronous PostgreSQL driver |
| Pydantic | Data validation and serialization |
| Pydantic Settings | Environment configuration |
| Redis | Caching and background-job support |
| Alembic | Database migrations |
| Docker | Containerization |
| Pytest | Automated testing |
| Ruff | Code quality and linting |
| Git & GitHub | Version control |

---

## 2. Backend Architecture

TeamDesk follows a modular architecture to keep different responsibilities separate.

### Request flow

```text
Client / Frontend
       |
       v
    FastAPI
       |
       v
     Router
       |
       v
     Service
       |
       v
   Repository
       |
       v
   SQLAlchemy
       |
       v
   PostgreSQL
```

### Responsibilities

| Layer | Responsibility |
|---|---|
| Router | Receives HTTP requests and returns responses |
| Service | Contains application and business logic |
| Repository | Handles database operations |
| Models | Define database table structures |
| Schemas | Validate incoming and outgoing data |
| Core | Shared configuration, security and application utilities |
| Database | Connection, sessions and ORM foundation |

This separation makes the application easier to maintain, test and extend.

---

## 3. Project Structure

Current and planned project organization:

```text
teamdesk/
│
├── database/
│   └── sql/
│       ├── 01_inspect_database.sql
│       ├── 02_create_core_tables.sql
│       ├── 03_create_projects_tasks.sql
│       ├── 04_create_indexes.sql
│       ├── 05_explain_queries.sql
│       ├── 06_soft_delete.sql
│       └── 07_jsonb_queries.sql
│
├── src/
│   └── teamdesk/
│       ├── __init__.py
│       ├── main.py
│       ├── api.py
│       │
│       ├── core/
│       │   ├── config.py
│       │   ├── dependencies.py
│       │   ├── errors.py
│       │   ├── health.py
│       │   ├── pagination.py
│       │   └── types.py
│       │
│       ├── db/
│       │   ├── __init__.py
│       │   ├── base.py
│       │   └── session.py
│       │
│       └── modules/
│           ├── users/
│           ├── tasks/
│           ├── integrations/
│           └── notifications/
│
├── tests/
├── .env
├── .gitignore
├── .python-version
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

The database package and some SQL scripts represent the intended organization; files should be added as their implementation progresses.

---

## 4. Environment and Configuration

### Development environment

The project is developed on:

- Operating System: Windows 11
- Editor: Visual Studio Code
- Terminal: PowerShell
- Python environment and dependency manager: uv
- Virtual environment: `.venv`
- Project directory: `D:\FastAPI\teamdesk`

### Initialize the project

```powershell
uv init
```

Create and activate the virtual environment:

```powershell
uv sync
.venv\Scripts\Activate.ps1
```

Install project dependencies when needed:

```powershell
uv add fastapi[standard]
uv add sqlalchemy asyncpg pydantic-settings
```

The dependencies are already declared in the current `pyproject.toml`; these commands are setup examples, not instructions to install them again.

### Configuration management

TeamDesk uses Pydantic Settings to manage environment variables.

Example `config.py`:

```python
from functools import lru_cache
from typing import Literal

from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "TeamDesk API"
    environment: Literal[
        "local", "test", "staging", "production"
    ] = "local"

    debug: bool = False

    database_url: str
    redis_url: str = "redis://localhost:6379/0"

    jwt_secret: SecretStr = SecretStr("dev-only-change-me")
    access_token_minutes: int = 15

    cors_origins: list[str] = ["http://localhost:3000"]

    @property
    def is_production(self) -> bool:
        return self.environment == "production"

    @model_validator(mode="after")
    def check_production_safety(self) -> "Settings":
        if self.environment == "production":
            if self.jwt_secret.get_secret_value() == "dev-only-change-me":
                raise ValueError("JWT_SECRET must be set in production")

            if self.debug:
                raise ValueError("DEBUG must be false in production")

        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
```

### Environment variables

The `.env` file is stored in the project root.

Example:

```env
DATABASE_URL=postgresql+asyncpg://team_desk_user:YOUR_PASSWORD@localhost:5432/teamdesk

REDIS_URL=redis://localhost:6379/0

ENVIRONMENT=local
DEBUG=false
```

**Security:** Never commit `.env` or real credentials to GitHub. Add `.env` to `.gitignore`.

---

# 5. PostgreSQL Database Engineering

PostgreSQL is the primary relational database for TeamDesk.

Database design is important because TeamDesk must support multiple organizations without exposing one organization's information to another.

### Current database environment

- PostgreSQL installed locally on Windows.
- pgAdmin 4 used for database administration.
- Database name: `teamdesk`.
- Host: `localhost`.
- Port: `5432`.
- Administrative account: `postgres`.
- Application account: `team_desk_user`.

Two pgAdmin connection profiles are configured for the same PostgreSQL server:

| Connection | Account | Purpose |
|---|---|---|
| TeamDesk Local PostgreSQL | postgres | Database administration |
| TeamDesk App User | team_desk_user | Application-level database access |

The application uses the limited-privilege account rather than the PostgreSQL superuser.

Docker-based PostgreSQL deployment is planned but is not yet configured.

## 5.1 SQL and Database Fundamentals

Topics covered:

- Database and table concepts.
- PostgreSQL data types.
- Primary keys.
- Foreign keys.
- Unique constraints.
- NOT NULL constraints.
- CHECK constraints.
- Default values.
- Identity columns.
- Table relationships.
- Database privileges and roles.
- SQL query execution through pgAdmin.

### Common PostgreSQL commands

```sql
CREATE DATABASE teamdesk;

CREATE USER team_desk_user
WITH PASSWORD 'YOUR_PASSWORD';

GRANT ALL PRIVILEGES
ON DATABASE teamdesk
TO team_desk_user;

GRANT USAGE, CREATE
ON SCHEMA public
TO team_desk_user;
```

These commands are examples of database and permission management. They are not intended to be executed repeatedly.

## 5.2 Designing Core Tables

TeamDesk's database design includes the following core entities:

**Organizations**

Stores companies or teams using TeamDesk.

```text
organizations
-------------
id
name
slug
created_at
```

**Users**

Stores individual user accounts.

```text
users
-----
id
email
hashed_password
full_name
is_active
created_at
```

**Memberships**

Connects users with organizations and defines their roles.

```text
memberships
-----------
org_id
user_id
role
```

### Relationships

```text
organizations
      |
      | 1
      |
      | many
  memberships
      |
      | many
      |
      | 1
     users
```

A user can belong to multiple organizations, and an organization can have multiple users.

Memberships establish the relationship between them.

### Important database constraints

- Primary keys uniquely identify records.
- Foreign keys enforce valid relationships.
- Unique constraints prevent duplicate values.
- CHECK constraints validate permitted values.
- ON DELETE CASCADE removes dependent records when their referenced records are deleted.

## 5.3 Database Indexing

Indexes improve the performance of frequently executed queries.

Topics covered:

- B-tree indexes.
- Composite indexes.
- Unique indexes.
- Partial indexes.
- GIN indexes.
- Indexing foreign keys.
- Indexing common filtering and sorting columns.

Example:

```sql
CREATE INDEX tasks_org_assignee_status_idx
ON tasks (org_id, assignee_id, status, created_at DESC);
```

This index is designed for queries filtering tasks by organization, assigned user and status, then ordering by creation date.

### Partial index

```sql
CREATE INDEX tasks_open_due_idx
ON tasks (org_id, due_at)
WHERE status <> 'done';
```

This index includes only tasks whose status is not `done`.

### JSONB GIN index

```sql
CREATE INDEX tasks_meta_gin_idx
ON tasks USING gin (meta);
```

This supports suitable JSONB search operations.

Indexes must be designed according to actual query patterns. Creating unnecessary indexes can increase storage usage and slow down writes.

## 5.4 Soft Delete

Soft deletion allows records to be marked as deleted without immediately removing them from the database.

Example:

```sql
ALTER TABLE projects
ADD COLUMN deleted_at timestamptz;
```

A project can be soft-deleted using:

```sql
UPDATE projects
SET deleted_at = now()
WHERE id = 1;
```

Active records have `deleted_at IS NULL`.

### Partial unique index

```sql
CREATE UNIQUE INDEX projects_org_name_active_uq
ON projects (org_id, lower(name))
WHERE deleted_at IS NULL;
```

This prevents duplicate active project names within the same organization, regardless of capitalization.

Deleted projects do not participate in this uniqueness check.

## 5.5 JSONB Operations

PostgreSQL JSONB allows flexible structured data to be stored in a database column.

Example:

```json
{
  "labels": ["bug", "urgent"],
  "estimate_h": 3
}
```

### Update JSONB data

```sql
UPDATE tasks
SET meta = COALESCE(meta, '{}'::jsonb)
           || '{"labels": ["bug","urgent"], "estimate_h": 3}'::jsonb
WHERE id = 42;
```

### Search inside JSONB

```sql
SELECT id, title
FROM tasks
WHERE meta -> 'labels' ? 'bug';
```

### Extract a numeric value

```sql
SELECT
    id,
    (meta ->> 'estimate_h')::int AS estimate
FROM tasks
WHERE meta ? 'estimate_h';
```

### Important JSONB operators

| Operator | Purpose |
|---|---|
| `->` | Extract JSON/JSONB value |
| `->>` | Extract value as text |
| `?` | Check key or string existence |
| `@>` | Check JSONB containment |
| `||` | Concatenate JSONB values |
| `::jsonb` | Convert value to JSONB |

## 5.6 Inspecting Database Structures

PostgreSQL provides commands to inspect existing tables.

```sql
-- List tables
\dt

-- Describe a table
\d tasks

-- Expanded output
\x on

-- Exit psql
\q
```

These are `psql` meta-commands, not ordinary SQL statements.

In pgAdmin, table structures can also be inspected through:

```text
Databases
  └── teamdesk
      └── Schemas
          └── public
              └── Tables
                  └── tasks
                      ├── Columns
                      ├── Constraints
                      ├── Indexes
                      └── Foreign Keys
```

### Database review checklist

When inspecting a database, check:

- Primary keys are defined.
- Required columns use NOT NULL.
- Foreign keys enforce relationships.
- Frequently queried columns have appropriate indexes.
- Date/time fields use `timestamptz` where appropriate.
- Financial values use `numeric`, not floating-point types.

---

## 6. SQL Development Workflow

SQL scripts are maintained separately from Python source code.

### Where to write SQL

SQL scripts are stored in:

```text
database/sql/
```

### Where to execute SQL

The current workflow is:

1. Write SQL in VS Code.
2. Save it as a `.sql` file.
3. Open pgAdmin 4.
4. Select the `teamdesk` database.
5. Open Query Tool.
6. Paste the SQL.
7. Press F5 to execute.
8. Check the Messages panel for success or errors.

### Important distinction

| Tool | Responsibility |
|---|---|
| VS Code | Write and save SQL scripts |
| pgAdmin Query Tool | Execute SQL queries |
| PostgreSQL | Store and manage database data |
| psql | Interactive PostgreSQL terminal |

Writing a SQL query and executing it are two separate operations.

---

## 7. Development Progress

The project is being developed incrementally.

| Area | Progress |
|---|---|
| Project initialization | Started |
| Python environment with uv | Configured |
| FastAPI project structure | Started |
| Pydantic Settings | Configured |
| Local PostgreSQL installation | Completed |
| pgAdmin connection profiles | Configured |
| Database and application roles | Created |
| Database permissions | Configured |
| SQL and PostgreSQL concepts | Studied |
| SQLAlchemy async connection | Next implementation stage |
| ORM models | Planned |
| Alembic migrations | Planned |
| Authentication and JWT | Planned |
| Organization-level RBAC | Planned |
| Task and project CRUD | Planned |
| Automated tests | Planned |
| Redis integration | Planned |
| Docker deployment | Planned |

*Studying a concept does not necessarily mean its implementation is complete.*

---

## 8. Upcoming Development Roadmap

The next development stages are:

1. Configure SQLAlchemy asynchronous database connections.
2. Create the shared SQLAlchemy declarative Base.
3. Build database session management.
4. Test PostgreSQL connectivity from FastAPI.
5. Implement ORM models.
6. Configure Alembic migrations.
7. Implement user registration and authentication.
8. Implement JWT access and refresh tokens.
9. Implement organizations and memberships.
10. Implement role-based access control.
11. Implement projects and tasks CRUD.
12. Enforce organization-level data isolation.
13. Add pagination, filtering and sorting.
14. Add automated testing.
15. Integrate Redis and background jobs.
16. Add Docker and deployment configuration.

---

## 9. Engineering Principles

TeamDesk aims to follow these principles:

- Keep application logic separate from database operations.
- Use environment variables for configuration and secrets.
- Never expose database superuser credentials to the application.
- Validate incoming data.
- Enforce database relationships through constraints.
- Apply organization-level authorization to every relevant operation.
- Use migrations to manage database schema changes.
- Write tests for critical business logic.
- Avoid unnecessary database queries and indexes.
- Keep code readable, modular and maintainable.

---

## 10. Project Goal

The goal is to develop TeamDesk into a complete, secure and well-structured backend project that demonstrates practical knowledge of:

- Python backend development.
- REST API engineering.
- FastAPI architecture.
- PostgreSQL database design.
- SQLAlchemy and asynchronous database operations.
- Authentication and authorization.
- Multi-tenant application security.
- Testing and deployment practices.

**TeamDesk is an ongoing engineering project. Its features will be implemented, tested and documented as development progresses.**