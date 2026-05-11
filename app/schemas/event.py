from datetime import date

from pydantic import BaseModel, ConfigDict

from ..models.reminder import ReminderType


class EventBase(BaseModel):
    title: str
    event_type: ReminderType
    event_date: date
    description: str | None = None
    cost: float | None = None
    document_url: str | None = None
    notes: str | None = None


class EventCreate(EventBase):
    pet_id: int
    reminder_id: int | None = None
    vaccination_id: int | None = None
    health_record_id: int | None = None


class EventRead(EventBase):
    id: int
    pet_id: int

    reminder_id: int | None = None
    vaccination_id: int | None = None
    health_record_id: int | None = None

    model_config = ConfigDict(from_attributes=True)


class EventUpdate(BaseModel):
    title: str
    event_type: ReminderType
    event_date: date
    description: str | None = None
    cost: float | None = None
    document_url: str | None = None
    notes: str | None = None
