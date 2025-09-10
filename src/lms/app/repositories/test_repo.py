from sqlalchemy.exc import SQLAlchemyError

from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models import Test
from sqlalchemy.ext.asyncio import AsyncSession


class TestRepo(BaseRepo):
    def __init__(self, session: AsyncSession):
        super().__init__(Test, session)

    async def add_test(self, module, data):
        test = self.model(**data)

        test.modules = module

        self.session.add(test)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e
        return test