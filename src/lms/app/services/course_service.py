import logging

from src.lms.app.repositories.teacher_profile_repo import TeacherProfileRepo

from fastapi import HTTPException
from fastapi import UploadFile

from src.lms.app.core.utils import save_file, get_static_path
from src.lms.app.schemas.course_schema import InputCreateCourseSchema, CourseSchema, CourseSchemaById
from src.lms.app.repositories.course_repo import CourseRepo

logger = logging.getLogger("lms")


class CourseService:
    def __init__(self, course_repo: CourseRepo, teacher_profile_repo: TeacherProfileRepo):
        self.course_repo = course_repo
        self.teacher_profile_repo = teacher_profile_repo

    async def add_new_course(self, file: UploadFile, course_data: InputCreateCourseSchema):
        # --- Проверка существования преподавателя ---
        if not await self.teacher_profile_repo.get_by_id(course_data.teacher_profile_id):
            raise HTTPException(404, "Преподаватель не найден по указанному uuid")

        # --- Формирование маршрутов и сохранение изображение курсов ---
        course_images_dir = get_static_path() / "courses" / "images"
        current_course_image_path = await save_file([file] , course_images_dir)
        course_data.image_path = current_course_image_path[0]

        # --- Создание нового курса и формирование ответа сервиса ---
        new_course = await self.course_repo.add_instance(course_data.model_dump())
        return CourseSchema.model_validate(new_course)

    async def delete_course(self, uuid: str):
        if not await self.course_repo.get_by_id(uuid):
            raise HTTPException(404, "Курса с указанным UUID не существует")

        return await self.course_repo.delete_by_id(uuid)

    async def get_all(self):
        courses = await self.course_repo.get_all()
        return [CourseSchema.model_validate(c) for c in courses]

    async def get_by_id(self, course_id):
        course = await self.course_repo.get_by_id(course_id, relationships=["modules.module_sections"])
        return CourseSchemaById.model_validate(course)

    async def get_image(self, course_id):
        course = await self.course_repo.get_by_id(course_id)
        if course is None:
            HTTPException(404, f"Курса с ID: {course_id} не существует")
        return course.image_path
