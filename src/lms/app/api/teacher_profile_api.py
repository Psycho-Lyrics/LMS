import logging

from uuid import UUID

from fastapi import APIRouter, status

from src.lms.app.di.annotated import TeacherProfileAnnotation

logger = logging.getLogger("lms")

teacher_profile_router = APIRouter(
    prefix="/teacher-profile",
    tags=["Teacher Profiles"]
)

@teacher_profile_router.post(path="/add", status_code=status.HTTP_201_CREATED)
async def add_teacher_profile(
        teacher_profile_service: TeacherProfileAnnotation,
):
    return await teacher_profile_service.create_teacher_profile()

@teacher_profile_router.delete(path="/delete/{teacher_profile_id}", status_code=status.HTTP_200_OK)
async def delete_teacher_profile(
        teacher_profile_id: UUID,
        teacher_profile_service: TeacherProfileAnnotation,
):
    return await teacher_profile_service.delete_teacher_profile(teacher_profile_id)