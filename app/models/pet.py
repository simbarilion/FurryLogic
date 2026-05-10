from datetime import date
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from .event import Event
    from .feeding import FeedingPlan
    from .health_record import HealthRecord
    from .reminder import Reminder
    from .user import User
    from .vaccination import Vaccination
    from .weight_log import WeightLog


class GenderType(StrEnum):
    """Выбор пола питомца"""

    MALE = "male"
    FEMALE = "female"


class Pet(Base):
    """Модель питомца"""

    __tablename__ = "pets"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    name: Mapped[str]
    species: Mapped[str]  # cat / dog и  т.д.
    breed: Mapped[str | None] = mapped_column(nullable=True, default=None)
    date_of_birth: Mapped[date | None] = mapped_column(nullable=True, default=None)
    gender: Mapped[GenderType] = mapped_column(Enum(GenderType, name="gender_type"), nullable=False)
    color: Mapped[str | None] = mapped_column(nullable=True, default=None)
    microchip_number: Mapped[str | None] = mapped_column(nullable=True, default=None)
    photo_url: Mapped[str | None] = mapped_column(nullable=True, default=None)

    owner: Mapped["User"] = relationship("User", back_populates="pets")

    weight_logs: Mapped[list["WeightLog"]] = relationship("WeightLog", cascade="all, delete-orphan")
    vaccinations: Mapped[list["Vaccination"]] = relationship("Vaccination", cascade="all, delete-orphan")
    health_records: Mapped[list["HealthRecord"]] = relationship("HealthRecord", cascade="all, delete-orphan")
    feeding_plans: Mapped[list["FeedingPlan"]] = relationship("FeedingPlan", cascade="all, delete-orphan")
    events: Mapped[list["Event"]] = relationship("Event", cascade="all, delete-orphan")
    reminders: Mapped[list["Reminder"]] = relationship("Reminder", cascade="all, delete-orphan")
