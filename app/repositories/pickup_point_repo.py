from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import PickupPoint


class PickupRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def get_all(self) -> list[PickupPoint]:
        
        stmt = select(PickupPoint)
        result = await self.session.execute(stmt)
        
        return result.scalars().all()


    async def get_by_id(self, pickup_id: UUID) -> PickupPoint | None:
        
        return await self.session.get(PickupPoint, pickup_id)


    async def get_by_city(self, city_id: UUID) -> list[PickupPoint]:
        
        stmt = (
            select(PickupPoint)
            .where(PickupPoint.city_id == city_id)
        )
        result = await self.session.execute(stmt)
        
        return result.scalars().all()


    async def get_by_active(self, is_active: bool) -> list[PickupPoint]:
        
        stmt = (
            select(PickupPoint)
            .where(PickupPoint.is_active == is_active)
        )
        result = await self.session.execute(stmt)
        
        return result.scalars().all()


    async def get_by_address(self, address: str) -> PickupPoint | None:
        
        stmt = (
            select(PickupPoint)
            .where(PickupPoint.address == address)
        )
        result = await self.session.execute(stmt)
        
        return result.scalar_one_or_none()


    async def create(self, data: dict) -> PickupPoint:
        
        pickup = PickupPoint(**data)

        self.session.add(pickup)
        await self.session.commit()
        await self.session.refresh(pickup)

        return pickup


    async def save(self, pickup: PickupPoint) -> PickupPoint:

        await self.session.commit()
        await self.session.refresh(pickup)

        return pickup


    async def delete(self, pickup: PickupPoint) -> None:

        await self.session.delete(pickup)
        await self.session.commit()
