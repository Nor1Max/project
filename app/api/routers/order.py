from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import OrderServiceDep, UserIdDep, require_admin
from app.schemas import (
    AssignCourierSchema,
    CourierCheckoutSchema,
    OrderResponseSchema,
    PickupCheckoutSchema,
    UpdateOrderStatusSchema,
)

# ─── Public ────────────────────────────────────────────────

public_router = APIRouter(tags=["Order"])


@public_router.get("/my", response_model=list[OrderResponseSchema])
async def get_my_orders(order_service: OrderServiceDep, user_id: UserIdDep) -> list[OrderResponseSchema]:

    return await order_service.get_orders_by_user(user_id)


@public_router.get("/{order_id}", response_model=OrderResponseSchema)
async def get_order_by_id(order_service: OrderServiceDep, order_id: UUID, user_id: UserIdDep) -> OrderResponseSchema:

    return await order_service.get_order_by_id(order_id, user_id)


@public_router.post("/checkout/pickup", response_model=OrderResponseSchema)
async def checkout_pickup(order_service: OrderServiceDep, user_id: UserIdDep, data: PickupCheckoutSchema) -> OrderResponseSchema:

    return await order_service.checkout_pickup(user_id, data)


@public_router.post("/checkout/courier", response_model=OrderResponseSchema)
async def checkout_courier(order_service: OrderServiceDep, user_id: UserIdDep, data: CourierCheckoutSchema) -> OrderResponseSchema:

    return await order_service.checkout_courier(user_id, data)


@public_router.post("/{order_id}/cancel", response_model=OrderResponseSchema)
async def cancel_order(order_service: OrderServiceDep, order_id: UUID, user_id: UserIdDep,) -> OrderResponseSchema:

    return await order_service.cancel_order(order_id, user_id)


# ─── Admin ─────────────────────────────────────────────────

admin_router = APIRouter(tags=["Admin Order"], dependencies=[Depends(require_admin)],)


@admin_router.get("/all", response_model=list[OrderResponseSchema])
async def get_orders_all(order_service: OrderServiceDep) -> list[OrderResponseSchema]:

    return await order_service.get_orders_all()


@admin_router.get("/{user_id}", response_model=list[OrderResponseSchema])
async def get_orders_by_user(order_service: OrderServiceDep, user_id: UUID) -> list[OrderResponseSchema]:

    return await order_service.get_orders_by_user(user_id)


@admin_router.get("/{order_id}/{user_id}", response_model=OrderResponseSchema)
async def get_order_by_id(order_service: OrderServiceDep, order_id: UUID, user_id: UUID) -> OrderResponseSchema:

    return await order_service.get_order_by_id(order_id, user_id)


@admin_router.patch("/{order_id}/status", response_model=OrderResponseSchema)
async def update_order_status(order_service: OrderServiceDep, order_id: UUID, data: UpdateOrderStatusSchema) -> OrderResponseSchema:

    return await order_service.update_status(order_id, data)


@admin_router.patch("/{order_id}/assign-courier", response_model=OrderResponseSchema)
async def assign_courier(order_service: OrderServiceDep, order_id: UUID, data: AssignCourierSchema) -> OrderResponseSchema:

    return await order_service.courier_assignment(order_id, data)
