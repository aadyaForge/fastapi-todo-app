# FastAPI Todo App

A full-stack todo application with user authentication. Each user registers, logs in and manages only their own todos.

**Live demo:** _add your Render link here_

## Features
- Register / login with **JWT** authentication and **bcrypt** password hashing
- Create, edit, delete and mark todos complete (with priority levels 1-5)
- Per-user data isolation: users can only access their own todos
- Admin endpoints (role-based access control) and change-password / phone-number endpoints
- Server-rendered pages with **Jinja2**, **Bootstrap** and vanilla **JavaScript** (fetch API)
- **SQLAlchemy** ORM with PostgreSQL (SQLite by default for local use), Alembic migrations
- **19 automated tests** with pytest

## Tech stack
Python, FastAPI, SQLAlchemy, Pydantic, JWT (python-jose), Jinja2, HTML/CSS/JavaScript, Bootstrap, PostgreSQL/SQLite, Pytest

## Run locally
```bash
git clone <your-repo-url>
cd <repo>
python -m venv venv
venv\Scripts\activate        # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
set SECRET_KEY=any-long-random-string   # Mac/Linux: export SECRET_KEY=...
uvicorn myTODOAPP.main:app --reload
```
Open http://127.0.0.1:8000 and register an account. API docs: http://127.0.0.1:8000/docs

## Run tests
```bash
pytest
```

## Deploy (Render)
1. Push this repo to GitHub.
2. On render.com: **New → Blueprint** (uses `render.yaml`) or **New → Web Service**.
3. Build: `pip install -r requirements.txt`  |  Start: `uvicorn myTODOAPP.main:app --host 0.0.0.0 --port $PORT`
4. Set the `SECRET_KEY` environment variable. For a persistent database, add a Render PostgreSQL instance and set `DATABASE_URL`.

## Project structure
```
myTODOAPP/
  main.py        app setup, routers, static files
  database.py    engine/session (reads DATABASE_URL)
  models.py      Users, Todos tables
  routers/       auth, todos (API + pages), users, admin
  templates/     Jinja2 pages
  static/        CSS / JS
  tests/         pytest suite
```
