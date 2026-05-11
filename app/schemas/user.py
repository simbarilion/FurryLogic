from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, ConfigDict, EmailStr

if TYPE_CHECKING:
    from .pet import PetRead


class UserBase(BaseModel):
    email: EmailStr
    telegram_id: int
    username: str | None = None


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int
    pets: list["PetRead"] = []
    created_at: datetime
    updated_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    email: EmailStr
    telegram_id: int
    username: str | None = None


UserRead.model_rebuild()
