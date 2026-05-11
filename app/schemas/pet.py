from datetime import date

from pydantic import BaseModel, ConfigDict

from app.models import GenderType


class PetBase(BaseModel):
    name: str
    species: str
    breed: str | None = None
    date_of_birth: date | None = None
    gender: GenderType
    color: str | None = None
    microchip_number: str | None = None
    photo_url: str | None = None


class PetCreate(PetBase):
    pass


class PetRead(PetBase):
    id: int
    owner_id: int

    model_config = ConfigDict(from_attributes=True)  # позволяет создавать экземпляры из атрибутов Python-объектов


class PetUpdate(BaseModel):
    name: str | None = None
    species: str | None = None
    breed: str | None = None
    date_of_birth: date | None = None
    gender: GenderType | None = None
    color: str | None = None
    microchip_number: str | None = None
    photo_url: str | None = None
