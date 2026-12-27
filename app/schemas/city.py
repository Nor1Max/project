from uuid import UUID

from pydantic import BaseModel, ConfigDict


class CityOperationSchema(BaseModel):
    
    title: str


class CityResponseSchema(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str