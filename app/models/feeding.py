from datetime import date, datetime

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.pet import Pet


class FeedingPlan(Base):
    """Модель плана кормления"""

    __tablename__ = "feeding_plans"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"), unique=True)  # один план на питомца
    feed_brand: Mapped[str]
    feed_name: Mapped[str]
    daily_norm_grams: Mapped[int]  # грамм в день (расчётный)
    package_size_grams: Mapped[int]  # вес одного мешка/упаковки
    current_stock_grams: Mapped[int] = mapped_column(default=0)
    last_updated: Mapped[datetime] = mapped_column(server_default=func.now())

    # Расчётные поля (считать на лету)
    # days_left: Mapped[int | None] = mapped_column(nullable=True)  # дней до конца
    # next_purchase_date: Mapped[date | None] = mapped_column(nullable=True)

    pet: Mapped["Pet"] = relationship(back_populates="feeding_plan")


class FeedingLog(Base):
    """Модель истории кормления"""

    __tablename__ = "feeding_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    date: Mapped[date]
    amount_grams: Mapped[int]
    notes: Mapped[str | None]

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
