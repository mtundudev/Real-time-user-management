<!-- TeamHub product landing page. Keep implemented features separate from planned capabilities. -->
<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=30&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=760&lines=TeamHub;Bring+your+team+together;One+place+for+members%2C+roles+and+updates" alt="TeamHub — Bring your team together" />

<p><strong>A team and organization management platform.</strong><br/>
Manage people, access, invitations, and team communication from one place.</p>

<p>
<a href="https://github.com/mtundudev/Real-time-user-management/issues"><img alt="GitHub issues" src="https://img.shields.io/github/issues/mtundudev/Real-time-user-management?style=for-the-badge&logo=github&color=38bdf8"></a>
<a href="https://github.com/mtundudev/Real-time-user-management/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/mtundudev/Real-time-user-management?style=for-the-badge&logo=github&color=fbbf24"></a>
<a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white"></a>
<a href="https://fastapi.tiangolo.com/"><img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white"></a>
<a href="https://www.postgresql.org/"><img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"></a>
</p>
</div>

---

## What is TeamHub?

**TeamHub is being built to help small organizations manage their members and coordinate team communication without spreading the work across spreadsheets, chat messages, and disconnected tools.**

The initial audience we want to validate is student clubs, associations, and small teams. The first release should solve a narrow, practical problem well: a team administrator needs a reliable place to manage membership and access, while each member needs a clear view of their own account and team updates.

This is a product direction and a hypothesis to validate with real users—not a claim that customers or every planned feature already exist.

## The problem we want to solve

Small teams often have to answer basic but important questions using scattered tools:

- Who is an active member of this organization?
- Who is allowed to invite members or manage team information?
- How can a new member join without an administrator manually coordinating every step?
- Where can members find important announcements and notifications later?
- How do we prevent one organization's private information from being visible to another?

TeamHub aims to bring these workflows into one dependable service, with clear access rules and a history of important activity.

## Product principles

- **Useful before impressive:** solve a real workflow before adding infrastructure for its own sake.
- **Secure by default:** authentication identifies a user; authorization determines what they can do and which organization's data they can access.
- **Organization boundaries matter:** a role in one organization must not automatically grant privileges in another.
- **Reliable records:** important membership and notification data belongs in persistent storage; real-time delivery is an additional convenience.
- **Honest status:** planned features are not advertised as implemented.
- **Validate with users:** interview a small number of target teams and test the workflow before expanding the product.

## Current implementation

The repository currently provides the **initial user-management backend foundation**:

- User registration and password hashing.
- Login and JWT-based authentication.
- A reusable dependency for the authenticated user.
- User, Role, and UserRole persistence.
- User profile and user-management endpoints.
- SQLAlchemy database sessions and Alembic migration setup.
- FastAPI-generated API documentation.

This foundation is not yet the complete TeamHub product. Organization workspaces, organization-scoped memberships, invitations, announcements, persistent notifications, and real-time delivery must be designed and implemented before they can be claimed as product capabilities.

