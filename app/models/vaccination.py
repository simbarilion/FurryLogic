from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.event import Event
from app.models.pet import Pet


class Vaccination(Base):
    """Модель графика вакцинации питомца"""

    __tablename__ = "vaccinations"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    vaccine_name: Mapped[str]
    date_given: Mapped[date]
    next_date: Mapped[date | None]
    batch_number: Mapped[str | None]
    vet_clinic: Mapped[str | None]
    notes: Mapped[str | None]
    document_url: Mapped[str | None]

    pet: Mapped["Pet"] = relationship(back_populates="vaccinations")
    event: Mapped["Event | None"] = relationship(foreign_keys="[Event.vaccination_id]")
