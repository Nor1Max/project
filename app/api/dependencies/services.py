from typing import Annotated
from fastapi import Depends

from app.services import (
    AuthService,
    UserService,
    ProductService,
    CartService,
    PickupService,
    CourierService,
    CityService,
    OrderService,
)

from .repositories import (
    UserRepositoryDep,
    RefreshTokenRepositoryDep,
    ProductRepositoryDep,
    CartRepositoryDep,
    PickupRepositoryDep,
    CourierRepositoryDep,
    CityRepositoryDep,
    OrderRepositoryDep,
    CasheRepositoryDep
)


def get_auth_service(user_repo: UserRepositoryDep, refresh_repo: RefreshTokenRepositoryDep) -> AuthService:
    return AuthService(user_repo, refresh_repo)

AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


def get_user_service(user_repo: UserRepositoryDep) -> UserService:
    return UserService(user_repo)

UserServiceDep = Annotated[UserService, Depends(get_user_service)]


def get_product_service(product_repo: ProductRepositoryDep, cache_repo: CasheRepositoryDep) -> ProductService:
    return ProductService(product_repo, cache_repo)

ProductServiceDep = Annotated[ProductService, Depends(get_product_service)]


def get_cart_service(cart_repo: CartRepositoryDep, product_repo: ProductRepositoryDep) -> CartService:
    return CartService(cart_repo, product_repo)

CartServiceDep = Annotated[CartService, Depends(get_cart_service)]


def get_pickup_service(pickup_repo: PickupRepositoryDep) -> PickupService:
    return PickupService(pickup_repo)

PickupServiceDep = Annotated[PickupService, Depends(get_pickup_service)]


def get_courier_service(courier_repo: CourierRepositoryDep) -> CourierService:
    return CourierService(courier_repo)

CourierServiceDep = Annotated[CourierService, Depends(get_courier_service)]


def get_city_service(city_repo: CityRepositoryDep) -> CityService:
    return CityService(city_repo)

CityServiceDep = Annotated[CityService, Depends(get_city_service)]


def get_order_service(
    order_repo: OrderRepositoryDep,
    cart_repo: CartRepositoryDep,
    product_repo: ProductRepositoryDep,
    pickup_repo: PickupRepositoryDep,
    user_repo: UserRepositoryDep,
    courier_repo: CourierRepositoryDep,
) -> OrderService:
    return OrderService(
        order_repo=order_repo,
        cart_repo=cart_repo,
        product_repo=product_repo,
        pickup_repo=pickup_repo,
        user_repo=user_repo,
        courier_repo=courier_repo,
    )

OrderServiceDep = Annotated[OrderService, Depends(get_order_service)]