from datetime import date
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, String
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
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(64))
    species: Mapped[str] = mapped_column(String(64))  # cat / dog и  т.д.
    breed: Mapped[str | None] = mapped_column(String(255), nullable=True, default=None)
    date_of_birth: Mapped[date | None] = mapped_column(nullable=True, default=None)
    gender: Mapped[GenderType] = mapped_column(
        Enum(GenderType, name="gender_type", values_callable=lambda obj: [e.value for e in obj]), nullable=False
    )
    color: Mapped[str | None] = mapped_column(String(255), nullable=True, default=None)
    microchip_number: Mapped[str | None] = mapped_column(String(255), nullable=True, default=None)
    photo_url: Mapped[str | None] = mapped_column(String(255), nullable=True, default=None)

    owner: Mapped["User"] = relationship("User", back_populates="pets")

    weight_logs: Mapped[list["WeightLog"]] = relationship(
        "WeightLog", back_populates="pet", cascade="all, delete-orphan", passive_deletes=True
    )
    vaccinations: Mapped[list["Vaccination"]] = relationship(
        "Vaccination", back_populates="pet", cascade="all, delete-orphan", passive_deletes=True
    )
    health_records: Mapped[list["HealthRecord"]] = relationship(
        "HealthRecord", back_populates="pet", cascade="all, delete-orphan", passive_deletes=True
    )
    feeding_plan: Mapped["FeedingPlan | None"] = relationship(
        "FeedingPlan", back_populates="pet", cascade="all, delete-orphan", passive_deletes=True, uselist=False
    )
    events: Mapped[list["Event"]] = relationship(
        "Event", back_populates="pet", cascade="all, delete-orphan", passive_deletes=True
    )
    reminders: Mapped[list["Reminder"]] = relationship(
        "Reminder", back_populates="pet", cascade="all, delete-orphan", passive_deletes=True
    )
