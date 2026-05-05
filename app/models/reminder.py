from datetime import datetime

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.pet import Pet


class Reminder(Base):
    """Модель напоминаний"""

    __tablename__ = "reminders"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    title: Mapped[str]
    reminder_type: Mapped[str]  # vaccination / vet_visit / grooming / feeding / deworming

    scheduled_date: Mapped[datetime]
    repeat_every_days: Mapped[int | None]  # None = одноразовое

    is_active: Mapped[bool] = mapped_column(default=True)
    last_sent: Mapped[datetime | None]

    source_id: Mapped[int | None]  # ID связанной сущности (vaccination_id, event_id и т.д.)
    source_type: Mapped[str | None]  # "vaccination", "health_record" и т.д.

    pet: Mapped["Pet"] = relationship(back_populates="reminders")
