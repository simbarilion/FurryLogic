from datetime import date
from decimal import Decimal

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.health_record import HealthRecord
from app.models.pet import Pet
from app.models.reminder import Reminder, ReminderType
from app.models.vaccination import Vaccination


class Event(Base):
    """Произошедшие события"""

    __tablename__ = "events"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))

    title: Mapped[str]
    event_type: Mapped[ReminderType]
    event_date: Mapped[date]

    description: Mapped[str | None]
    cost: Mapped[Decimal | None]
    document_url: Mapped[str | None]
    notes: Mapped[str | None]

    reminder_id: Mapped[int | None] = mapped_column(ForeignKey("reminders.id"), nullable=True)
    vaccination_id: Mapped[int | None] = mapped_column(ForeignKey("vaccinations.id"), nullable=True)
    health_record_id: Mapped[int | None] = mapped_column(ForeignKey("health_records.id"), nullable=True)

    pet: Mapped["Pet"] = relationship(back_populates="events")
    reminder: Mapped["Reminder | None"] = relationship(back_populates="events")
    vaccination: Mapped["Vaccination | None"] = relationship(back_populates="event")
    health_record: Mapped["HealthRecord | None"] = relationship(back_populates="event")
