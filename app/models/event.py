from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.reminder import ReminderType

if TYPE_CHECKING:
    from .health_record import HealthRecord
    from .pet import Pet
    from .reminder import Reminder
    from .vaccination import Vaccination


class Event(Base):
    """Произошедшие события"""

    __tablename__ = "events"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))

    title: Mapped[str]
    event_type: Mapped[ReminderType] = mapped_column(
        Enum(ReminderType, name="reminder_type"), default=ReminderType.OTHER, nullable=False
    )
    event_date: Mapped[date]

    description: Mapped[str | None] = mapped_column(nullable=True, default=None)
    cost: Mapped[Decimal | None] = mapped_column(nullable=True, default=None)
    document_url: Mapped[str | None] = mapped_column(nullable=True, default=None)
    notes: Mapped[str | None] = mapped_column(nullable=True, default=None)

    reminder_id: Mapped[int | None] = mapped_column(ForeignKey("reminders.id"), nullable=True)
    vaccination_id: Mapped[int | None] = mapped_column(ForeignKey("vaccinations.id"), nullable=True)
    health_record_id: Mapped[int | None] = mapped_column(ForeignKey("health_records.id"), nullable=True)

    pet: Mapped["Pet"] = relationship("Pet", back_populates="events")
    reminder: Mapped["Reminder | None"] = relationship("Reminder", back_populates="events")
    vaccination: Mapped["Vaccination | None"] = relationship("Vaccination", back_populates="event")
    health_record: Mapped["HealthRecord | None"] = relationship("HealthRecord", back_populates="event")
