from uuid import UUID
from app.repositories import ProductRepository, CacheRepository
from app.schemas import CreateProductSchema, UpdateProductSchema, ProductResponseSchema
from app.core import AlreadyExistsError, NotFoundError
from app.models import Product


class ProductService:
    def __init__(self, product_repo: ProductRepository, cache_repo: CacheRepository):
        self.product_repo = product_repo
        self.cache_repo = cache_repo
        self.cache_key = "cache:products"


    async def get_product_all(self) -> list[Product]:
        
        cached_products = await self.cache_repo.get(self.cache_key)
        
        if cached_products is not None:
            return cached_products
        
        products_orm = await self.product_repo.get_all()
        
        products_for_cache = [ProductResponseSchema.model_validate(p).model_dump(mode="json") for p in products_orm]
        
        await self.cache_repo.set(self.cache_key, products_for_cache)
        
        return products_orm
    
    
    async def get_product_by_title(self, title: str):
        
        product = await self.product_repo.get_by_title(title)
        
        if product is None:
            raise NotFoundError('Product')
        
        return product
        

    async def create_product(self, data: CreateProductSchema) -> Product:
        
        await self.cache_repo.delete(self.cache_key)

        product = await self.product_repo.get_by_title(data.title)

        if product is not None:
            raise AlreadyExistsError("Product")

        product_data = data.model_dump()

        return await self.product_repo.create(product_data)

    async def get_product_by_id(self, product_id: UUID) -> Product:

        product = await self.product_repo.get_by_id(product_id)

        if product is None:
            raise NotFoundError("Product")

        return product


    async def update_product(self, product_id: UUID, data: UpdateProductSchema) -> Product:
        
        await self.cache_repo.delete(self.cache_key)

        product = await self.product_repo.get_by_id(product_id)

        if product is None:
            raise NotFoundError("Product")

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(product, key, value)

        return await self.product_repo.save(product)


    async def delete_product(self, product_id: UUID) -> None:
        
        await self.cache_repo.delete(self.cache_key)

        product = await self.product_repo.get_by_id(product_id)

        if product is None:
            raise NotFoundError("Product")

        await self.product_repo.delete(product)
