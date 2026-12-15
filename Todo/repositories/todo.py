from sqlalchemy import select
from sqlalchemy.orm import Session

from Todo.db.models.todo import Todo


def create(db: Session, data: dict) -> Todo:
    """Create and persist a new Todo record."""
    todo = Todo(**data)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


def get_all(db: Session) -> list[Todo]:
    """Return all Todo records."""
    return list(db.scalars(select(Todo)).all())


def get_one(db: Session, todo_id: int) -> Todo | None:
    """Return a Todo record by primary key, or None if not found."""
    return db.get(Todo, todo_id)


def update(db: Session, todo: Todo, data: dict) -> Todo:
    """Apply field updates to an existing Todo record and persist them."""
    for key, value in data.items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo


def delete(db: Session, todo: Todo) -> None:
    """Delete an existing Todo record from the database."""
    db.delete(todo)
    db.commit()
