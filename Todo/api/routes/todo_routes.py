from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Todo.db.database import get_db
from Todo.schemas.todo_schema import (
    MessageResponse,
    TodoCreate,
    TodoReplace,
    TodoResponse,
    TodoStatistics,
    TodoUpdate,
)
from Todo.services import todo_service

router = APIRouter(
    prefix="/api/v1",
    tags=["Todo"],
)

DBSession = Annotated[Session, Depends(get_db)]


@router.post(
    "/todos",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_todo(data: TodoCreate, db: DBSession):
    return todo_service.create(db, data)


@router.get("/todos", response_model=list[TodoResponse])
def get_todos(db: DBSession):
    return todo_service.get_all(db)


@router.get("/todos/statistics", response_model=TodoStatistics)
def get_todo_statistics(db: DBSession):
    return todo_service.statistics(db)


@router.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: DBSession):
    return todo_service.get_one(db, todo_id)


@router.patch("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, data: TodoUpdate, db: DBSession):
    return todo_service.update(db, todo_id, data)


@router.put("/todos/{todo_id}", response_model=TodoResponse)
def replace_todo(todo_id: int, data: TodoReplace, db: DBSession):
    return todo_service.replace(db, todo_id, data)


@router.delete("/todos/{todo_id}", response_model=MessageResponse)
def delete_todo(todo_id: int, db: DBSession):
    return todo_service.delete(db, todo_id)
