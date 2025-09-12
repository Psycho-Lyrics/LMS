from lms.app.schemas.student_group_schema import CreateStudentGroupSchema, StudentGroupSchema
from src.lms.app.repositories.student_group_repo import StudentGroupRepo
from typing import List

class StudentGroupService:
    def __init__(self, student_group_repo: StudentGroupRepo):
        self.student_group_repo = student_group_repo

    async def add_student_group(self, create_student_group: CreateStudentGroupSchema):
        student_group = await self.student_group_repo.add_instance(create_student_group.model_dump())
        return StudentGroupSchema.model_validate(student_group)

    async def add_student_group_all(self, create_student_group_all: List[CreateStudentGroupSchema]):
        student_group_dumps = [g.model_dump() for g in create_student_group_all]

        student_groups = await self.student_group_repo.add_all(student_group_dumps)

        return student_groups