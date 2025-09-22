import logging

from uuid import UUID

from pathlib import Path

from typing import List

from fastapi import APIRouter, status, Form, File, UploadFile
from fastapi.responses import FileResponse

from src.lms.app.schemas.common_schema import ResponseMessage
from src.lms.app.schemas.course_schema import InputCreateCourseSchema, CourseSchema, CourseSchemaById, UpdateCourseSchema
from src.lms.app.di.annotated import CourseServiceAnnotation
from src.lms.app.core.utils import get_static_path


logger = logging.getLogger("lms")

course_router = APIRouter(
    prefix="/courses",
    tags=["courses"]
)

@course_router.post("/", response_model=CourseSchema, status_code=status.HTTP_201_CREATED)
async def create_course(
        course_service: CourseServiceAnnotation,

        name: str = Form(...),
        description: str = Form(...),
        teacher_profile_id: UUID = Form(...),

        image: UploadFile = File(...)
):
    # --- Валидация входных данных ---
    course_data = InputCreateCourseSchema(
        name=name,
        description=description,
        image_path="#",
        teacher_profile_id=teacher_profile_id
    )
    # --- Формирование данных и самого курса ---
    course = await course_service.add_new_course(image, course_data)

    # --- Ответ сервера ---
    return course


@course_router.delete("/delete/{course_id}")
async def delete_course(
        course_service: CourseServiceAnnotation,
        course_id: UUID,
):
    await course_service.delete_course(course_id)


@course_router.get("/image/{course_id}", status_code=status.HTTP_200_OK)
async def get_image(
        course_service: CourseServiceAnnotation,
        course_id: UUID,
):
    course_image_path = await course_service.get_image(course_id)
    filename = Path(course_image_path).name
    return FileResponse(course_image_path, media_type="image/jpeg", content_disposition_type="inline", filename=filename)


@course_router.get("/", response_model=List[CourseSchema], status_code=status.HTTP_200_OK)
async def get_courses(course_service: CourseServiceAnnotation):
    return await course_service.get_all()

@course_router.get("/{course_id}", response_model=CourseSchemaById, status_code=status.HTTP_200_OK)
async def get_course_by(course_id, course_service: CourseServiceAnnotation):
    return await course_service.get_by_id(course_id)

@course_router.put("/{course_id}", response_model=CourseSchema, status_code=status.HTTP_200_OK)
async def update_course_by_id(
    course_service: CourseServiceAnnotation,
    course_id: UUID,
    name: str | None = Form(None),
    description: str | None = Form(None),
    image: UploadFile | None = File(None)
):
    course_data = UpdateCourseSchema(
        name=name,
        description=description,
        image=image,
        image_path=None
    )

    if image:
        image_path = get_static_path() / "courses" / "images"
        course_data.image_path = str(image_path)

    return await course_service.update_course_by_id(course_id, image, course_data)

@course_router.post("/students", response_model=ResponseMessage, status_code=status.HTTP_200_OK)
async def add_students(
        course_service: CourseServiceAnnotation,
        student_groups_ids: List[UUID] | None,
        course_id: UUID,
        add_student: bool = False
):

    if add_student:
        return await course_service.add_student(course_id, student_groups_ids)

    return await course_service.add_student_groups(course_id, student_groups_ids)