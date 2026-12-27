from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import City


class CityRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def get_all(self) -> list[City]:
        
        stmt = select(City)
        result = await self.session.execute(stmt)
        
        return result.scalars().all()

    async def get_by_id(self, city_id: UUID) -> City | None:
        
        return await self.session.get(City, city_id)


    async def get_by_title(self, title: str) -> City | None:
        
        stmt = (
            select(City)
            .where(City.title == title)
        )
        result = await self.session.execute(stmt)
        
        return result.scalar_one_or_none()


    async def create(self, title: str) -> City:
        
        city = City(title=title)
        
        self.session.add(city)
        await self.session.commit()
        await self.session.refresh(city)
        
        return city


    async def save(self, city: City) -> City:
        
        await self.session.commit()
        await self.session.refresh(city)
        
        return city


    async def delete(self, city: City) -> None:
        
        await self.session.delete(city)
        await self.session.commit()