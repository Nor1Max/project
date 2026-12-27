from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core import BaseUUID


class City(BaseUUID):
    __tablename__ = "cities"

    title: Mapped[str] = mapped_column(unique=True)

    users: Mapped[list["User"]] = relationship(back_populates="city", lazy="selectin")
    pickup_points: Mapped[list["PickupPoint"]] = relationship(back_populates="city", lazy="selectin")
    couriers: Mapped[list["Courier"]] = relationship(back_populates="city", lazy="selectin")
