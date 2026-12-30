<!-- Decorative animated header; key project information is also available as normal text below. -->
<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=26&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=780&lines=Real-Time+User+Management+API;Learn+Backend+Engineering+by+Building;FastAPI+%7C+PostgreSQL+%7C+WebSockets+%7C+Redis" alt="Animated title: Real-Time User Management API" />

<p><strong>A stage-by-stage backend engineering learning project.</strong><br/>
Build a secure API first, then grow it into a tested, observable, real-time service.</p>

<p>
<a href="https://github.com/mtundudev/Real-time-user-management/issues"><img alt="GitHub issues" src="https://img.shields.io/github/issues/mtundudev/Real-time-user-management?style=for-the-badge&logo=github&color=38bdf8"></a>
<a href="https://github.com/mtundudev/Real-time-user-management/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/mtundudev/Real-time-user-management?style=for-the-badge&logo=github&color=fbbf24"></a>
<a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white"></a>
<a href="https://fastapi.tiangolo.com/"><img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white"></a>
<a href="https://www.postgresql.org/"><img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"></a>
</p>
</div>

---

## ✨ What is this project?

**Real-Time User Management** is a learning project for developers who want to understand how professional backend systems are built—not just how to make an endpoint return JSON.

The roadmap progresses from a secure user API to automated testing, continuous integration, persistent notifications, authenticated WebSockets, Redis-based cross-worker delivery, containerized development, observability, and release readiness.

> **Status honesty:** The current codebase includes the initial user-management API and database setup. Automated coverage, distributed WebSocket delivery, Redis integration, and production operations are roadmap milestones unless their implementation and tests have been verified. A technology appearing in the roadmap does not mean it is already implemented.

## 🧭 Learning principles

- **Feature-first issues:** each issue represents a complete, meaningful feature or substantial engineering deliverable—not a standalone model or database table.
- **Progressive complexity:** complete and test one stage before adding the next.
- **Learn the why:** issues include scope, learning steps, acceptance criteria, tests, and Git workflow.
- **Production-minded design:** security, migrations, observability, failure handling, and maintainability matter alongside functionality.
- **Evidence over claims:** mark a milestone complete only after acceptance criteria and tests have been verified.

## 🧰 Technology map

| Area | Technology / approach |
|---|---|
| HTTP API | Python, FastAPI, Pydantic |
| Persistence | PostgreSQL, SQLAlchemy |
| Schema changes | Alembic migrations |
| Authentication | Password hashing, JWT, dependency-based access control |
| Automated quality | Pytest, linting/formatting, GitHub Actions (roadmap) |
| Real-time transport | Authenticated WebSockets (roadmap) |
| Cross-worker events | Redis Pub/Sub (roadmap; PostgreSQL remains durable storage) |
| Local infrastructure | Docker Compose (roadmap) |
| API exploration | OpenAPI docs at `/docs`; Bruno/Postman collection as project evolves |

## 🏗️ Architecture direction

```mermaid
flowchart TD
    Client[HTTP Client] --> API[FastAPI Routers]
    API --> Auth[Auth and Authorization]
    API --> Service[Business Services]
    Auth --> DB[(PostgreSQL)]
    Service --> DB
    Service --> Notify[Notification Service]
    Notify --> DB
    Notify -. live event after commit .-> PubSub[Redis Pub/Sub]
    PubSub --> WS[WebSocket Connection Managers]
    WS --> Client
    Client -. reconnect and recover missed items .-> API
```

This diagram shows the **target architecture**, not a claim that every component already exists. PostgreSQL is the durable source of truth. Redis Pub/Sub is for live fan-out, not historical delivery.

## ✅ Current codebase baseline

Features visible in the current repository include:

- User registration with request schemas and password hashing.
- Login using the project's OAuth2 form flow and JWT-based authentication.
- A reusable authenticated-user dependency.
- Separate `User`, `Role`, and `UserRole` database design.
- User profile and user-management routes.
- SQLAlchemy database session setup and Alembic migration configuration.
- FastAPI-generated interactive API documentation.

These observations do **not** prove that every authorization edge case or security property is correct. Verify behavior with tests before relying on it.

### API routes currently documented in the application

| Method | Route | Purpose |
|---|---|---|
| `POST` | `/health` | Basic health response |
| `POST` | `/user/` | Register |
| `POST` | `/user/login` | Log in |
| `GET` | `/user/authme` | Current user's profile |
| `GET` | `/user/alluser` | User listing; intended for admins |
| `GET` | `/user/{user_id}` | Retrieve a user subject to access rules |
| `PUT` | `/user/{user_id}` | Update a user subject to access rules |
| `DELETE` | `/user/{user_id}` | Delete a user subject to access rules |

Check generated API docs for exact schemas. Authorization behavior must be verified through tests, especially admin overrides, ownership, and protected fields.

## 🚀 Get started locally

