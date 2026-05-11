from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class WeightLogBase(BaseModel):
    weight: float
    logged_at: date


class WeightLogCreate(BaseModel):
    pet_id: int


class WeightLogRead(BaseModel):
    id: int
    pet_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class WeightLogUpdate(BaseModel):
    pass


class WeightLogDelete(BaseModel):
    id: int
