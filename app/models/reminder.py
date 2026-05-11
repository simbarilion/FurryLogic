from datetime import date, datetime
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from .event import Event
    from .pet import Pet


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


class ReminderSourceType(StrEnum):
    """С каким разделом связано напоминание"""

    VACCINATION = "vaccination"
    HEALTH_RECORD = "health_record"
    FEEDING_PLAN = "feeding_plan"
    WEIGHT_LOG = "weight_log"


class Reminder(Base):
    """Модель напоминаний"""

    __tablename__ = "reminders"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    reminder_type: Mapped[ReminderType] = mapped_column(
        Enum(ReminderType, name="reminder_type", values_callable=lambda obj: [e.value for e in obj]),
        default=ReminderType.OTHER,
        nullable=False,
    )

    scheduled_date: Mapped[date]
    repeat_every_days: Mapped[int | None] = mapped_column(nullable=True)  # None = одноразовое

    is_active: Mapped[bool] = mapped_column(default=True)
    completed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime | None] = mapped_column(
        server_default=func.now(), server_onupdate=func.now(), nullable=False
    )

    # Связь с источником (чтобы понимать, откуда reminder)
    source_id: Mapped[int | None] = mapped_column(nullable=True)  # ID связанной сущности (vaccination_id и т.д.)
    source_type: Mapped[ReminderSourceType | None] = mapped_column(
        Enum(ReminderSourceType, name="reminder_source_type", values_callable=lambda obj: [e.value for e in obj]),
        nullable=True,
    )

    pet: Mapped["Pet"] = relationship("Pet", back_populates="reminders")
    events: Mapped[list["Event"]] = relationship("Event", back_populates="reminder")
