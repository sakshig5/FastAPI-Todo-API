from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from Todo.db.models.todo import Todo
from Todo.repositories import todo as repository
from Todo.schemas.todo_schema import TodoCreate, TodoReplace, TodoUpdate


def create(db: Session, data: TodoCreate) -> Todo:
    """Create a new todo item."""
    return repository.create(db, data.model_dump())


def get_all(db: Session) -> list[Todo]:
    """Retrieve all todo items."""
    return repository.get_all(db)


def get_one(db: Session, todo_id: int) -> Todo:
    """Retrieve a single todo item by ID or raise 404."""
    todo = repository.get_one(db, todo_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found",
        )
    return todo


def update(db: Session, todo_id: int, data: TodoUpdate) -> Todo:
    """Partially update an existing todo item."""
    todo = get_one(db, todo_id)
    updated_data = data.model_dump(exclude_unset=True, exclude_none=True)

    if not updated_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No data provided for update",
        )

    return repository.update(db, todo, updated_data)


def replace(db: Session, todo_id: int, data: TodoReplace) -> Todo:
    """Fully replace an existing todo item's fields."""
    todo = get_one(db, todo_id)
    return repository.update(db, todo, data.model_dump())


def delete(db: Session, todo_id: int) -> dict[str, str]:
    """Delete an existing todo item."""
    todo = get_one(db, todo_id)
    repository.delete(db, todo)
    return {"message": "Todo deleted successfully"}


def statistics(db: Session) -> dict[str, int | float]:
    """Calculate completion statistics across all todos."""
    todos = repository.get_all(db)
    total = len(todos)
    completed = sum(1 for item in todos if item.completed)

    return {
        "total": total,
        "completed": completed,
        "pending": total - completed,
        "completion_percentage": round(completed / total * 100, 2) if total else 0.0,
    }
