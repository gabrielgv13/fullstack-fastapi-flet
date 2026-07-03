# FastAPI + Flet + SQLite Example

Educational full-stack project using:

- FastAPI for the backend API
- Flet for the frontend UI
- SQLite for persistence

## Project Structure

```text
.
├── connector/
│   ├── auth_login.py      # FastAPI endpoints
│   └── conn_db.py         # SQLite connection helper
├── data/
│   ├── create/
│   │   └── create_users_db.py
│   └── insert/
│       └── insert_user.py
├── docs/
│   ├── auth-db-design.md
│   └── implementation-plan.md
├── views/
│   └── login.py           # Flet UI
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
python data/create/create_users_db.py
python data/insert/insert_user.py
```

## Run

Start the backend (terminal 1):

```bash
python -m uvicorn connector.auth_login:app --host 0.0.0.0 --port 8000
```

Start the frontend (terminal 2):

```bash
python views/login.py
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
