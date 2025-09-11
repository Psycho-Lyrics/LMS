import aiofiles
import logging

from pathlib import Path

from typing import List

from fastapi import APIRouter, status, Form, File, UploadFile
from fastapi.responses import FileResponse

from src.lms.app.schemas.course_schema import CreateCourseSchema, CourseSchema, CourseSchemaById
from src.lms.app.di.annotated import CourseServiceAnnotation
from src.lms.app.core.utils import get_static_path



logger = logging.getLogger("lms")

course_router = APIRouter(
    prefix="/courses"
)

@course_router.post("/", response_model=CourseSchema, status_code=status.HTTP_201_CREATED)
async def create_course(
        course_service: CourseServiceAnnotation,

        name: str = Form(...),
        description: str = Form(...),
        image_path: str = "#",
        teacher_profile_id: str = Form(...),

        image: UploadFile = File(...)
):
    # --- Валидация входных данных ---
    course_data = CreateCourseSchema(
        name=name,
        description=description,
        image_path=image_path,
        teacher_profile_id=teacher_profile_id
    )

    # --- Запись входного файла в директорию ОС ---
    current_image_path = get_static_path() / "courses" / "images" / image.filename
    async with aiofiles.open(current_image_path, "wb") as f:
        content = await image.read()
        await f.write(content)

    # --- Сохранение данных о новом курсе ---
    course_data.image_path = str(current_image_path)
    course = await course_service.add_new_course(course_data)

    # --- Ответ сервера ---
    return course

@course_router.get("/image/{course_id}", status_code=status.HTTP_200_OK)
async def get_image(
        course_service: CourseServiceAnnotation,
        course_id: str,
):
    course_image_path = await course_service.get_image(course_id)
    filename = Path(course_image_path).name
    return FileResponse(course_image_path, media_type="image/jpeg", filename=filename)


@course_router.get("/", response_model=List[CourseSchema], status_code=status.HTTP_200_OK)
async def get_courses(course_service: CourseServiceAnnotation):
    return await course_service.get_all()

@course_router.get("/{course_id}", response_model=CourseSchemaById, status_code=status.HTTP_200_OK)
async def get_course_by(course_id, course_service: CourseServiceAnnotation):
    return await course_service.get_by_id(course_id)