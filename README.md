# FastAPI Todo App

A full-stack todo web app with user login. Each user can register, log in, and manage only their own todos.

**Live demo:** https://fastapi-todo-app-o0dn.onrender.com

*Hosted on Render's free plan, so the first load can take up to 50 seconds.*

## Features

- Register and login using JWT authentication
- Passwords hashed with bcrypt
- Create, edit, delete and mark todos as complete
- Priority levels from 1 to 5
- Each user can only see and change their own todos
- Admin-only endpoints using role-based access
- Change password and phone number endpoints
- 19 automated tests with pytest
- Auto-generated API docs at /docs

## Tech Stack

- Backend: Python, FastAPI, Pydantic
- Database: SQLAlchemy, SQLite (local), PostgreSQL supported, Alembic
- Authentication: JWT (python-jose), passlib, bcrypt
- Frontend: Jinja2, HTML, CSS, JavaScript, Bootstrap
- Testing: pytest
- Deployment: Render

## Run Locally

```bash
git clone https://github.com/aadyaForge/fastapi-todo-app.git
cd fastapi-todo-app
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
set SECRET_KEY=any-long-random-string
uvicorn myTODOAPP.main:app --reload
```

Open http://127.0.0.1:8000 and register an account.
API docs are at http://127.0.0.1:8000/docs

On Mac or Linux, use `source venv/bin/activate` and `export SECRET_KEY=any-long-random-string`.

## Run Tests

```bash
pytest
```

## Environment Variables

- `SECRET_KEY` (required in production): used to sign JWT tokens
- `DATABASE_URL` (optional): database connection URL. Uses a local SQLite file if not set.

## Main API Endpoints

- `POST /auth/` : register a user
- `POST /auth/token` : login and get a JWT
- `GET /todos/` : list your todos
- `POST /todos/todo` : create a todo
- `PUT /todos/todo/{id}` : update a todo
- `DELETE /todos/todo/{id}` : delete a todo
- `PUT /user/password` : change password
- `GET /admin/todo` : list all todos (admin only)
- `GET /healthy` : health check

## Project Structure

- `myTODOAPP/main.py` : app setup
- `myTODOAPP/database.py` : database connection
- `myTODOAPP/models.py` : Users and Todos tables
- `myTODOAPP/routers/` : auth, todos, users and admin routes
- `myTODOAPP/templates/` : Jinja2 HTML pages
- `myTODOAPP/static/` : CSS and JavaScript
- `myTODOAPP/tests/` : pytest tests

## Author

Aadya Muskan
GitHub: https://github.com/aadyaForge
