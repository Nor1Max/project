from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Order, OrderItem


class OrderRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def create(self, data: dict) -> Order:

        order = Order(**data)

        self.session.add(order)
        await self.session.commit()
        await self.session.refresh(order)

        return order


    async def create_items(self, items: list[dict]) -> list[OrderItem]:

        order_items = []

        for item in items:
            order_item = OrderItem(**item)
            self.session.add(order_item)
            order_items.append(order_item)

        await self.session.commit()

        return order_items


    async def get_all_by_user(self, user_id: UUID) -> list[Order]:

        stmt = select(Order).where(Order.user_id == user_id)
        result = await self.session.execute(stmt)

        return result.scalars().all()

    async def get_by_id(self, order_id: UUID) -> Order | None:

        stmt = (
            select(Order)
            .where(Order.id == order_id)
            .options(selectinload(Order.order_items))
            .execution_options(populate_existing=True)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()


    async def get_all(self) -> list[Order]:

        stmt = select(Order)
        result = await self.session.execute(stmt)

        return result.scalars().all()


    async def save(self, order: Order) -> Order:

        await self.session.commit()
        await self.session.refresh(order)

        return order


    async def update_status(self, order: Order, status: str) -> Order:
        
        order.status = status

        await self.session.commit()
        await self.session.refresh(order)

        return order
