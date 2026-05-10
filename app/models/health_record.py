from datetime import date
from decimal import Decimal
from enum import StrEnum

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class RecordType(str, StrEnum):
    """Варианты причин обращения в ветеринарную клинику"""

    VISIT = "visit"  # ежегодный осмотр, профилактика
    ILLNESS = "illness"  # болезнь
    TREATMENT = "treatment"  # уход
    SURGERY = "surgery"  # операция


class HealthRecord(Base):
    """Модель медицинской карты питомца"""

    __tablename__ = "health_records"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    record_type: Mapped[RecordType]  # visit / illness / treatment / surgery
    title: Mapped[str]
    description: Mapped[str | None]
    date: Mapped[date]
    vet_name: Mapped[str | None]
    cost: Mapped[Decimal | None]
    document_url: Mapped[str | None]  # загрузка анализов, рецептов
