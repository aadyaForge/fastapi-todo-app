from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path as PathParam, Request
from fastapi.templating import Jinja2Templates
from jose import JWTError, jwt
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from starlette import status
from starlette.responses import RedirectResponse

from ..database import get_db
from ..models import Todos
from .auth import ALGORITHM, SECRET_KEY, get_current_user

templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))

router = APIRouter(prefix="/todos", tags=["todos"])

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]


class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool


def redirect_to_login():
    response = RedirectResponse(url="/auth/login-page", status_code=status.HTTP_302_FOUND)
    response.delete_cookie(key="access_token")
    return response


def get_user_from_cookie(request: Request):
    """Used by the HTML pages: read the JWT from the cookie. Returns None if missing/invalid."""
    token = request.cookies.get("access_token")
    if not token:
        return None
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None
    if payload.get("sub") is None or payload.get("id") is None:
        return None
    return {"username": payload["sub"], "id": payload["id"], "user_role": payload.get("role")}


### Pages ###

@router.get("/todo-page")
async def render_todo_page(request: Request, db: db_dependency):
    user = get_user_from_cookie(request)
    if user is None:
        return redirect_to_login()
    todos = (
        db.query(Todos)
        .filter(Todos.owner_id == user["id"])
        .order_by(Todos.complete, Todos.priority.desc(), Todos.id)
        .all()
    )
    return templates.TemplateResponse(request, "todo.html", {"todos": todos, "user": user})


@router.get("/add-todo-page")
async def render_add_todo_page(request: Request):
    user = get_user_from_cookie(request)
    if user is None:
        return redirect_to_login()
    return templates.TemplateResponse(request, "add-todo.html", {"user": user})


@router.get("/edit-todo-page/{todo_id}")
async def render_edit_todo_page(request: Request, todo_id: int, db: db_dependency):
    user = get_user_from_cookie(request)
    if user is None:
        return redirect_to_login()
    todo = db.query(Todos).filter(Todos.id == todo_id, Todos.owner_id == user["id"]).first()
    if todo is None:
        return RedirectResponse(url="/todos/todo-page", status_code=status.HTTP_302_FOUND)
    return templates.TemplateResponse(request, "edit-todo.html", {"todo": todo, "user": user})


### Endpoints ###

@router.get("/", status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency, db: db_dependency):
    return db.query(Todos).filter(Todos.owner_id == user.get("id")).all()


@router.get("/todo/{todo_id}")
async def read_todo(user: user_dependency, db: db_dependency, todo_id: int = PathParam(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id, Todos.owner_id == user.get("id")).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=404, detail="Todo not found")


@router.post("/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest):
    todo_model = Todos(**todo_request.model_dump(), owner_id=user.get("id"))
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model


@router.put("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest,
                      todo_id: int = PathParam(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id, Todos.owner_id == user.get("id")).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")
    todo_model.title = todo_request.title
    todo_model.description = todo_request.description
    todo_model.priority = todo_request.priority
    todo_model.complete = todo_request.complete
    db.add(todo_model)
    db.commit()


@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency, db: db_dependency, todo_id: int = PathParam(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id, Todos.owner_id == user.get("id")).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")
    db.delete(todo_model)
    db.commit()
