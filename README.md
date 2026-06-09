# ✅ Todo Backend — Django REST Framework + JWT
**QSkill Internship | Slab 1 | Backend Development**

---

## 🛠️ Tech Stack
| Layer | Technology |
|-------|-----------|
| Framework | Django 4.x + Django REST Framework |
| Auth | JWT via `djangorestframework-simplejwt` |
| Database | SQLite (dev) — swap for PostgreSQL in prod |
| CORS | `django-cors-headers` |

---

## 🚀 Setup & Run

```bash
# 1. Clone / unzip the project
cd todo_project

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. (Optional) Create superuser for Django Admin
python manage.py createsuperuser

# 6. Start server
python manage.py runserver
```

Server runs at: **http://127.0.0.1:8000/**

---

## 🔐 Authentication Endpoints

| Method | URL | Description | Auth Required |
|--------|-----|-------------|---------------|
| POST | `/api/auth/register/` | Register new user | ❌ |
| POST | `/api/auth/login/` | Login → get JWT tokens | ❌ |
| POST | `/api/auth/token/refresh/` | Refresh access token | ❌ |
| POST | `/api/auth/logout/` | Logout (invalidate refresh) | ✅ |
| GET | `/api/auth/profile/` | Get current user info | ✅ |

### Register
```json
POST /api/auth/register/
{
  "username": "sucharitha",
  "email": "sucharitha@example.com",
  "password": "mypassword",
  "password2": "mypassword"
}
```

### Login
```json
POST /api/auth/login/
{
  "username": "sucharitha",
  "password": "mypassword"
}
// Response:
{
  "access": "<JWT_ACCESS_TOKEN>",
  "refresh": "<JWT_REFRESH_TOKEN>"
}
```

> **All Todo endpoints require:** `Authorization: Bearer <access_token>` header.

---

## 📋 Todo Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/todos/` | List all todos (with filters) |
| POST | `/api/todos/` | Create a new todo |
| GET | `/api/todos/<id>/` | Get a single todo |
| PUT | `/api/todos/<id>/` | Full update a todo |
| PATCH | `/api/todos/<id>/` | Partial update a todo |
| DELETE | `/api/todos/<id>/` | Delete a todo |
| PATCH | `/api/todos/<id>/complete/` | Mark todo as **completed** |
| PATCH | `/api/todos/<id>/incomplete/` | Mark todo as **incomplete** |
| DELETE | `/api/todos/clear-completed/` | Delete all completed todos |

### Create Todo
```json
POST /api/todos/
{
  "title": "Complete internship project",
  "description": "Build Django Todo backend",
  "priority": "high",
  "due_date": "2026-07-01"
}
```

### Filter Todos
```
GET /api/todos/?completed=false          # pending todos
GET /api/todos/?completed=true           # completed todos
GET /api/todos/?priority=high            # high priority only
GET /api/todos/?completed=false&priority=medium
```

### Todo Object Schema
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "is_completed": false,
  "priority": "medium",       // low | medium | high
  "due_date": "2026-06-15",
  "created_at": "2026-06-09T10:00:00Z",
  "updated_at": "2026-06-09T10:00:00Z"
}
```

---

## 🗂️ Project Structure
```
todo_project/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3
├── todo_project/
│   ├── settings.py         # All configuration
│   ├── urls.py             # Root URL router
│   └── wsgi.py
├── accounts/               # Auth app
│   ├── serializers.py      # Register / User serializers
│   ├── views.py            # register, login, logout, profile
│   └── urls.py
└── todos/                  # Todo app
    ├── models.py           # Todo model
    ├── serializers.py      # TodoSerializer
    ├── views.py            # All 5 controllers
    ├── urls.py
    └── admin.py
```

---

## 🧪 Testing with cURL

```bash
# Register
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"john","email":"john@test.com","password":"test1234","password2":"test1234"}'

# Login
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"john","password":"test1234"}'

# Create Todo (replace TOKEN)
curl -X POST http://127.0.0.1:8000/api/todos/ \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"My first todo","priority":"high"}'

# List Todos
curl http://127.0.0.1:8000/api/todos/ \
  -H "Authorization: Bearer TOKEN"

# Mark Complete
curl -X PATCH http://127.0.0.1:8000/api/todos/1/complete/ \
  -H "Authorization: Bearer TOKEN"

# Delete
curl -X DELETE http://127.0.0.1:8000/api/todos/1/ \
  -H "Authorization: Bearer TOKEN"
```

---

## 👩‍💻 Author
**Gangapuram Sucharitha** | QSkill Internship 2026
