from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from .event import Event
    from .pet import Pet


class Vaccination(Base):
    """Модель графика вакцинации питомца"""

    __tablename__ = "vaccinations"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    vaccine_name: Mapped[str]
    date_given: Mapped[date]
    next_date: Mapped[date | None] = mapped_column(nullable=True, default=None)
    batch_number: Mapped[str | None] = mapped_column(nullable=True, default=None)
    vet_clinic: Mapped[str | None] = mapped_column(nullable=True, default=None)
    notes: Mapped[str | None] = mapped_column(nullable=True, default=None)
    document_url: Mapped[str | None] = mapped_column(nullable=True, default=None)

    pet: Mapped["Pet"] = relationship("Pet", back_populates="vaccinations")
    event: Mapped["Event"] = relationship("Event", back_populates="vaccination")
