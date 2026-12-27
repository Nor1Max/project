from datetime import time
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.city import CityResponseSchema


class PickupCreateSchema(BaseModel):
    
    address: str = Field(min_length=5, max_length=255)
    city_id: UUID
    opens_at: time
    closes_at: time


class PickupUpdateSchema(BaseModel):
    
    address: str | None = Field(min_length=5, max_length=255, default=None)
    city_id: UUID | None = None
    opens_at: time | None = None
    closes_at: time | None = None


class PickupResponseSchema(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    address: str
    city: CityResponseSchema
    opens_at: time
    closes_at: time
    is_active: bool