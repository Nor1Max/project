from uuid import UUID

from app.core import AlreadyExistsError, NotFoundError
from app.models import PickupPoint
from app.repositories import PickupRepository
from app.schemas import PickupCreateSchema, PickupUpdateSchema


class PickupService:
    def __init__(self, pickup_repo: PickupRepository):
        self.pickup_repo = pickup_repo


    async def get_all(self) -> list[PickupPoint]:

        return await self.pickup_repo.get_all()


    async def get_pickup_by_active(self, is_active: bool = True) -> list[PickupPoint]:

        return await self.pickup_repo.get_by_active(is_active)


    async def get_pickup_by_city(self, city_id: UUID) -> list[PickupPoint]:

        return await self.pickup_repo.get_by_city(city_id)


    async def create_pickup(self, data: PickupCreateSchema) -> PickupPoint:

        pickup = await self.pickup_repo.get_by_address(data.address)

        if pickup is not None:
            raise AlreadyExistsError("Pickup")

        pickup_data = data.model_dump()

        return await self.pickup_repo.create(pickup_data)


    async def update_pickup(self, pickup_id: UUID, data: PickupUpdateSchema) -> PickupPoint:

        pickup = await self.pickup_repo.get_by_id(pickup_id)

        if pickup is None:
            raise NotFoundError("Pickup")

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(pickup, key, value)

        return await self.pickup_repo.save(pickup)


    async def delete_pickup(self, pickup_id: UUID) -> None:

        pickup = await self.pickup_repo.get_by_id(pickup_id)

        if pickup is None:
            raise NotFoundError("Pickup")

        await self.pickup_repo.delete(pickup)
