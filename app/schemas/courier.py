from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.city import CityResponseSchema


class CourierCreateSchema(BaseModel):
    
    first_name: str = Field(min_length=2, max_length=50)
    last_name: str = Field(min_length=2, max_length=50)
    patronymic: str | None = Field(min_length=2, max_length=50, default=None)
    age: int = Field(ge=18, le=100)
    phone: int = Field(ge=70000000000, le=79999999999)
    city_id: UUID


class CourierUpdateSchema(BaseModel):
    
    first_name: str | None = Field(min_length=2, max_length=50, default=None)
    last_name: str | None = Field(min_length=2, max_length=50, default=None)
    patronymic: str | None = Field(min_length=2, max_length=50, default=None)
    age: int | None = Field(ge=18, le=100, default=None)
    phone: int | None = Field(ge=70000000000, le=79999999999, default=None)
    city_id: UUID | None = None
    is_active: bool | None = None


class CourierResponseSchema(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    first_name: str
    last_name: str
    patronymic: str | None = None
    age: int
    phone: int
    city: CityResponseSchema
    is_active: bool