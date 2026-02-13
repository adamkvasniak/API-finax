from __future__ import annotations

from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

TitleStr = StringConstraints(strip_whitespace=True, min_length=1, max_length=255)


class TodoCreate(BaseModel):
    title: Annotated[str, TitleStr]
    description: str | None = None

    model_config = ConfigDict(str_strip_whitespace=True)


class TodoUpdate(BaseModel):
    title: Annotated[str, TitleStr] | None = None
    description: str | None = None
    completed: bool | None = None

    model_config = ConfigDict(str_strip_whitespace=True)


class TodoPublic(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    user_id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
