from typing import Optional

from pydantic import BaseModel, Field


class CreateUser(BaseModel):
    name: str
    age: int = Field(ge=0, le=120)
    male: bool = True


class UserInfo(BaseModel):
    id: int
    name: str
    age: int
    male: bool


class UpdateUser(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = Field(default=None, ge=0, le=120)
    male: Optional[bool] = None