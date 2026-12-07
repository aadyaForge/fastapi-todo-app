FastAPI Todo App

A full-stack todo application with secure user authentication. Users register, log in, and manage their own todos. Each user can only see and change their own data.

Live demo: https://fastapi-todo-app.onrender.com (replace with your Render link)
Source code: https://github.com/aadyaForge/fastapi-todo-app

The free Render plan sleeps when idle, so the first load can take about 30 seconds.

Screenshots

Add 2 or 3 screenshots here (login page, todo list, edit page).

![Todo list](screenshots/todo-list.png)
Features
Authentication: register and log in with JWT tokens; passwords hashed with bcrypt
Todo management: create, edit, delete, and mark todos complete, with priority levels 1 to 5
Data isolation: users can only access their own todos
Role-based access: admin-only endpoints to view and delete any todo
Account endpoints: change password and update phone number
Server-rendered UI: Jinja2 templates with Bootstrap and vanilla JavaScript (Fetch API)
Database: SQLAlchemy ORM with PostgreSQL in production and SQLite for local use; Alembic for migrations
Testing: 19 automated tests with pytest
Auto-generated API docs at /docs (Swagger UI)
Tech Stack
Area	Tools
Backend	Python, FastAPI, Pydantic
Database	SQLAlchemy, PostgreSQL / SQLite, Alembic
Auth	JWT (python-jose), passlib + bcrypt
Frontend	Jinja2, HTML, CSS, JavaScript, Bootstrap
Testing	pytest, httpx
Deployment	Render
Run Locally
bash
git clone https://github.com/aadyaForge/fastapi-todo-app.git
cd fastapi-todo-app

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac / Linux

pip install -r requirements.txt

set SECRET_KEY=any-long-random-string      # Windows (cmd)
# export SECRET_KEY=any-long-random-string # Mac / Linux

uvicorn myTODOAPP.main:app --reload

Open http://127.0.0.1:8000 and register an account. API documentation: http://127.0.0.1:8000/docs

Environment variables
Variable	Required	Description
SECRET_KEY	Yes (production)	Secret used to sign JWT tokens
DATABASE_URL	No	Database URL. Defaults to a local SQLite file
Run Tests
bash
pytest
API Overview
Method	Endpoint	Description
POST	/auth/	Register a new user
POST	/auth/token	Log in and receive a JWT
GET	/todos/	List your todos
POST	/todos/todo	Create a todo
GET	/todos/todo/{id}	Get one of your todos
PUT	/todos/todo/{id}	Update a todo
DELETE	/todos/todo/{id}	Delete a todo
GET	/user/	Get your profile
PUT	/user/password	Change password
GET	/admin/todo	List all todos (admin only)
DELETE	/admin/todo/{id}	Delete any todo (admin only)
GET	/healthy	Health check
Deployment (Render)
Push the repo to GitHub.
On Render, choose New, then Blueprint, and select the repo (it uses render.yaml).
Or create a Web Service manually:
Build command: pip install -r requirements.txt
Start command: uvicorn myTODOAPP.main:app --host 0.0.0.0 --port $PORT
Set the SECRET_KEY environment variable.
For data that persists across deploys, add a Render PostgreSQL database and set DATABASE_URL.
Project Structure
myTODOAPP/
├── main.py          # App setup, routers, static files
├── database.py      # Engine and session (reads DATABASE_URL)
├── models.py        # Users and Todos tables
├── routers/
│   ├── auth.py      # Register, login, JWT
│   ├── todos.py     # Todo API and HTML pages
│   ├── users.py     # Profile, password, phone
│   └── admin.py     # Admin-only endpoints
├── templates/       # Jinja2 pages
├── static/          # CSS and JavaScript
├── alembic/         # Database migrations
└── tests/           # pytest suite
What I Learned
Designing a REST API with FastAPI and validating input with Pydantic
Implementing JWT authentication and role-based access control
Modelling relational data with SQLAlchemy and managing schema changes with Alembic
Keeping secrets out of source code with environment variables
Writing automated tests and deploying a web service to the cloud
Author

Aadya Muskan GitHub: aadyaForge
