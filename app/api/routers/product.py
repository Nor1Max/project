from fastapi import APIRouter, Depends
from uuid import UUID

from app.api.dependencies import ProductServiceDep, require_admin
from app.schemas import CreateProductSchema, UpdateProductSchema, ProductResponseSchema


# ─── Public ────────────────────────────────────────────────

public_router = APIRouter(tags=["Product"])


@public_router.get("/all", response_model=list[ProductResponseSchema])
async def get_product_all(product_service: ProductServiceDep) -> list[ProductResponseSchema]:
    
    return await product_service.get_product_all()


@public_router.get("/by-title/{title}", response_model=ProductResponseSchema)
async def get_product_by_title(product_service: ProductServiceDep, title: str) -> ProductResponseSchema:
    
    return await product_service.get_product_by_title(title)


@public_router.get("/{product_id}", response_model=ProductResponseSchema)
async def get_product_by_id(product_service: ProductServiceDep, product_id: UUID) -> ProductResponseSchema:
    
    return await product_service.get_product_by_id(product_id)


# ─── Admin ─────────────────────────────────────────────────

admin_router = APIRouter(tags=["Admin Product"], dependencies=[Depends(require_admin)])


@admin_router.post("/create", response_model=ProductResponseSchema)
async def create_product(product_service: ProductServiceDep, data: CreateProductSchema) -> ProductResponseSchema:
    
    return await product_service.create_product(data)


@admin_router.patch("/{product_id}", response_model=ProductResponseSchema)
async def update_product(product_service: ProductServiceDep, product_id: UUID, data: UpdateProductSchema) -> ProductResponseSchema:
    
    return await product_service.update_product(product_id, data)


@admin_router.delete("/{product_id}")
async def delete_product(product_service: ProductServiceDep, product_id: UUID) -> None:
    
    await product_service.delete_product(product_id)
    