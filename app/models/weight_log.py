from datetime import date, datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from .pet import Pet


class WeightLog(Base):
    """Модель динамики веса питомца"""

    __tablename__ = "weight_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id", ondelete="CASCADE"))
    weight: Mapped[Decimal] = mapped_column(Numeric(5, 2))
    logged_at: Mapped[date] = mapped_column(server_default=func.current_date())
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    pet: Mapped["Pet"] = relationship("Pet", back_populates="weight_logs")
