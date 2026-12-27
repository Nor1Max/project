from decimal import Decimal
from uuid import UUID

from app.core import (
    AddressRequiredError,
    CourierNotActiveError,
    InvalidStatusTransitionError,
    InvalidTokenError,
    NotFoundError,
    PickupPointNotActiveError,
    InvalidCourierAssignmentError
)
from app.models import Order, OrderStatus
from app.repositories import (
    CartRepository,
    CourierRepository,
    OrderRepository,
    PickupRepository,
    ProductRepository,
    UserRepository,
)
from app.schemas import (
    AssignCourierSchema,
    CourierCheckoutSchema,
    PickupCheckoutSchema,
    UpdateOrderStatusSchema,
)


class OrderService:
    ALLOWED_TRANSITIONS = {
        OrderStatus.PENDING: {OrderStatus.SHIPPED, OrderStatus.CANCELLED},
        OrderStatus.SHIPPED: {OrderStatus.DELIVERED, OrderStatus.CANCELLED},
        OrderStatus.DELIVERED: {OrderStatus.RECEIVED},
        OrderStatus.RECEIVED: set(),
        OrderStatus.CANCELLED: set(),
    }

    def __init__(
        self,
        order_repo: OrderRepository,
        cart_repo: CartRepository,
        product_repo: ProductRepository,
        pickup_repo: PickupRepository,
        user_repo: UserRepository,
        courier_repo: CourierRepository,
    ):
        self.order_repo = order_repo
        self.cart_repo = cart_repo
        self.product_repo = product_repo
        self.pickup_repo = pickup_repo
        self.user_repo = user_repo
        self.courier_repo = courier_repo


    async def _checkout_common(self, user_id: UUID, extra_fields: dict) -> Order:
        
        cart = await self.cart_repo.get_user_cart(user_id)

        if len(cart) == 0:
            raise NotFoundError("Cart")

        items_data = []
        total = Decimal(0)

        for cart_item in cart:
            product = await self.product_repo.get_by_id(cart_item.product_id)

            if product is None:
                raise NotFoundError("Product")

            items_data.append(
                {
                    "product_id": cart_item.product_id,
                    "product_title": product.title,
                    "quantity": cart_item.quantity,
                    "price_at_purchase": product.price,
                }
            )

            total += product.price * cart_item.quantity

        order_data = {"user_id": user_id, "total_price": total, **extra_fields}

        order = await self.order_repo.create(order_data)

        for item in items_data:
            item["order_id"] = order.id

        await self.order_repo.create_items(items_data)
        await self.cart_repo.clear(user_id)

        return await self.order_repo.get_by_id(order.id)


    async def checkout_pickup(self, user_id: UUID, data: PickupCheckoutSchema) -> Order:
        
        pickup = await self.pickup_repo.get_by_id(data.pickup_point_id)

        if pickup is None:
            raise NotFoundError("Pickup")

        if not pickup.is_active:
            raise PickupPointNotActiveError()

        extra_fields = {"is_pickup": True, "pickup_point_id": data.pickup_point_id}

        return await self._checkout_common(user_id, extra_fields)


    async def checkout_courier(self, user_id: UUID, data: CourierCheckoutSchema) -> Order:
        
        user = await self.user_repo.get_by_id(user_id)

        if user is None:
            raise InvalidTokenError()

        if not data.delivery_address:
            raise AddressRequiredError()

        extra_fields = {
            "is_pickup": False,
            "delivery_address": data.delivery_address,
        }

        return await self._checkout_common(user_id, extra_fields)


    async def get_orders_all(self) -> list[Order]:
        
        return await self.order_repo.get_all()


    async def get_orders_by_user(self, user_id: UUID) -> list[Order]:
        
        return await self.order_repo.get_all_by_user(user_id)


    async def get_order_by_id(self, order_id: UUID, user_id: UUID) -> Order:
        order = await self.order_repo.get_by_id(order_id)

        if order is None or order.user_id != user_id:
            raise NotFoundError("Order")

        return order


    async def get_order_by_id_admin(self, order_id: UUID) -> Order:
        order = await self.order_repo.get_by_id(order_id)

        if order is None:
            raise NotFoundError("Order")

        return order


    async def courier_assignment(self, order_id: UUID, data: AssignCourierSchema) -> Order:
        
        courier = await self.courier_repo.get_by_id(data.courier_id)

        if courier is None:
            raise NotFoundError("Courier")

        if not courier.is_active:
            raise CourierNotActiveError()

        order = await self.order_repo.get_by_id(order_id)

        if order is None:
            raise NotFoundError("Order")
        
        if order.is_pickup:
            raise InvalidCourierAssignmentError()

        order.courier_id = data.courier_id

        return await self.order_repo.save(order)


    async def update_status(self, order_id: UUID, data: UpdateOrderStatusSchema) -> Order:
        
        order = await self.order_repo.get_by_id(order_id)

        if order is None:
            raise NotFoundError("Order")

        if data.status == order.status:
            return order

        if data.status not in self.ALLOWED_TRANSITIONS[order.status]:
            raise InvalidStatusTransitionError(order.status, data.status)

        order.status = data.status

        return await self.order_repo.save(order)
    

    async def cancel_order(self, order_id: UUID, user_id: UUID) -> Order:
        
        order = await self.get_order_by_id(order_id, user_id)

        if OrderStatus.CANCELLED not in self.ALLOWED_TRANSITIONS[order.status]:
            raise InvalidStatusTransitionError(order.status, OrderStatus.CANCELLED)

        order.status = OrderStatus.CANCELLED

        return await self.order_repo.save(order)