from datetime import date, datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, Numeric, String, Text, func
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
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id", ondelete="CASCADE"))

    title: Mapped[str] = mapped_column(String(255))
    event_type: Mapped[ReminderType] = mapped_column(
        Enum(ReminderType, name="reminder_type", values_callable=lambda obj: [e.value for e in obj]),
        default=ReminderType.OTHER,
        nullable=False,
    )
    event_date: Mapped[date]

    description: Mapped[str | None] = mapped_column(Text, nullable=True, default=None)
    cost: Mapped[Decimal | None] = mapped_column(Numeric(10, 2), nullable=True, default=None)
    document_url: Mapped[str | None] = mapped_column(String(255), nullable=True, default=None)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True, default=None)

    reminder_id: Mapped[int | None] = mapped_column(ForeignKey("reminders.id", ondelete="SET NULL"), nullable=True)
    vaccination_id: Mapped[int | None] = mapped_column(
        ForeignKey("vaccinations.id", ondelete="SET NULL"), unique=True, nullable=True
    )
    health_record_id: Mapped[int | None] = mapped_column(
        ForeignKey("health_records.id", ondelete="SET NULL"), unique=True, nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime | None] = mapped_column(
        server_default=func.now(), server_onupdate=func.now(), nullable=False
    )

    pet: Mapped["Pet"] = relationship("Pet", back_populates="events")
    reminder: Mapped["Reminder | None"] = relationship("Reminder", back_populates="events")
    vaccination: Mapped["Vaccination | None"] = relationship("Vaccination", back_populates="event", uselist=False)
    health_record: Mapped["HealthRecord | None"] = relationship("HealthRecord", back_populates="event", uselist=False)
