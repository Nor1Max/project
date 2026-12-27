from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Courier


class CourierRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def get_all(self) -> list[Courier]:
        stmt = select(Courier)
        result = await self.session.execute(stmt)
        
        return result.scalars().all()


    async def get_by_id(self, courier_id: UUID) -> Courier | None:
        
        return await self.session.get(Courier, courier_id)


    async def get_by_phone(self, phone: int) -> Courier | None:
        
        stmt = ( 
            select(Courier)
            .where(Courier.phone == phone) 
               
        )
        result = await self.session.execute(stmt)
        
        return result.scalar_one_or_none()


    async def get_by_city(self, city_id: UUID) -> list[Courier]:
        
        stmt = (
            select(Courier)
            .where(Courier.city_id == city_id)
        )
        result = await self.session.execute(stmt)
        
        return result.scalars().all()


    async def create(self, data: dict) -> Courier:
        
        courier = Courier(**data)

        self.session.add(courier)
        await self.session.commit()
        await self.session.refresh(courier)

        return courier


    async def save(self, courier: Courier) -> Courier:

        await self.session.commit()
        await self.session.refresh(courier)

        return courier


    async def delete(self, courier: Courier) -> None:

        await self.session.delete(courier)
        await self.session.commit()
