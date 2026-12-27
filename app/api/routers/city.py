from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import CityServiceDep, require_admin
from app.schemas import CityOperationSchema, CityResponseSchema


# ─── Public ────────────────────────────────────────────────

public_router = APIRouter(tags=["City"])


@public_router.get("/all", response_model=list[CityResponseSchema])
async def get_city_all(city_service: CityServiceDep) -> list[CityResponseSchema]:

    return await city_service.get_all()


# ─── Admin ─────────────────────────────────────────────────

admin_router = APIRouter(tags=["Admin City"], dependencies=[Depends(require_admin)])


@admin_router.post("/create", response_model=CityResponseSchema)
async def create_city(city_service: CityServiceDep, data: CityOperationSchema) -> CityResponseSchema:

    return await city_service.create(data)


@admin_router.patch("/{city_id}", response_model=CityResponseSchema)
async def update_city(city_service: CityServiceDep, city_id: UUID, data: CityOperationSchema) -> CityResponseSchema:

    return await city_service.update(city_id, data)


@admin_router.delete("/{city_id}", status_code=204)
async def delete_city(city_service: CityServiceDep, city_id: UUID) -> None:

    await city_service.delete(city_id)
