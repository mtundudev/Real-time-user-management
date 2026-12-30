# Real-Time User Management API

A learning-focused backend project for building a user-management service with **FastAPI**, **SQLAlchemy**, **PostgreSQL**, JWT authentication, and role-based access control. The long-term goal is to extend it with authenticated real-time notifications using **WebSockets** and **Redis**.

> **Project status:** The repository currently contains user registration, login, profile/user-management endpoints, SQLAlchemy models, and Alembic migrations. WebSocket notifications and Redis-backed messaging are **planned learning milestones**, not features this README claims are already implemented.

## Contents

- [Project goals](#project-goals)
- [Current features](#current-features)
- [Technology stack](#technology-stack)
- [Architecture](#architecture)
- [API endpoints](#api-endpoints)
- [Run locally](#run-locally)
- [Configuration and security](#configuration-and-security)
- [Learning roadmap](#learning-roadmap)
- [Contributing](#contributing)

## Project goals

This project is intended to help contributors learn how to design and maintain a backend API—not just make endpoints work. The learning focus includes authentication, authorization, database design, migrations, real-time communication, automated tests, and production-oriented engineering decisions.

## Current features

The following are visible in the current codebase:

- **User registration** with request/response schemas, password hashing, and database persistence.
- **Login and JWT authentication** using FastAPI's `OAuth2PasswordRequestForm` flow.
- **Authenticated-user dependency** for routes that require a logged-in user.
- **Role model** with separate `User`, `Role`, and `UserRole` tables/relationships rather than a single role string on the user.
- **Role-seeding code** for the initial roles.
- **User profile and management routes**, including profile lookup, listing, retrieving one user, updating, and deleting.
- **SQLAlchemy database session/dependency** and database models.
- **Alembic migration setup** for schema changes.
- **FastAPI interactive API documentation** generated from route definitions.
- A basic health endpoint at `POST /health`.

Implementation and test coverage are still evolving. A feature being present in the code should not be interpreted as proof that every security edge case has been tested or that the API is production-ready.

## Technology stack

- Python
- FastAPI and Uvicorn
- Pydantic / Pydantic Settings
- SQLAlchemy
- PostgreSQL with Psycopg
- Alembic
- JWT using `python-jose`
- Password hashing dependencies including `pwdlib`
- Git and GitHub for collaboration

**Planned additions:** WebSockets, Redis Pub/Sub, automated tests (for example, Pytest), and CI checks. These should be added only when implemented and verified.

## Architecture

The backend is organized by responsibility:

```text
backend/
├── app/
│   ├── main.py              # FastAPI application and router registration
│   ├── core/
│   │   ├── config.py         # Environment-based settings
│   │   ├── database.py       # SQLAlchemy engine/session dependency
│   │   └── security.py       # Password/token/security dependencies
│   ├── models/               # SQLAlchemy database models
│   ├── schemas/              # Request/response validation schemas
│   ├── routers/              # HTTP endpoints
│   └── services/             # Business logic
├── migrations/               # Alembic migration environment and versions
├── requirements.txt
├── alembic.ini
└── .env.example
```

Typical request flow:

1. A router receives and validates the HTTP request.
2. Dependencies provide the database session and, where required, the authenticated user.
3. A service performs the business operation.
4. SQLAlchemy reads or updates the database.
5. A schema shapes the response.

Keep HTTP concerns in routers, business rules in services, database mapping in models, and request/response validation in schemas.

## API endpoints

The following routes are registered in the current application. Use the interactive API docs to confirm required fields and response details.

| Method | Path | Purpose | Access shown in code |
|---|---|---|---|
| POST | `/health` | Basic health response | No authentication dependency shown |
| POST | `/user/` | Register a user | Public registration route |
| POST | `/user/login` | Log in and obtain authentication response/token | Public login route |
| GET | `/user/authme` | Get the current user's profile | Authenticated |
| GET | `/user/alluser` | List users | Admin dependency |
| GET | `/user/{user_id}` | Retrieve a user | User/admin dependency |
| PUT | `/user/{user_id}` | Update a user | User/admin dependency |
| DELETE | `/user/{user_id}` | Delete a user | User/admin dependency |

The precise authorization rules, ownership checks, error responses, and status-code behavior should be verified with automated tests. In particular, role checks and the admin override are an active area of review; do not assume every permission edge case is already correct.

## Run locally

### Prerequisites

- Python version compatible with the dependencies in `backend/requirements.txt`
- A running PostgreSQL instance and a database for this project
- Git

### 1. Clone the repository

```bash
git clone https://github.com/mtundudev/Real-time-user-management.git
cd Real-time-user-management
```

### 2. Create and activate a virtual environment

Run these commands in a terminal from the repository root.

**Windows PowerShell:**

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Linux / macOS / WSL Ubuntu:**

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a local file named `backend/.env`. Use `.env.example` as a reference, but verify every required setting against `backend/app/core/config.py`. The current settings class requires:

```dotenv
APP_NAME=Real-Time User Management
APP_DESCRIPTION=User management API with authentication and roles
DATABASE_URL=postgresql+psycopg2://DB_USER:DB_PASSWORD@localhost:5432/real_time_db
ALGORITHM=HS256
EXPIRE_ACCESS_TOKEN=10
SECRET_KEY=replace_with_a_long_random_secret
ADMIN_PASSWORD=replace_with_a_strong_local_admin_password
```

Replace the database username, password, database name, and secret values with your own local values. The connection URL must match your PostgreSQL setup. Do not commit `.env`, real credentials, or production secrets.

### 4. Apply database migrations

From the `backend/` directory with the virtual environment activated:

```bash
alembic upgrade head
```

If this fails, check that PostgreSQL is running, the database exists, and `DATABASE_URL` is correct. Review the migration history before creating or applying new migrations.

### 5. Start the development server

From `backend/`:

```bash
uvicorn app.main:app --reload
```

Then open:

- API docs: http://127.0.0.1:8000/docs
- Alternative docs: http://127.0.0.1:8000/redoc

Use the docs to try the routes. Login uses form fields expected by `OAuth2PasswordRequestForm` (typically `username` and `password`), not a JSON login body.

> **Setup note:** The repository's environment example and database/role initialization flow may need maintenance as development continues. If setup fails, compare the current configuration, migration chain, and role-seeding code rather than assuming the README alone can resolve an application issue.

## Configuration and security

- Keep secrets in local environment variables or a secrets manager; never commit real secrets.
- Use a unique, high-entropy `SECRET_KEY` outside local development.
- Use HTTPS in deployed environments.
- Validate authentication and authorization separately: a valid JWT does not automatically grant access to every resource.
- Return **401 Unauthorized** for missing/invalid authentication and **403 Forbidden** when an authenticated user lacks permission, where appropriate.
- Check object ownership and prevent users from modifying or deleting another user's data unless explicitly authorized.
- Keep password hashes out of API responses and logs.
- Add rate limiting and appropriate login abuse protection before public deployment.
- Treat account approval/status checks and token expiry/revocation as explicit security requirements.
- Do not expose internal exception details or secrets in error responses.

This repository is a learning project and should not be considered production-ready without a security review, automated tests, operational configuration, and deployment hardening.

## Learning roadmap

These are recommended milestones, not claims that the features already exist.

### 1. Stabilize the current API

- Correct and test role authorization, including the admin override.
- Define ownership rules for get/update/delete operations.
- Standardize error responses and HTTP status codes.
- Add automated tests for registration, login, permissions, validation, and database behavior.

### 2. Build persistent notifications

Before sending notifications over a socket, define a notification model and lifecycle:

- Store notification records in PostgreSQL so notifications survive disconnects and server restarts.
- Track recipient, type, payload, creation time, read status, and read time where appropriate.
- Add endpoints to list notifications, mark one as read, and paginate results.
- Keep notification creation in a service so HTTP actions and future background jobs can reuse it.

### 3. Add authenticated WebSockets

Learn the WebSocket lifecycle and implement it incrementally:

- Authenticate the connection before accepting it; do not trust a client-supplied `user_id` as proof of identity.
- Map each authenticated user to one or more active connections (multiple tabs/devices are normal).
- Handle disconnects and cleanup safely.
- Define a small, documented message format and handle invalid messages.
- Add heartbeat/timeout behavior and connection limits where appropriate.
- Decide how reconnecting clients discover notifications missed while offline; the database should remain the durable source of truth.

### 4. Add Redis for multi-worker delivery

Redis should solve a concrete coordination problem, not replace PostgreSQL by default:

- Use **Redis Pub/Sub** to fan out live notification events between application workers/instances when each worker owns its own WebSocket connections.
- Understand that Pub/Sub is ephemeral: disconnected subscribers can miss messages. Persist notifications in PostgreSQL and let clients fetch missed items after reconnecting.
- If durable queueing, retries, acknowledgements, or replay are required, evaluate Redis Streams or a dedicated message broker rather than assuming Pub/Sub provides those guarantees.
- Define behavior for Redis outages and avoid making successful notification persistence depend on a live socket delivery.
- Add integration tests for multiple workers/instances before claiming distributed delivery works.

### 5. Professional backend engineering

- Pytest and async/API testing; isolated test database and fixtures.
- CI workflow for linting, tests, and migration checks.
- Structured logging, request IDs, and health/readiness checks.
- Pagination, filtering, and consistent API response/error conventions.
- Database constraints, transaction boundaries, and migration review.
- Docker Compose for repeatable local PostgreSQL/Redis environments when those services are actually introduced.
- OpenAPI documentation and a Bruno/Postman collection for repeatable manual API checks.
- Deployment configuration, HTTPS, secret management, backups, and observability.

## Contributing

Contributions are welcome. Please:

1. Check existing issues and pull requests before starting work.
2. For a significant change, discuss the scope in an issue first.
3. Create a focused branch from `dev`; avoid unrelated changes in one PR.
4. Add or update tests and documentation for behavior you change.
5. Run relevant checks locally and describe their results honestly in the PR.
6. Open a pull request targeting `dev`, explaining the motivation, implementation, test evidence, and any trade-offs.

Do not mark a planned feature as complete until the implementation and relevant tests are present.

## License

See [LICENSE](LICENSE).
