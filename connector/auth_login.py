from fastapi import FastAPI, HTTPException, status
from connector import conn_db as cb

app = FastAPI(title="Authentication API")

@app.get("/users/{user_email}")
def get_user_by_email(user_email: str):
    """Retrieve a specific user by email."""
    conn = cb.get_db()
    cursor = conn.execute(
        "SELECT id, nome, email FROM usuarios WHERE email = ?",
        (user_email,)
    )
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with email {user_email} doesn't exist"
        )
    return dict(user)


@app.post("/login")
def login(email: str, password: str):
    """Validate user credentials."""
    conn = cb.get_db()
    cursor = conn.execute(
        "SELECT id, nome, email, senha FROM usuarios WHERE email = ?",
        (email,)
    )
    user = cursor.fetchone()
    conn.close()

    if not user or user["senha"] != password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    user_dict = dict(user)
    user_dict.pop("senha", None)
    return user_dict