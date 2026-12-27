from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import PickupServiceDep, require_admin
from app.schemas import PickupCreateSchema, PickupResponseSchema, PickupUpdateSchema


# ─── Public ────────────────────────────────────────────────

public_router = APIRouter(tags=["PickupPoint"])


@public_router.get("/all", response_model=list[PickupResponseSchema])
async def get_pickup_all(pickup_service: PickupServiceDep,) -> list[PickupResponseSchema]:

    return await pickup_service.get_all()


@public_router.get("/active", response_model=list[PickupResponseSchema])
async def get_pickup_active(pickup_service: PickupServiceDep) -> list[PickupResponseSchema]:

    return await pickup_service.get_pickup_by_active(True)


@public_router.get("/city/{city_id}", response_model=list[PickupResponseSchema])
async def get_pickup_by_city(pickup_service: PickupServiceDep, city_id: UUID) -> list[PickupResponseSchema]:

    return await pickup_service.get_pickup_by_city(city_id)


# ─── Admin ─────────────────────────────────────────────────

admin_router = APIRouter(tags=["Admin PickupPoint"], dependencies=[Depends(require_admin)])


@admin_router.post("/create", response_model=PickupResponseSchema)
async def create_pickup(pickup_service: PickupServiceDep, data: PickupCreateSchema) -> PickupResponseSchema:

    return await pickup_service.create_pickup(data)


@admin_router.patch("/{pickup_id}", response_model=PickupResponseSchema)
async def update_pickup(pickup_service: PickupServiceDep, pickup_id: UUID, data: PickupUpdateSchema,) -> PickupResponseSchema:

    return await pickup_service.update_pickup(pickup_id, data)


@admin_router.delete("/{pickup_id}", status_code=204)
async def delete_pickup(pickup_service: PickupServiceDep, pickup_id: UUID) -> None:

    await pickup_service.delete_pickup(pickup_id)
