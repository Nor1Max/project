from uuid import UUID

from app.core import AlreadyExistsError, NotFoundError
from app.models import Courier
from app.repositories import CourierRepository
from app.schemas import CourierCreateSchema, CourierUpdateSchema


class CourierService:
    def __init__(self, courier_repo: CourierRepository):
        self.courier_repo = courier_repo


    async def get_all(self) -> list[Courier]:

        return await self.courier_repo.get_all()


    async def create_courier(self, data: CourierCreateSchema) -> Courier:

        courier = await self.courier_repo.get_by_phone(data.phone)

        if courier is not None:
            raise AlreadyExistsError("Courier")

        courier_data = data.model_dump()

        return await self.courier_repo.create(courier_data)


    async def get_courier_by_city(self, city_id: UUID) -> list[Courier]:

        return await self.courier_repo.get_by_city(city_id)


    async def get_courier_by_phone(self, phone: int) -> Courier:

        courier = await self.courier_repo.get_by_phone(phone)

        if courier is None:
            raise NotFoundError("Courier")

        return courier


    async def update_courier(self, courier_id: UUID, data: CourierUpdateSchema) -> Courier:

        courier = await self.courier_repo.get_by_id(courier_id)

        if courier is None:
            raise NotFoundError("Courier")

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(courier, key, value)

        return await self.courier_repo.save(courier)


    async def delete_courier(self, courier_id: UUID) -> None:

        courier = await self.courier_repo.get_by_id(courier_id)

        if courier is None:
            raise NotFoundError("Courier")

        await self.courier_repo.delete(courier)
