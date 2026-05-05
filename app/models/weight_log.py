from datetime import date, datetime

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class WeightLog(Base):
    """Модель динамики веса питомца"""

    __tablename__ = "weight_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    weight: Mapped[float]
    date: Mapped[date] = mapped_column(server_default=func.current_date())
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
