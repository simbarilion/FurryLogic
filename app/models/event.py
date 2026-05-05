from datetime import date
from decimal import Decimal

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.pet import Pet


class Event(Base):
    """Произошедшие события"""

    __tablename__ = "events"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))

    title: Mapped[str]
    event_type: Mapped[str]  # vaccination, vet_visit, grooming, illness, surgery и т.д.

    event_date: Mapped[date]
    description: Mapped[str | None]
    cost: Mapped[Decimal | None]
    document_url: Mapped[str | None]
    notes: Mapped[str | None]

    pet: Mapped["Pet"] = relationship(back_populates="events")
