from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.todo import Todo
from app.models.user import User
from app.schemas.todo import TodoCreate, TodoPublic, TodoUpdate

router = APIRouter(tags=["todos"])


def _success_response(data: Any, message: str) -> dict[str, Any]:
    return {
        "success": True,
        "data": data,
        "message": message,
    }


def _get_user_todo_or_404(db: Session, todo_id: int, user_id: int) -> Todo:
    todo = db.scalar(
        select(Todo).where(
            Todo.id == todo_id,
            Todo.user_id == user_id,
            Todo.deleted_at.is_(None),
        )
    )
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo


@router.get("", status_code=status.HTTP_200_OK)
def list_todos(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict[str, Any]:
    todos = db.scalars(
        select(Todo)
        .where(Todo.user_id == current_user.id, Todo.deleted_at.is_(None))
        .order_by(Todo.id.desc())
    ).all()
    data = [TodoPublic.model_validate(todo).model_dump() for todo in todos]
    return _success_response(data, "Todos retrieved successfully")


@router.post("", status_code=status.HTTP_201_CREATED)
def create_todo(
    payload: TodoCreate,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict[str, Any]:
    todo = Todo(
        title=payload.title,
        description=payload.description,
        user_id=current_user.id,
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return _success_response(TodoPublic.model_validate(todo).model_dump(), "Todo created successfully")


@router.get("/{todo_id}", status_code=status.HTTP_200_OK)
def get_todo(
    todo_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict[str, Any]:
    todo = _get_user_todo_or_404(db=db, todo_id=todo_id, user_id=current_user.id)
    return _success_response(TodoPublic.model_validate(todo).model_dump(), "Todo retrieved successfully")


@router.patch("/{todo_id}", status_code=status.HTTP_200_OK)
def update_todo(
    todo_id: int,
    payload: TodoUpdate,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict[str, Any]:
    todo = _get_user_todo_or_404(db=db, todo_id=todo_id, user_id=current_user.id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(todo, field, value)

    db.add(todo)
    db.commit()
    db.refresh(todo)

    return _success_response(TodoPublic.model_validate(todo).model_dump(), "Todo updated successfully")


@router.delete("/{todo_id}", status_code=status.HTTP_200_OK)
def delete_todo(
    todo_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict[str, Any]:
    todo = _get_user_todo_or_404(db=db, todo_id=todo_id, user_id=current_user.id)

    todo.deleted_at = datetime.now(timezone.utc)
    db.add(todo)
    db.commit()

    return _success_response({"id": todo_id}, "Todo deleted successfully")
