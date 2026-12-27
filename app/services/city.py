from uuid import UUID

from sqlalchemy.exc import IntegrityError

from app.core import AlreadyExistsError, NotFoundError
from app.models import City
from app.repositories import CityRepository
from app.schemas import CityOperationSchema


class CityService:
    def __init__(self, city_repo: CityRepository):
        self.city_repo = city_repo


    async def get_all(self) -> list[City]:
        
        return await self.city_repo.get_all()


    async def create(self, data: CityOperationSchema) -> City:
        
        city = await self.city_repo.get_by_title(data.title)

        if city is not None:
            raise AlreadyExistsError("City")

        return await self.city_repo.create(data.title)


    async def update(self, city_id: UUID, data: CityOperationSchema) -> City:
        
        city = await self.city_repo.get_by_id(city_id)

        if city is None:
            raise NotFoundError("City")

        city.title = data.title

        try:
            return await self.city_repo.save(city)
        except IntegrityError:
            raise AlreadyExistsError("City")


    async def delete(self, city_id: UUID) -> None:
        
        city = await self.city_repo.get_by_id(city_id)

        if city is None:
            raise NotFoundError("City")

        await self.city_repo.delete(city)