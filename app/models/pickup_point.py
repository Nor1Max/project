from datetime import time
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core import BaseUUID


class PickupPoint(BaseUUID):
    __tablename__ = "pickup_points"

    address: Mapped[str] = mapped_column(unique=True)
    city_id: Mapped[UUID] = mapped_column(ForeignKey("cities.id"))
    opens_at: Mapped[time]
    closes_at: Mapped[time]
    is_active: Mapped[bool] = mapped_column(default=True)

    city: Mapped["City"] = relationship(back_populates="pickup_points", lazy="selectin")
    orders: Mapped[list["Order"]] = relationship(back_populates="pickup_point")
