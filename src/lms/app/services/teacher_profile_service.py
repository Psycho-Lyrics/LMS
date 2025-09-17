from http.client import HTTPException
from uuid import UUID

from src.lms.app.repositories.teacher_profile_repo import TeacherProfileRepo

from src.lms.app.schemas.teacher_profile_schema import OutputTeacherProfileModel

class TeacherProfileService:
    def __init__(self, teacher_profile_repo: TeacherProfileRepo):
        self.teacher_profile_repo = teacher_profile_repo

    async def create_teacher_profile(self, profile_data: dict = dict()):
        teacher_profile = await self.teacher_profile_repo.add_instance(profile_data)
        return OutputTeacherProfileModel.model_validate(teacher_profile)

    async def delete_teacher_profile(self, profile_id: UUID):
        teacher_profile = await self.teacher_profile_repo.get_by_id(profile_id)
        if not teacher_profile:
            raise HTTPException(404, f"Профиля с ID: {profile_id} не существует.")

        await self.teacher_profile_repo.delete_by_id(profile_id)
        return {"message": "deleted"}