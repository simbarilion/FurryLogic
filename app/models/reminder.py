from datetime import date, datetime
from enum import StrEnum

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.event import Event
from app.models.pet import Pet


class ReminderType(StrEnum):
    """Варианты типов напоминаний"""

    VACCINATION = "vaccination"
    DEWORMING = "deworming"
    GROOMING = "grooming"
    VET_VISIT = "vet_visit"
    FEEDING_PURCHASE = "feeding_purchase"
    WEIGHT_CHECK = "weight_check"
    SHOPPING = "shopping"
    DAILY_CARE = "daily_care"
    OTHER = "other"


class Reminder(Base):
    """Модель напоминаний"""

    __tablename__ = "reminders"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    title: Mapped[str]
    reminder_type: Mapped[ReminderType] = mapped_column(default=ReminderType.OTHER)

    scheduled_date: Mapped[date]
    repeat_every_days: Mapped[int | None] = mapped_column(nullable=True)  # None = одноразовое

    is_active: Mapped[bool] = mapped_column(default=True)
    completed_at: Mapped[datetime | None] = mapped_column(nullable=True)

    # Связь с источником (чтобы понимать, откуда reminder)
    source_id: Mapped[int | None] = mapped_column(nullable=True)  # ID связанной сущности (vaccination_id и т.д.)
    source_type: Mapped[str | None] = mapped_column(nullable=True)  # vaccination, health_record, feeding, weight_log

    pet: Mapped["Pet"] = relationship(back_populates="reminders")
    events: Mapped[list["Event"]] = relationship(back_populates="reminder")
