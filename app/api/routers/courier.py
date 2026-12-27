from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import CourierServiceDep, require_admin
from app.schemas import CourierCreateSchema, CourierResponseSchema, CourierUpdateSchema


# ─── Public ────────────────────────────────────────────────

public_router = APIRouter(tags=["Courier"])


@public_router.get("/all", response_model=list[CourierResponseSchema])
async def get_courier_all(courier_service: CourierServiceDep) -> list[CourierResponseSchema]:

    return await courier_service.get_all()


@public_router.get("/city/{city_id}", response_model=list[CourierResponseSchema])
async def get_courier_by_city(courier_service: CourierServiceDep, city_id: UUID) -> list[CourierResponseSchema]:

    return await courier_service.get_courier_by_city(city_id)


@public_router.get("/phone/{phone}", response_model=CourierResponseSchema)
async def get_courier_by_phone(courier_service: CourierServiceDep, phone: int) -> CourierResponseSchema:

    return await courier_service.get_courier_by_phone(phone)


# ─── Admin ─────────────────────────────────────────────────

admin_router = APIRouter(tags=["Admin Courier"], dependencies=[Depends(require_admin)])


@admin_router.post("/create", response_model=CourierResponseSchema)
async def create_courier(courier_service: CourierServiceDep, data: CourierCreateSchema) -> CourierResponseSchema:

    return await courier_service.create_courier(data)


@admin_router.patch("/{courier_id}", response_model=CourierResponseSchema)
async def update_courier(courier_service: CourierServiceDep, courier_id: UUID, data: CourierUpdateSchema) -> CourierResponseSchema:

    return await courier_service.update_courier(courier_id, data)


@admin_router.delete("/{courier_id}")
async def delete_courier(courier_service: CourierServiceDep, courier_id: UUID) -> None:

    await courier_service.delete_courier(courier_id)
