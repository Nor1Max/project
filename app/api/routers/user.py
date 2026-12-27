from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import UserIdDep, UserServiceDep, require_admin
from app.schemas import AdminResponseSchema, UpdateUserSchema, UserResponseSchema


# ─── Public ────────────────────────────────────────────────

public_router = APIRouter(tags=["User"])


@public_router.get("/me", response_model=UserResponseSchema)
async def get_me(user_id: UserIdDep, user_service: UserServiceDep) -> UserResponseSchema:

    return await user_service.get_user_by_id(user_id)


@public_router.patch("/me", response_model=UserResponseSchema)
async def update_me(user_id: UserIdDep, user_service: UserServiceDep, data: UpdateUserSchema) -> UserResponseSchema:

    return await user_service.update_user(user_id, data)


@public_router.delete("/me", status_code=204)
async def delete_me(user_id: UserIdDep, user_service: UserServiceDep) -> None:

    await user_service.delete_user(user_id)


# ─── Admin ─────────────────────────────────────────────────

admin_router = APIRouter(tags=["Admin User"], dependencies=[Depends(require_admin)])


@admin_router.get("/all", response_model=list[AdminResponseSchema])
async def get_users_all(user_service: UserServiceDep) -> list[AdminResponseSchema]:

    return await user_service.get_user_all()


@admin_router.get("/{user_id}", response_model=AdminResponseSchema)
async def get_user_by_id(user_service: UserServiceDep, user_id: UUID) -> AdminResponseSchema:

    return await user_service.get_user_by_id(user_id)


@admin_router.patch("/{user_id}", response_model=AdminResponseSchema)
async def update_user_admin(user_service: UserServiceDep, user_id: UUID, data: UpdateUserSchema) -> AdminResponseSchema:

    return await user_service.update_user(user_id, data)


@admin_router.delete("/{user_id}")
async def delete_user(user_service: UserServiceDep, user_id: UUID) -> None:

    await user_service.delete_user(user_id)
