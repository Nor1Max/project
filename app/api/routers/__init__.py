from fastapi import APIRouter

from . import (
    auth,
    user,
    product,
    cart,
    order,
    courier,
    pickup_point,
    city,
)


main_router = APIRouter()

# Auth
main_router.include_router(auth.router, prefix="/auth")

# User
main_router.include_router(user.public_router, prefix="/user")
main_router.include_router(user.admin_router, prefix="/admin/user")

# Product
main_router.include_router(product.public_router, prefix="/product")
main_router.include_router(product.admin_router, prefix="/admin/product")

# Cart
main_router.include_router(cart.public_router, prefix="/cart")
main_router.include_router(cart.admin_router, prefix="/admin/cart")

# Order
main_router.include_router(order.public_router, prefix="/order")
main_router.include_router(order.admin_router, prefix="/admin/order")

# Courier
main_router.include_router(courier.public_router, prefix="/courier")
main_router.include_router(courier.admin_router, prefix="/admin/courier")

# PickupPoint
main_router.include_router(pickup_point.public_router, prefix="/pickup_point")
main_router.include_router(pickup_point.admin_router, prefix="/admin/pickup_point")

# City
main_router.include_router(city.public_router, prefix="/city")
main_router.include_router(city.admin_router, prefix="/admin/city")