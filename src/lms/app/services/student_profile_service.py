from typing import List

from lms.app.repositories.student_profile_repo import StudentProfileRepo
from src.lms.app.schemas.student_profile_schema import AddStudentSchema, StudentProfileSchema

class StudentProfileService:
    def __init__(self, student_profile_repo: StudentProfileRepo):
        self.student_profile_repo = student_profile_repo

    async def add_student_profile(self, student_profile: AddStudentSchema):
        new_student_profile = await self.student_profile_repo.add_instance(student_profile.model_dump())

        return StudentProfileSchema.model_validate(new_student_profile)

    async def add_student_profiles(self, student_profiles: List[AddStudentSchema]):
        validate_student_profiles = [sp.model_dump() for sp in student_profiles]

        new_student_profiles = await self.student_profile_repo.add_all(validate_student_profiles)

        return [StudentProfileSchema.model_validate(nsp) for nsp in new_student_profiles]

    async def get_all(self):
        return await self.student_profile_repo.get_all()

    async def get_all_students_paginated(self, page, size):
        return await self.student_profile_repo.get_all_paginated(page, size)
