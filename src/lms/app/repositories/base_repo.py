from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

class BaseRepo:
    def __init__(self, model, session: AsyncSession):
        self.model = model
        self.session = session

    async def add_instance(self, data):
        new_instance = self.model(**data)
        self.session.add(new_instance)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return new_instance

    async def get_all(self):
        query = select(self.model)

        result = await self.session.execute(query)

        records = result.scalars().all()

        return records

    async def get_by_id(self, uuid):
        query = select(self.model).filter_by(id=uuid)

        result = await self.session.execute(query)

        record = result.scalar_one_or_none()

        return record