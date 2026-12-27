from decimal import Decimal
from enum import Enum as PyEnum
from uuid import UUID

from sqlalchemy import Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core import BaseUUID, created_at, updated_at


class OrderStatus(str, PyEnum):
    PENDING = "Создан"
    SHIPPED = "Отправлен"
    DELIVERED = "Доставлен"
    RECEIVED = "Получен"
    CANCELLED = "Отменён"


class Order(BaseUUID):
    __tablename__ = "orders"

    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"))
    total_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    is_pickup: Mapped[bool] = mapped_column(default=True)
    pickup_point_id: Mapped[UUID | None] = mapped_column(ForeignKey("pickup_points.id", ondelete="RESTRICT"))
    delivery_address: Mapped[str | None]
    courier_id: Mapped[UUID | None] = mapped_column(ForeignKey("couriers.id", ondelete="SET NULL"))
    status: Mapped[OrderStatus] = mapped_column(Enum(OrderStatus, name="order_status"), default=OrderStatus.PENDING)
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    user: Mapped["User"] = relationship(back_populates="orders", lazy="selectin")
    order_items: Mapped[list["OrderItem"]] = relationship(
        back_populates="order",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    pickup_point: Mapped["PickupPoint"] = relationship(back_populates="orders", lazy="selectin")
    courier: Mapped["Courier"] = relationship(back_populates="orders", lazy="selectin")
