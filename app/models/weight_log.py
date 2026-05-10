from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from .pet import Pet


class WeightLog(Base):
    """Модель динамики веса питомца"""

    __tablename__ = "weight_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    weight: Mapped[float]
    logged_at: Mapped[date] = mapped_column(server_default=func.current_date())
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    pet: Mapped["Pet"] = relationship("Pet", back_populates="weight_logs")
