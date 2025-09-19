from fastapi import HTTPException

from lms.app.repositories.student_profile_repo import StudentProfileRepo
from lms.app.schemas.student_group_schema import CreateStudentGroupSchema, StudentGroupSchema
from src.lms.app.repositories.student_group_repo import StudentGroupRepo
from src.lms.app.schemas.student_profile_schema import AddStudentSchema
from src.lms.app.core.utils import is_valid_uuid
from typing import List

class StudentGroupService:
    def __init__(self,
                 student_group_repo: StudentGroupRepo,
                 student_profile_repo: StudentProfileRepo):
        self.student_group_repo = student_group_repo
        self.student_profile_repo = student_profile_repo


    """Метод для создания группы"""
    async def add_student_group(self, create_student_group: CreateStudentGroupSchema):
        student_group = await self.student_group_repo.add_instance(create_student_group.model_dump())
        return StudentGroupSchema.model_validate(student_group)

    """Метод для создания списка групп студентов"""
    async def add_student_group_all(self, create_student_group_all: List[CreateStudentGroupSchema]):
        student_group_dumps = [g.model_dump() for g in create_student_group_all]

        student_groups = await self.student_group_repo.add_all(student_group_dumps)

        return student_groups

    """Метод для добавления конкретного студента в выбранную группу"""
    async def add_student_to_group(self, student_group_id, add_student: AddStudentSchema):
        if not is_valid_uuid(student_group_id):
            raise HTTPException(400, "Передан неверный формат uuid")

        student_profile = await self.student_profile_repo.get_by_id(add_student.id)
        student_group = await self.student_group_repo.get_by_id(student_group_id)

        if not is_valid_uuid(student_group_id):
            raise HTTPException(400, "Передан неверный формат uuid")

        if not student_profile:
            raise HTTPException(404, "Профиль студента не найден")

        if not student_group:
            raise HTTPException(404, "Группа студентов не найдена")

        student_profile = await self.student_group_repo.add_student(student_group, add_student)

        return student_profile

    """ Метод для добавления списка студентов в выбранную группу"""
    async def add_students_to_group(self, student_group_id, add_students: List[AddStudentSchema]):
        if not is_valid_uuid(student_group_id):
            raise HTTPException(400, "Передан неверный формат uuid")

        student_group = await self.student_group_repo.get_by_id(student_group_id)

        if not student_group:
            raise HTTPException(404, "Группа студентов не найдена")

        response = []

        for student in add_students:
            student_profile = await self.student_profile_repo.get_by_id(student.id)

            if not student_profile:
                raise HTTPException(404, "Профиль студента не найден")

            if await self.student_group_repo.student_in_group(student_group, student_profile):
                raise HTTPException(400, f"Студент с uuid {student_profile.id} уже состоит в выбранной группе")

            student_profile = await self.student_group_repo.add_student(student_group, student_profile)

            response.append(student_profile)

        return response

    """Метод для отображения списка групп студентов"""
    async def get_all(self):
        student_groups = await self.student_group_repo.get_all()
        return [StudentGroupSchema.model_validate(c) for c in student_groups]