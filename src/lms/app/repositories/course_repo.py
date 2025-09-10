import logging

from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models.courses.course import Course

from sqlalchemy.exc import SQLAlchemyError

loggger = logging.getLogger("lms")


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