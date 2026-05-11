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
    feed_brand: str | None = None
    feed_name: str | None = None
    daily_norm_grams: int | None = None
    package_size_grams: int | None = None
    current_stock_grams: int | None = None
