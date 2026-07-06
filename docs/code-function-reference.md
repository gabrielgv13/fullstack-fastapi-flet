# Code Function Reference

This document describes the main functions, the logic they apply, and the specific library features used.

## API Layer

### File: src/app/api.py

#### app = FastAPI(title="Authentication API")
- Responsibility: creates the API application object and route registry.
- Library feature: FastAPI app instance registers decorators like app.get and app.post.

#### get_user_by_email(user_email: str)
- Responsibility: fetch a user by email and return a JSON-safe dictionary.
- Applied logic:
  - Get DB connection from shared helper.
  - Execute SELECT query with email filter.
  - Return 404 if no user exists.
  - Serialize sqlite row to dict.
- Library specifics:
  - app.get maps function to GET /users/{user_email}.
  - HTTPException returns structured error responses.
  - status.HTTP_404_NOT_FOUND provides explicit status semantics.

#### login(email: str, password: str)
- Responsibility: authenticate by email and password.
- Applied logic:
  - Query user record by email.
  - Validate password in app layer.
  - Return 401 when credentials are invalid.
  - Remove senha field from successful response.
- Library specifics:
  - app.post maps function to POST /login.
  - status.HTTP_401_UNAUTHORIZED standardizes auth failure responses.

## Database Core

### File: src/app/db.py

#### get_db()
- Responsibility: provide configured SQLite connection.
- Applied logic:
  - Connect to users.db.
  - Configure row_factory as sqlite3.Row for key-based access.
- Library specifics:
  - sqlite3.connect opens a file-backed DB connection.
  - sqlite3.Row supports dictionary-like column reads.

## UI Layer

### File: src/app/ui_login.py

#### main(page: ft.Page)
- Responsibility: build and render login screen.
- Applied logic:
  - Set page title.
  - Build layout with Container, Row, and Column.
  - Capture email and password inputs.
  - On submit, print values to stdout.
- Library specifics:
  - Flet controls compose UI declaratively.
  - ElevatedButton on_click uses Flet event callback model.

#### ft.app(target=main, port=8550)
- Responsibility: start Flet app and bind UI entry point.
- Library specifics:
  - target parameter identifies the page builder function.
  - port defines web server port for local UI runtime.

### File: src/app/ui_docs.py

#### montar_pagina_docs(page: ft.Page)
- Responsibility: build and render a documentation viewer with file selection.
- Applied logic:
  - Enumerate README.md and markdown files in docs/.
  - Select a file from dropdown.
  - Render content as Markdown in the interface.
- Library specifics:
  - Markdown control renders markdown syntax as formatted content.
  - Dropdown on_change updates rendered content.

## DB Scripts

### File: scripts/db/create_users_db.py
- Responsibility: database bootstrap script.
- Applied logic:
  - Create usuarios table if missing.
  - Insert sample user.
  - Commit and close connection.
- Library specifics:
  - cursor.executescript executes a multi-statement SQL script.

### File: scripts/db/insert_user.py

#### insert_user(nome: str, email: str, senha: str)
- Responsibility: insert one user into usuarios table.
- Applied logic:
  - Execute parameterized INSERT.
  - Commit and close connection.
- Library specifics:
  - SQLite placeholders avoid direct SQL string interpolation risks.

## Current Technical Notes

- The project now uses a simplified layout with `api.py`, `db.py`, `ui_login.py`, `ui_docs.py`, and `main.py` under `src/app`.
