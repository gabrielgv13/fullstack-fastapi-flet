# FastAPI + Flet + SQLite Implementation Plan

## Goal
Build a fullstack Python application where:
- `Flet` provides the frontend UI
- `FastAPI` provides the backend API and business logic
- `SQLite` stores application data during the early stage

## Responsibilities by Layer

### Flet
- Render forms, lists, dashboards, and navigation
- Collect user input
- Call backend API endpoints
- Display loading, error, and success states
- Store only lightweight UI state locally

### FastAPI
- Expose endpoints for authentication and CRUD operations
- Validate request and response data with Pydantic
- Enforce business rules
- Handle password verification, sessions, and authorization
- Isolate the frontend from direct database access

### SQLite
- Persist users, sessions, and domain entities
- Support development and small deployments
- Serve as an easy starting database before moving to PostgreSQL if needed

## Recommended Architecture
`Flet UI -> API client -> FastAPI routes -> service layer -> repository/database layer -> SQLite`

## Project Structure
```text
fullstack/
  frontend/
    app.py
    views/
    components/
    api_client.py
    state.py
  backend/
    main.py
    routes/
    schemas/
    services/
    models/
    database.py
    auth.py
  docs/
    implementation-plan.md
    auth-db-design.md
  tests/
    backend/
    integration/
  requirements.txt
```

## Phase 1 - Foundation
- Create a clear frontend/backend folder structure
- Add dependency management with `requirements.txt` or `pyproject.toml`
- Add shared environment configuration
- Define the first domain entity besides users

## Phase 2 - Database Layer
- Add a database access layer
- Prefer `SQLAlchemy` plus `Alembic` for maintainability
- Create tables for users, password hashes, sessions, and the first business entity
- Add timestamps and unique constraints where appropriate

## Phase 3 - Backend API
- Create `FastAPI` app entrypoint
- Add health check endpoint
- Add authentication endpoints:
  - `POST /auth/register`
  - `POST /auth/login`
  - `POST /auth/logout`
  - `GET /auth/me`
- Add CRUD endpoints for the first domain module

## Phase 4 - Security
- Hash passwords with `bcrypt` or `argon2`
- Never store plain-text passwords
- Add session tokens or JWT-based auth
- Add request validation and consistent error handling
- Protect private routes

## Phase 5 - Frontend Integration
- Move `Flet` code into `frontend/app.py`
- Create reusable components for form fields and buttons
- Add a small API client wrapper for HTTP requests
- Connect login and registration screens to backend endpoints
- Add a dashboard screen after successful login

## Phase 6 - CRUD Flow
- Pick one real feature, such as:
  - contacts
  - tasks
  - products
  - notes
- Build the flow end-to-end:
  - create
  - list
  - update
  - delete
- Keep all data access behind FastAPI

## Phase 7 - Quality
- Add backend unit tests for services
- Add API tests for auth and CRUD routes
- Add frontend checks for common user flows
- Add logging and structured error messages

## Phase 8 - Deployment
- Run backend with `uvicorn`
- Run frontend with `flet`
- Keep SQLite for local and early-stage use
- Upgrade to PostgreSQL when concurrency or scale grows

## Suggested First Milestone
Build this minimal vertical slice first:
1. User registration
2. User login
3. Session validation
4. One protected dashboard page in `Flet`
5. One protected CRUD module

## Recommended Libraries
- `fastapi`
- `uvicorn`
- `flet`
- `sqlalchemy`
- `alembic`
- `pydantic`
- `passlib[bcrypt]` or `argon2-cffi`
- `httpx`

## Practical Notes
- Keep `Flet` as a real frontend, not as direct database access code
- Keep backend route handlers thin and move logic into services
- Treat SQLite as a starting point, not a forever choice for heavy concurrency
- Design the app so replacing SQLite with PostgreSQL later requires minimal code changes
