from datetime import date
from enum import StrEnum

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.event import Event
from app.models.feeding import FeedingPlan
from app.models.health_record import HealthRecord
from app.models.reminder import Reminder
from app.models.user import User
from app.models.vaccination import Vaccination
from app.models.weight_log import WeightLog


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
    breed: Mapped[str | None]
    date_of_birth: Mapped[date | None]
    gender: Mapped[GenderType]
    color: Mapped[str | None]
    microchip_number: Mapped[str | None]
    photo_url: Mapped[str | None]

    owner: Mapped["User"] = relationship(back_populates="pets")

    weight_logs: Mapped[list["WeightLog"]] = relationship(cascade="all, delete-orphan")
    vaccinations: Mapped[list["Vaccination"]] = relationship(cascade="all, delete-orphan")
    health_records: Mapped[list["HealthRecord"]] = relationship(cascade="all, delete-orphan")
    feeding_plans: Mapped[list["FeedingPlan"]] = relationship(cascade="all, delete-orphan")
    events: Mapped[list["Event"]] = relationship(cascade="all, delete-orphan")
    reminders: Mapped[list["Reminder"]] = relationship(cascade="all, delete-orphan")
