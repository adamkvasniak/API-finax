from __future__ import annotations

from typing import Annotated
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, StringConstraints

NameStr = StringConstraints(strip_whitespace=True, min_length=1, max_length=255)
PasswordStr = StringConstraints(min_length=8, max_length=128)


class UserCreate(BaseModel):
    name: Annotated[str, NameStr]
    email: EmailStr
    password: Annotated[str, PasswordStr]


class UserPublic(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class RegisterResponse(BaseModel):
    success: bool
    data: UserPublic
    message: str


class TokenData(BaseModel):
    access_token: str
    token_type: Literal["bearer"]
    expires_in: int


class TokenResponse(BaseModel):
    success: bool
    data: TokenData
    message: str
