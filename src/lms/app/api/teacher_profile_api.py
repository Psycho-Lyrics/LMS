import logging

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