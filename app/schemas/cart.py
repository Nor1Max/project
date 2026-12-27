from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.schemas.product import ProductResponseSchema


class CartOperationSchema(BaseModel):
    
    product_id: UUID


class CartResponseSchema(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)

    product_id: UUID
    quantity: int
    product: ProductResponseSchema