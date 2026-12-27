from fastapi import APIRouter, Depends
from uuid import UUID

from app.api.dependencies import CartServiceDep, UserIdDep, require_admin
from app.schemas import CartOperationSchema, CartResponseSchema


public_router = APIRouter(tags=["Cart"])


# ─── Public ────────────────────────────────────────────────

@public_router.get("/user_cart", response_model=list[CartResponseSchema])
async def get_user_cart(cart_service: CartServiceDep, user_id: UserIdDep) -> list[CartResponseSchema]:
    
    return await cart_service.get_user_cart(user_id)


@public_router.post("/increase_product", response_model=CartResponseSchema)
async def increase_product(cart_service: CartServiceDep, user_id: UserIdDep, data: CartOperationSchema) -> CartResponseSchema:
    
    return await cart_service.increase_product(user_id, data)


@public_router.post("/decrease_product", response_model=CartResponseSchema | None)
async def decrease_product(cart_service: CartServiceDep, user_id: UserIdDep, data: CartOperationSchema) -> CartResponseSchema | None:
    
    return await cart_service.decrease_product(user_id, data)


@public_router.delete("/clear", status_code=204)
async def clear_cart(cart_service: CartServiceDep, user_id: UserIdDep) -> None:
    
    await cart_service.clear_cart(user_id)


# ─── Admin ─────────────────────────────────────────────────

admin_router = APIRouter(tags=["Admin Cart"], dependencies=[Depends(require_admin)])


@admin_router.get("/{user_id}", response_model=list[CartResponseSchema])
async def get_user_cart_by_id(cart_service: CartServiceDep, user_id: UUID,) -> list[CartResponseSchema]:
    
    return await cart_service.get_user_cart(user_id)