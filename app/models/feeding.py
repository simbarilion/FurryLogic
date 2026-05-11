from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from .pet import Pet


class FeedingPlan(Base):
    """Модель плана кормления"""

    __tablename__ = "feeding_plans"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id", ondelete="CASCADE"), unique=True)  # один план на питомца
    feed_brand: Mapped[str] = mapped_column(String(255))
    feed_name: Mapped[str] = mapped_column(String(255))
    daily_norm_grams: Mapped[int]  # грамм в день (расчётный)
    package_size_grams: Mapped[int]  # вес одного мешка/упаковки
    current_stock_grams: Mapped[int] = mapped_column(default=0)

    # Расчётные поля (обновляются через сервис)
    days_left: Mapped[int | None] = mapped_column(nullable=True)  # дней до конца
    next_purchase_date: Mapped[date | None] = mapped_column(nullable=True)

    last_updated: Mapped[datetime] = mapped_column(server_default=func.now())

    pet: Mapped["Pet"] = relationship("Pet", back_populates="feeding_plan")
