import logging

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

logger = logging.getLogger("lms")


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

        return new_instance
