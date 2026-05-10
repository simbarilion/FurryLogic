from datetime import date
from decimal import Decimal
from enum import StrEnum

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.event import Event
from app.models.pet import Pet


class RecordType(StrEnum):
    """Варианты причин обращения в ветеринарную клинику"""

    TREATMENT = "treatment"  # уход
    GROOMING = "grooming"  # груминг
    VISIT = "visit"  # ежегодный осмотр, профилактика
    ILLNESS = "illness"  # болезнь
    INJURY = "injury"  # травма
    SURGERY = "surgery"  # операция


class HealthRecord(Base):
    """Модель медицинской карты питомца"""

    __tablename__ = "health_records"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    record_type: Mapped[RecordType]  # visit / illness / treatment / surgery / injury / grooming
    title: Mapped[str]
    description: Mapped[str | None]
    date: Mapped[date]
    vet_name: Mapped[str | None]
    cost: Mapped[Decimal | None]
    document_url: Mapped[str | None]  # загрузка анализов, рецептов

    pet: Mapped["Pet"] = relationship(back_populates="health_records")
    event: Mapped["Event | None"] = relationship(back_populates="health_record")
