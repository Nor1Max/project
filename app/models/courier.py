from uuid import UUID

from sqlalchemy import BigInteger, ForeignKey, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core import BaseUUID, created_at, updated_at


class Courier(BaseUUID):
    __tablename__ = "couriers"

    first_name: Mapped[str]
    last_name: Mapped[str]
    patronymic: Mapped[str | None]
    age: Mapped[int]
    phone: Mapped[int] = mapped_column(BigInteger, unique=True)
    city_id: Mapped[UUID] = mapped_column(ForeignKey("cities.id"))
    is_active: Mapped[bool] = mapped_column(default=True, server_default=text("true"))
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    orders: Mapped[list["Order"]] = relationship(back_populates="courier")
    city: Mapped["City"] = relationship(back_populates="couriers", lazy="selectin")