### Requirements
- A supported Python version
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/mtundudev/Real-time-user-management.git
cd Real-time-user-management
```

### 2. Create a virtual environment

Run from the repository root.

**Windows PowerShell**
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Linux / macOS / WSL Ubuntu**
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure the environment

Create `backend/.env` using `.env.example` and verify variable names against `backend/app/core/config.py`. Example local values:

```dotenv
APP_NAME=Real-Time User Management
APP_DESCRIPTION=User management API with authentication and roles
DATABASE_URL=postgresql+psycopg2://DB_USER:DB_PASSWORD@localhost:5432/real_time_db
ALGORITHM=HS256
EXPIRE_ACCESS_TOKEN=10
SECRET_KEY=replace_with_a_long_random_secret
ADMIN_PASSWORD=replace_with_a_strong_local_admin_password
```

Use your own credentials and a long random secret. Never commit `.env`, tokens, or production secrets.

### 4. Apply migrations and start the API

From `backend/`, with the virtual environment active and PostgreSQL running:

```bash
alembic upgrade head
uvicorn app.main:app --reload
```

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Login currently follows `OAuth2PasswordRequestForm` conventions (usually `username` and `password` form fields), not necessarily a JSON body.

> If setup fails, inspect configuration, database availability, migration history, and role seeding. Do not assume README instructions can compensate for broken application configuration.

## 🗺️ Stage-by-stage engineering roadmap

The order matters. Each issue should deliver a complete feature or a substantial, independently reviewable engineering outcome.

### Stage 1 — Secure and verify the existing API

1. [#5 — Fix and verify role-based authorization](https://github.com/mtundudev/Real-time-user-management/issues/5) — role checks, admin override, and ownership.
2. [#11 — Automated API tests](https://github.com/mtundudev/Real-time-user-management/issues/11) — isolated test database, fixtures, negative and permission tests.
3. [#15 — CI quality gates](https://github.com/mtundudev/Real-time-user-management/issues/15) — run tests and quality checks automatically.
4. [#16 — Paginated and filterable user listing](https://github.com/mtundudev/Real-time-user-management/issues/16) — bounded queries and stable ordering.

### Stage 2 — Complete notification feature

5. [#12 — Persistent Notification API](https://github.com/mtundudev/Real-time-user-management/issues/12) — persistence, pagination, read state, and ownership.
6. [#13 — Authenticated WebSocket delivery](https://github.com/mtundudev/Real-time-user-management/issues/13) — authenticated connections, multi-connection handling, cleanup.
7. [#17 — Redis Pub/Sub across workers](https://github.com/mtundudev/Real-time-user-management/issues/17) — live cross-instance fan-out while PostgreSQL remains durable.

### Stage 3 — Security and repeatable infrastructure

8. [#18 — Rate limiting](https://github.com/mtundudev/Real-time-user-management/issues/18) — protect login and registration.
9. [#19 — Docker Compose development environment](https://github.com/mtundudev/Real-time-user-management/issues/19) — reproducible local services and health checks.
10. [#20 — Structured logging and operational health checks](https://github.com/mtundudev/Real-time-user-management/issues/20) — request IDs, safe logs, liveness/readiness.

### Stage 4 — Release readiness

11. [#21 — Production deployment and release checklist](https://github.com/mtundudev/Real-time-user-management/issues/21) — secrets, HTTPS, migrations, backups, smoke tests, recovery.

### Future extensions

After these stages, evaluate additional features based on learning value and actual requirements:

- Refresh-token rotation and revocation/logout.
- Email verification and password-reset workflows.
- Background jobs for email delivery and retryable work.
- Redis caching only for measured hot paths, with explicit invalidation.
- Audit events for sensitive administrative actions.
- API versioning and consistent error envelopes.
- Metrics, tracing, performance/load testing.
- Object storage if file uploads become a real requirement.

These are candidates, not promises. Create issues only when the scope, prerequisites, acceptance criteria, and learning outcome are clear.

## 🔐 Security expectations

- Never store or return plaintext passwords.
- Never log passwords, bearer tokens, or secrets.
- Validate authentication **and** authorization on the server.
- Prevent users from modifying protected fields or resources they do not own.
- Use HTTPS and managed secrets in deployed environments.
- Keep account status, token expiry/revocation, and abuse controls explicit.
- Treat Redis Pub/Sub as ephemeral; recover missed notifications from PostgreSQL after reconnecting.
- Do not call this production-ready until tests, security review, and deployment controls are verified.

## 🤝 Contribution workflow

1. Read the issue and its dependencies.
2. Create a focused branch from `dev` (for example, `feat/notification-api`).
3. Implement one coherent feature in reviewable commits.
4. Add tests and update docs.
5. Run checks locally and report actual results.
6. Open a pull request targeting `dev`, link the issue, and explain design choices and trade-offs.
7. Close the issue only when acceptance criteria are satisfied and work is reviewed.

**Issue rule:** one issue represents one complete feature or substantial engineering deliverable. Models, schemas, routers, and database changes belong inside that feature issue unless they form a genuinely separate deliverable.

## 📚 Who is this for?

Developers who know basic Python and want practical backend-engineering experience through implementation, testing, debugging, code review, and operational thinking.

The goal is not to add every technology. The goal is to understand **why it is needed, which trade-offs it introduces, how to test it, and how to operate it safely**.

---

<div align="center">

**Build deliberately. Test continuously. Learn the engineering behind the endpoint.**

<sub>Maintained as a learning project by <a href="https://github.com/mtundudev">mtundudev</a>.</sub>

</div>
