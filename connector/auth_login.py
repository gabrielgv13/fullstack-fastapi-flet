from fastapi import FastAPI, HTTPException, status
import sqlite3
import conn_db as cb

app = FastAPI(title="Authentication API")

@app.get("/users/{user_email}")
def login(user_email: str):
    """Retrieve a specific user by ID"""
    conn = cb.get_db()
    cursor = conn.execute(
        "SELECT id, name FROM users WHERE email = ?",
        (user_email,)
    )
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with email {user_email} doesn't exist"
        )
    else:
        cursor = conn.execute(
            "SELECT password FROM users WHERE email = ?",
            (user_email,)
        )
        user_password = cursor.fetchone()
        if user_password:
            user = dict(user)
            user["password"] = user_password["password"]
            if input_password = input("Enter password: ")
            if input_password.value != user["password"]:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Incorrect password"
                )
            else:
                print("Login successful!")

    return dict(user)