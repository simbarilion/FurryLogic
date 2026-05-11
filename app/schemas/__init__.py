from .event import EventCreate, EventRead, EventUpdate
from .feeding import FeedingPlanCreate, FeedingPlanRead, FeedingPlanUpdate
from .health_record import HealthRecordCreate, HealthRecordRead, HealthRecordUpdate
from .pet import PetCreate, PetRead, PetUpdate
from .reminder import ReminderCreate, ReminderRead, ReminderUpdate
from .user import UserCreate, UserRead, UserUpdate
from .vaccination import VaccinationCreate, VaccinationRead, VaccinationUpdate
from .weight_log import WeightLogCreate, WeightLogRead, WeightLogUpdate

__all__ = [
    "PetCreate",
    "PetRead",
    "PetUpdate",
    "UserCreate",
    "UserRead",
    "UserUpdate",
    "FeedingPlanCreate",
    "FeedingPlanRead",
    "FeedingPlanUpdate",
    "VaccinationCreate",
    "VaccinationRead",
    "VaccinationUpdate",
    "HealthRecordCreate",
    "HealthRecordRead",
    "HealthRecordUpdate",
    "WeightLogCreate",
    "WeightLogRead",
    "WeightLogUpdate",
    "EventCreate",
    "EventRead",
    "EventUpdate",
    "ReminderCreate",
    "ReminderRead",
    "ReminderUpdate",
]
