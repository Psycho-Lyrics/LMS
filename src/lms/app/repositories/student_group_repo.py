from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import insert, select
from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models.association_tables.student_group_association import student_group_association
from src.lms.app.models import StudentGroup

class StudentGroupRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(StudentGroup, session)

    async def add_student(self, student_group, student_profile):
        stmt = insert(student_group_association).values(
            student_group_id = student_group.id,
            student_id = student_profile.id
        )

        await self.session.execute(stmt)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e
        return student_profile


    async def student_in_group(self, student_group, student_profile):
        stmt = select(student_group_association).filter_by(
            student_group_id = student_group.id,
            student_id=student_profile.id
        )

        result = await self.session.execute(stmt)
        record = result.scalar_one_or_none()

        return record is not None