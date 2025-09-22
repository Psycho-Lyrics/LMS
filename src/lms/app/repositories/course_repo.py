import logging

from sqlalchemy import insert, select
from sqlalchemy.exc import SQLAlchemyError

from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models.association_tables.student_group_course_association import student_group_course_association
from src.lms.app.models.association_tables.student_course_association import student_course_association
from src.lms.app.models.courses.course import Course


loggger = logging.getLogger("lms")


class CourseRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(Course, session)

    async def add_student_group_to_course(self, course, student_group):
        stmt = insert(student_group_course_association).values(
            student_group_id = student_group.id,
            course_id = course.id
        )

        await self.session.execute(stmt)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e
        return True

    async def get_student_group(self, course, student_group):
        stmt = select(student_group_course_association).filter_by(
            student_group_id=student_group.id,
            course_id = course.id
        )

        record = await self.session.execute(stmt)

        result = record.scalar_one_or_none()

        return result

    async def get_student(self, course, student):
        stmt = select(student_course_association).filter_by(
            student_id=student.id,
            course_id = course.id
        )

        record = await self.session.execute(stmt)

        result = record.scalar_one_or_none()

        return result

    async def add_student_to_course(self, course, student):
        stmt = insert(student_course_association).values(
            student_id=student.id,
            course_id=course.id
        )

        await self.session.execute(stmt)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e
        return True