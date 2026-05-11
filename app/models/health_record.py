from datetime import date, datetime
from decimal import Decimal
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from .event import Event
    from .pet import Pet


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
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id", ondelete="CASCADE"))
    record_type: Mapped[RecordType] = mapped_column(  # visit / illness / treatment / surgery / injury / grooming
        Enum(RecordType, name="record_type", values_callable=lambda obj: [e.value for e in obj]), nullable=False
    )
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True, default=None)
    visit_date: Mapped[date]
    vet_name: Mapped[str | None] = mapped_column(String(255), nullable=True, default=None)
    cost: Mapped[Decimal | None] = mapped_column(Numeric(10, 2), nullable=True, default=None)
    document_url: Mapped[str | None] = mapped_column(
        String(255), nullable=True, default=None
    )  # загрузка анализов, рецептов

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime | None] = mapped_column(
        server_default=func.now(), server_onupdate=func.now(), nullable=False
    )

    pet: Mapped["Pet"] = relationship("Pet", back_populates="health_records")
    event: Mapped["Event | None"] = relationship("Event", back_populates="health_record", uselist=False)
