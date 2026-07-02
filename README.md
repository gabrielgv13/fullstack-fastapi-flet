# FastAPI + Flet + SQLite Stack Example

A complete full-stack web application example demonstrating how to connect a **Flet** frontend with a **FastAPI** backend, using **SQLite** as the database.

## 📋 Project Structure

```
fullstack/
├── auth/
│   └── auth_login.py          # FastAPI authentication endpoints
├── data/
│   ├── create/
│   │   └── create_users_db.py # Database initialization
│   └── insert/
│        └── insert_user.py    # Database seeding
├── views/
│   └── login.py               # Flet frontend UI
├── docs/
│   ├── auth-db-design.md      # Database schema documentation
│   └── implementation-plan.md # Implementation guidelines
├── README.md                   # This file
├── requirements.txt            # Python dependencies
└── .gitignore                  # Git ignore rules
```

## 🎯 What You'll Learn

This project demonstrates:
- **Backend**: Building REST APIs with FastAPI
- **Frontend**: Creating desktop UIs with Flet
- **Database**: Managing data with SQLite3
- **Communication**: HTTP request/response between frontend and backend
- **Full-Stack Integration**: Connecting all three layers

## 🏗️ Architecture

```
┌─────────────────┐         HTTP/JSON          ┌──────────────────┐
│   Flet App      │  ◄───────────────────►    │   FastAPI Server │
│   (Frontend)    │      requests library      │    (Backend)     │
└─────────────────┘                            └──────────────────┘
                                                       ▲
                                                       │
                                                SQLite Queries
                                                       │
                                                       ▼
                                              ┌──────────────────┐
                                              │    SQLite DB     │
                                              │   (users.db)     │
                                              └──────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/fullstack-fastapi-flet.git
   cd fullstack
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database**
   ```bash
   python data/create/create_users_db.py
   python data/insert/insert_user.py
   ```

### Running the Application

**Terminal 1 - Start FastAPI Backend:**
```bash
python -m uvicorn auth.auth_login:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

**Terminal 2 - Start Flet Frontend:**
```bash
python views/login.py
```

The Flet app window will open automatically.

## 📝 API Endpoints

### Authentication
- **POST** `/login` - User login with email and password
  - Parameters: `email`, `password`
  - Returns: User data or error

### User Management
- **GET** `/users` - Get all users (with pagination)
  - Parameters: `skip`, `limit`
  - Returns: List of users

- **GET** `/users/{user_id}` - Get specific user by ID
  - Parameters: `user_id`
  - Returns: User data or 404 error

- **POST** `/users` - Create new user
  - Parameters: `name`, `email`, `age` (optional)
  - Returns: Created user with ID

- **PUT** `/users/{user_id}` - Update user
  - Parameters: `user_id`, `name`, `email`, `age`
  - Returns: Updated user data

- **DELETE** `/users/{user_id}` - Delete user
  - Parameters: `user_id`
  - Returns: 204 No Content

## 📊 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    age INTEGER
)
```

## 🔗 How Flet Communicates with FastAPI

### Example: Login Flow

**Flet Frontend (views/login.py):**
```python
import requests

response = requests.post(
    "http://localhost:8000/login",
    params={"email": "user@example.com", "password": "password123"}
)

if response.status_code == 200:
    user = response.json()
    print(f"Welcome {user['name']}!")
else:
    print("Login failed!")
```

**FastAPI Backend (auth/auth_login.py):**
```python
@app.post("/login")
def login(email: str, password: str):
    # Query database
    # Verify credentials
    # Return user data as JSON
    return {"id": 1, "name": "John", "email": "john@example.com"}
```

**Data Exchange:**
```
Flet → HTTP POST → FastAPI → SQLite Query → JSON Response → Flet Updates UI
```

## 🛠️ Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Frontend | Flet | Latest |
| Backend | FastAPI | Latest |
| Server | Uvicorn | Latest |
| Database | SQLite3 | Built-in |
| HTTP Client | requests | Latest |

## 📚 Documentation Files

- **`docs/auth-db-design.md`** - Database design and schema
- **`docs/implementation-plan.md`** - Step-by-step implementation guide
- **`IMPLEMENTATION_PLAN_FLET_FASTAPI_LOGIN.md`** - Detailed integration plan
- **`FLET_FASTAPI_GUIDE.md`** - Complete communication guide

## 🔐 Security Notes

⚠️ **This is an educational project.** For production use:
- ✅ Hash passwords with bcrypt
- ✅ Use JWT tokens for authentication
- ✅ Add HTTPS/SSL certificates
- ✅ Implement rate limiting
- ✅ Add input validation
- ✅ Use environment variables for configuration

## 🎓 Learning Path

1. **Understand the Architecture**
   - Read `README.md` and architecture diagram
   - Review database schema in `docs/`

2. **Explore the Code**
   - Start with `views/login.py` (frontend)
   - Then `auth/auth_login.py` (backend)
   - Check database initialization in `data/`

3. **Run the Application**
   - Start backend server
   - Start frontend app
   - Test login functionality

4. **Modify and Extend**
   - Add new endpoints
   - Create new UI components
   - Add more database tables

5. **Deploy**
   - Deploy backend to cloud (Heroku, AWS, etc.)
   - Package frontend as executable
   - Set up CI/CD pipeline

## 🤝 Contributing

This is an educational example. Feel free to:
- Fork and modify
- Add new features
- Improve documentation
- Share improvements

## 📄 License

MIT License - Feel free to use for learning and projects

## 🆘 Troubleshooting

### Backend not responding
```bash
# Make sure backend is running on correct port
curl http://localhost:8000/docs
```

### Database errors
```bash
# Recreate database
python data/create/create_users_db.py
```

### Flet connection errors
```bash
# Check if backend is running
# Verify URL is correct: http://localhost:8000
# Check firewall settings
```

## 📖 Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Flet Docs**: https://flet.dev/
- **SQLite Docs**: https://www.sqlite.org/docs.html
- **Python requests**: https://requests.readthedocs.io/

## 👨‍💻 Author

Created as an educational project for teaching full-stack development with Python.

---

**Star ⭐ this repository if you found it helpful!**