The current active engineering task is [#23 — Fix role-based authorization and secure user-management access](https://github.com/mtundudev/Real-time-user-management/issues/23). It addresses authorization consistency and privileged bootstrap behavior before the product grows.

## Product roadmap

The roadmap describes the intended sequence. Only the currently active issue is ready for implementation; future work will be defined after the current feature is reviewed and merged.

### 1. Make the foundation safe
- Make role assignment and authorization consistent.
- Remove unsafe public access to privileged bootstrap operations.
- Add focused automated tests for allowed and denied actions.
- Verify ownership checks, protected fields, and admin permissions.

### 2. Build the first useful TeamHub workflow
- Organizations/workspaces with a clear owner.
- Organization membership and organization-scoped roles.
- Member directory with status and role.
- Invitations and an explicit join/accept flow.
- Safe organization-level access boundaries.

### 3. Help teams communicate
- Announcements or team updates.
- Persistent notifications with read/unread state.
- A member's ability to retrieve notifications missed while offline.
- Authenticated WebSocket delivery for live updates when the underlying workflow is reliable.

### 4. Prepare for real use
- Automated regression tests and continuous integration.
- Pagination and filtering for growing member lists.
- Abuse protection, safe logging, health/readiness checks, and deployment controls.
- Redis only if multiple application workers need cross-instance live event delivery. PostgreSQL remains the durable source of truth.

These stages are intentionally not all open issues. We will create the next feature issue only after the current feature has been implemented, reviewed, tested, and merged.

## Architecture direction

The current backend uses FastAPI, SQLAlchemy, PostgreSQL, and Alembic. The target product will need an organization-aware domain model.

```mermaid
flowchart TD
    Member[Member / Team Admin] --> API[FastAPI API]
    API --> Auth[Authentication]
    API --> Policy[Authorization + Organization Scope]
    Policy --> Services[Application Services]
    Services --> DB[(PostgreSQL)]
    Services --> Notification[Notification Service]
    Notification --> DB
    Notification -. optional live event .-> Broker[Redis Pub/Sub]
    Broker --> WS[Authenticated WebSocket Connections]
    WS --> Member
```

This is the **target direction**, not a diagram of fully implemented components. PostgreSQL stores durable records. WebSockets provide live delivery; Redis Pub/Sub may distribute live events across multiple workers, but it is not a replacement for durable notification storage.

Before implementing organization membership, we will review the existing global role model. Organization-specific roles must be associated with a user's membership in that organization, rather than accidentally treating one global role assignment as permission inside every workspace.

## Technology

| Concern | Current / planned approach |
|---|---|
| HTTP API | Python, FastAPI, Pydantic |
| Persistence | PostgreSQL, SQLAlchemy |
| Database migrations | Alembic |
| Authentication | Password hashing and JWT |
| Authorization | FastAPI dependencies and explicit ownership/organization checks |
| Automated testing | Pytest and FastAPI test client — being introduced through implementation |
| API documentation | OpenAPI, Swagger UI, ReDoc |
| Real-time delivery | Authenticated WebSockets — planned |
| Multi-worker live events | Redis Pub/Sub — planned only if needed |
| Local infrastructure and CI | To be introduced when the project reaches those milestones |

## Run locally

### Requirements
- A supported Python version
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/mtundudev/Real-time-user-management.git
cd Real-time-user-management/backend
```

### 2. Create and activate a virtual environment

**Windows PowerShell**
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Linux / macOS / WSL Ubuntu**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a local `.env` file in `backend/` using `.env.example` as a template. Set a real local PostgreSQL URL and generate your own secret and admin password. Do not commit `.env` or production credentials.

### 4. Apply migrations and start the API

From `backend/`, with PostgreSQL running and the virtual environment active:

```bash
alembic upgrade head
uvicorn app.main:app --reload
```

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

Login currently follows FastAPI's `OAuth2PasswordRequestForm` conventions (typically `username` and `password` form fields). Consult the generated API schema for exact request and response formats.

## Security expectations

- Never store or return plaintext passwords.
- Never log passwords, JWTs, or secrets.
- Enforce authorization on the server, not only in the UI.
- Prevent users from changing protected fields or accessing another organization's data.
- Treat platform-level administration separately from organization-level roles.
- Use HTTPS and managed secrets in deployed environments.
- Do not claim production readiness until security behavior, tests, and operational controls have been verified.

## How we build TeamHub

This project is developed one complete feature at a time:

1. Understand the user problem and the acceptance criteria.
2. Create a focused branch from `dev`.
3. Implement one coherent feature, learning unfamiliar concepts as they become necessary.
4. Add tests for the behavior and important failure cases.
5. Open a pull request targeting `dev` and explain design decisions.
6. Review the implementation, address feedback, and verify the checks.
7. Merge only when the feature meets its acceptance criteria; then choose the next feature.

The goal is a usable product and real engineering skill—not a checklist of technologies.

## Product validation

Before expanding the MVP, we plan to speak with a few student clubs, associations, or small teams and ask how they currently manage members, invitations, roles, and announcements. We should validate the workflow and willingness to adopt it before investing in optional infrastructure or monetization.

---

<div align="center">

**TeamHub — Bring your team together.**

<sub>Built by <a href="https://github.com/mtundudev">mtundudev</a>, with a focus on practical product development and sound backend engineering.</sub>

</div>
