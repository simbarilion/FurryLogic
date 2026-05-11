from datetime import date, datetime

from pydantic import BaseModel, ConfigDict

from ..models.reminder import ReminderType


class ReminderBase(BaseModel):
    title: str
    reminder_type: ReminderType
    scheduled_date: date
    repeat_every_days: int | None = None
    source_id: int | None = None
    source_type: str | None = None


class ReminderCreate(ReminderBase):
    pet_id: int


class ReminderRead(ReminderBase):
    id: int
    pet_id: int
    is_active: bool
    completed_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


class ReminderUpdate(BaseModel):
    title: str | None = None
    reminder_type: ReminderType | None = None
    scheduled_date: date | None = None
    repeat_every_days: int | None = None
    is_active: bool | None = None
