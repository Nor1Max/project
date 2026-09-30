# 1. Базовые — без зависимостей
from .auth import CreateUserSchema, CreateUserResponseSchema, LoginUserSchema
from .city import CityOperationSchema, CityResponseSchema
from .user import UserResponseSchema, UpdateUserSchema
from .product import (
    CreateProductSchema,
    UpdateProductSchema,
    ProductResponseSchema,
)

# 2. Зависят от базовых
from .courier import (
    CourierCreateSchema,
    CourierUpdateSchema,
    CourierResponseSchema,
)
from .pickup_point import (
    PickupCreateSchema,
    PickupUpdateSchema,
    PickupResponseSchema,
)
from .cart import CartOperationSchema, CartResponseSchema

# 3. Зависят от courier / pickup
from .order import (
    OrderItemResponseSchema,
    OrderResponseSchema,
    PickupCheckoutSchema,
    CourierCheckoutSchema,
    AssignCourierSchema,
    UpdateOrderStatusSchema,
)

# 4. Зависят от user
from .admin import AdminResponseSchema