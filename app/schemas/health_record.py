from datetime import date

from pydantic import BaseModel, ConfigDict

from ..models.health_record import RecordType


class HealthRecordBase(BaseModel):
    record_type: RecordType
    title: str
    description: str | None = None
    visit_date: date
    vet_name: str | None = None
    cost: float | None = None
    document_url: str | None = None


class HealthRecordCreate(HealthRecordBase):
    pet_id: int


class HealthRecordRead(HealthRecordBase):
    id: int
    pet_id: int

    model_config = ConfigDict(from_attributes=True)


class HealthRecordUpdate(BaseModel):
    record_type: RecordType
    title: str
    description: str | None = None
    visit_date: date
    vet_name: str | None = None
    cost: float | None = None
    document_url: str | None = None
