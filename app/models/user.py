from uuid import UUID

from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core import BaseUUID, created_at, updated_at


class User(BaseUUID):
    __tablename__ = "users"

    first_name: Mapped[str]
    last_name: Mapped[str]
    patronymic: Mapped[str | None]
    age: Mapped[int | None]
    email: Mapped[str] = mapped_column(unique=True)
    phone: Mapped[int | None] = mapped_column(BigInteger, unique=True)
    city_id: Mapped[UUID | None] = mapped_column(ForeignKey("cities.id"))
    address: Mapped[str | None]
    password: Mapped[str]
    is_admin: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    refresh_tokens: Mapped[list["RefreshToken"]] = relationship(back_populates="user")
    carts: Mapped[list["Cart"]] = relationship(back_populates="user")
    orders: Mapped[list["Order"]] = relationship(back_populates="user")
    city: Mapped["City | None"] = relationship(back_populates="users", lazy='selectin')