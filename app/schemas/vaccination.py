from datetime import date

from pydantic import BaseModel, ConfigDict


class VaccinationBase(BaseModel):
    vaccine_name: str
    date_given: date
    next_date: date | None = None
    batch_number: str | None = None
    vet_clinic: str | None = None
    notes: str | None = None
    document_url: str | None = None


class VaccinationCreate(VaccinationBase):
    pet_id: int


class VaccinationRead(VaccinationBase):
    id: int
    pet_id: int

    model_config = ConfigDict(from_attributes=True)


class VaccinationUpdate(BaseModel):
    vaccine_name: str | None = None
    date_given: date | None = None
    next_date: date | None = None
    batch_number: str | None = None
    vet_clinic: str | None = None
    notes: str | None = None
    document_url: str | None = None
