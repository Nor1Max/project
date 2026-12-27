from typing import Annotated
from fastapi import Depends
from app.core import redis_url

from app.repositories import (
    UserRepository,
    RefreshTokenRepository,
    ProductRepository,
    CartRepository,
    PickupRepository,
    CourierRepository,
    CityRepository,
    OrderRepository,
    CacheRepository
)

from .session import SessionDep


def get_user_repo(session: SessionDep) -> UserRepository:
    return UserRepository(session)

UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repo)]


def get_refresh_repo(session: SessionDep) -> RefreshTokenRepository:
    return RefreshTokenRepository(session)

RefreshTokenRepositoryDep = Annotated[RefreshTokenRepository, Depends(get_refresh_repo)]


def get_product_repo(session: SessionDep) -> ProductRepository:
    return ProductRepository(session)

ProductRepositoryDep = Annotated[ProductRepository, Depends(get_product_repo)]


def get_cart_repo(session: SessionDep) -> CartRepository:
    return CartRepository(session)

CartRepositoryDep = Annotated[CartRepository, Depends(get_cart_repo)]


def get_pickup_repo(session: SessionDep) -> PickupRepository:
    return PickupRepository(session)

PickupRepositoryDep = Annotated[PickupRepository, Depends(get_pickup_repo)]


def get_courier_repo(session: SessionDep) -> CourierRepository:
    return CourierRepository(session)

CourierRepositoryDep = Annotated[CourierRepository, Depends(get_courier_repo)]


def get_city_repo(session: SessionDep) -> CityRepository:
    return CityRepository(session)

CityRepositoryDep = Annotated[CityRepository, Depends(get_city_repo)]


def get_order_repo(session: SessionDep) -> OrderRepository:
    return OrderRepository(session)

OrderRepositoryDep = Annotated[OrderRepository, Depends(get_order_repo)]


def get_cache_repo() -> CacheRepository:
    return CacheRepository(redis_url)

CasheRepositoryDep = Annotated[CacheRepository, Depends(get_cache_repo)]