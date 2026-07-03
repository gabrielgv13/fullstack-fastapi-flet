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
│       ├── api/
│       │   └── routes/
│       │       └── auth_login.py
│       ├── core/
│       │   └── db/
│       │       └── conn_db.py
│       └── ui/
│           └── login.py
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

Start the backend (terminal 1):

```bash
python -m fastapi_cli run src/app/api/routes/auth_login.py --host 0.0.0.0 --port 8000
```

Start the frontend (terminal 2):

```bash
flet run src/app/ui/login.py
```

Current ports:

- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs
- Flet frontend: http://localhost:8550

## API Endpoints

- POST /login
   - Query params: email, password
   - Returns authenticated user (without password)

- GET /users/{user_email}
   - Returns user by email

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
