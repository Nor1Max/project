from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models import OrderStatus
from app.schemas.courier import CourierResponseSchema
from app.schemas.pickup_point import PickupResponseSchema


class OrderItemResponseSchema(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)

    product_id: UUID
    product_title: str
    quantity: int
    price_at_purchase: Decimal


class PickupCheckoutSchema(BaseModel):
    
    pickup_point_id: UUID


class CourierCheckoutSchema(BaseModel):
    
    delivery_address: str


class AssignCourierSchema(BaseModel):
    
    courier_id: UUID


class UpdateOrderStatusSchema(BaseModel):
    
    status: OrderStatus


class OrderResponseSchema(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    total_price: Decimal
    is_pickup: bool
    pickup_point: PickupResponseSchema | None = None
    delivery_address: str | None = None
    courier: CourierResponseSchema | None = None
    status: OrderStatus
    created_at: datetime
    updated_at: datetime
    order_items: list[OrderItemResponseSchema]