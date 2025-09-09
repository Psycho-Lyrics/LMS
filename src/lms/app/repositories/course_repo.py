from sqlalchemy.exc import SQLAlchemyError

from .base_repo import BaseRepo
from ..models import Course

class CourseRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(Course, session)

    async def add_module(self, course, data):
        module = self.model(**data)

        module.course = course

        self.session.add(module)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return course