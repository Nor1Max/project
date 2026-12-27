from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class CreateProductSchema(BaseModel):
    
    title: str
    description: str | None = None
    weight: int
    price: Decimal


class UpdateProductSchema(BaseModel):
    
    title: str | None = None
    description: str | None = None
    weight: int | None = None
    price: Decimal | None = None


class ProductResponseSchema(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    description: str | None = None
    weight: int
    price: Decimal