from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class FeedingPlanBase(BaseModel):
    feed_brand: str
    feed_name: str
    daily_norm_grams: int
    package_size_grams: int
    current_stock_grams: int = 0


class FeedingPlanCreate(FeedingPlanBase):
    pet_id: int


class FeedingPlanRead(FeedingPlanBase):
    id: int
    pet_id: int
    days_left: int | None
    next_purchase_date: date | None
    last_updated: datetime

    model_config = ConfigDict(from_attributes=True)


class FeedingPlanUpdate(BaseModel):
    pass


class FeedingPlanDelete(FeedingPlanBase):
    id: int
