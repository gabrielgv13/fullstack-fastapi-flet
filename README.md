# FastAPI + Flet + SQLite Example

Educational full-stack project using:

- FastAPI for the backend API
- Flet for the frontend UI
- SQLite for persistence

## Project Structure

```text
.
├── src/
│   └── app/
│       ├── api.py
│       ├── db.py
│       ├── main.py
│       ├── ui_login.py
│       └── ui_docs.py
├── scripts/
│   └── db/
│       ├── create_users_db.py
│       └── insert_user.py
├── docs/
│   ├── auth-db-design.md
│   ├── implementation-plan.md
│   └── code-function-reference.md
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10+
- pip

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create the SQLite database and seed default data:

```bash
python scripts/db/create_users_db.py
python scripts/db/insert_user.py
```

## Run

Start API + frontend in a single server:

```bash
python -m fastapi_cli run src/app/main.py --host 0.0.0.0 --port 8550
```

Current ports:

- API + Flet frontend: http://localhost:8550
- API docs: http://localhost:8550/docs

Expected behavior:

- Opening `http://localhost:8550/` returns a JSON index with available paths.
- Login UI is available at `http://localhost:8550/ui/login`.
- Documentation UI is available at `http://localhost:8550/ui/docs`.
- API testing UI is available at `http://localhost:8550/docs`.
- Health check endpoint: `http://localhost:8550/health`.

## API Endpoints

- POST /login
   - Query params: email, password
   - Returns authenticated user (without password)

- GET /users/{user_email}
   - Returns user by email

- POST /signup
   - Body or query params: nome, email, senha
   - Creates a new user

## Database

SQLite file: users.db

Current users table:

```sql
CREATE TABLE IF NOT EXISTS usuarios (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nome TEXT NOT NULL,
      email TEXT NOT NULL,
      senha TEXT NOT NULL
);
```

## Notes

- This project is for learning purposes.
- Passwords are plain text in the current example. Do not use this approach in production.

## License

MIT
