from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Vaccination(Base):
    """Модель графика вакцинации питомца"""

    __tablename__ = "vaccinations"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    vaccine_name: Mapped[str]
    date_given: Mapped[date]
    next_date: Mapped[date | None]  # рассчитывается автоматически
    batch_number: Mapped[str | None]
    vet_clinic: Mapped[str | None]
    notes: Mapped[str | None]
