import logging

from lms.app.repositories.student_group_repo import StudentGroupRepo
from lms.app.repositories.student_profile_repo import StudentProfileRepo
from src.lms.app.schemas.course_schema import UpdateCourseSchema
from src.lms.app.repositories.teacher_profile_repo import TeacherProfileRepo

from fastapi import HTTPException
from fastapi import UploadFile

from src.lms.app.core.utils import save_file, get_static_path, delete_file
from src.lms.app.schemas.course_schema import InputCreateCourseSchema, CourseSchema, CourseSchemaById
from src.lms.app.repositories.course_repo import CourseRepo

logger = logging.getLogger("lms")


class CourseService:
    def __init__(self, course_repo: CourseRepo,
                 teacher_profile_repo: TeacherProfileRepo,
                 student_group_repo: StudentGroupRepo,
                 student_profile_repo: StudentProfileRepo):
        self.course_repo = course_repo
        self.teacher_profile_repo = teacher_profile_repo
        self.student_group_repo = student_group_repo
        self.student_profile_repo = student_profile_repo

    """Добавление нового курса"""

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

    """Удаление курса по его uuid"""

    async def delete_course(self, uuid: str):
        if not await self.course_repo.get_by_id(uuid):
            raise HTTPException(404, "Курса с указанным UUID не существует")

        return await self.course_repo.delete_by_id(uuid)

    """Получения списка всех курсов"""

    async def get_all(self):
        courses = await self.course_repo.get_all()
        return [CourseSchema.model_validate(c) for c in courses]

    """Отображение конкретного курса по его uuid"""

    async def get_by_id(self, course_id):
        course = await self.course_repo.get_by_id(course_id, relationships=["modules.module_sections", "modules.tests"])

        course_data = CourseSchemaById.model_validate(course)

        for m in course_data.modules:
            m.module_sections.extend(m.tests)

        return course_data.model_dump(exclude={'modules': {'__all__': {'tests'}}})

    """Отображение фотографии курса по его uuid"""

    async def get_image(self, course_id):
        course = await self.course_repo.get_by_id(course_id)
        if course is None:
            HTTPException(404, f"Курса с ID: {course_id} не существует")
        return course.image_path

    """Обновление курса по его uuid"""

    async def update_course_by_id(self, course_id, image, course_data: UpdateCourseSchema):
        course = await self.course_repo.get_by_id(course_id)

        if not course:
            raise HTTPException(404, "Курса с указанным UUID не существует")

        course_data.name = course_data.name or course.name
        course_data.description = course_data.description or course.description
        course_data.image_path = course_data.image_path or course.image_path

        temp = None
        if image:
            # Удаление старой фотографии
            await delete_file(course.image_path)
            temp = await save_file([image], course_data.image_path)

        course_data.image_path = temp[0]

        update_data = course_data.model_dump(exclude_unset=True)

        return await self.course_repo.update(course, update_data)


    """Метод для добавления группы студентов к курсу"""
    async def add_student_groups(self, course_id, student_groups_ids):
        course = await self.course_repo.get_by_id(course_id)

        if not course:
            raise HTTPException(404, "Курса с указанным UUID не существует")

        for sg_id in student_groups_ids:
            student_group = await self.student_group_repo.get_by_id(sg_id)

            if not student_group:
                raise HTTPException(404, f"Группа студентов с указанным UUID {student_group.id} не существует")

            student_group_in_course = self.course_repo.get_student_group(course, student_group)

            if student_group_in_course:
                raise HTTPException(400, f"Группа студентов с указанным UUID {student_group.id} уже зарегистрирована на данном курсе")

            await self.course_repo.add_student_group_to_course(course, student_group)

        return {"message": "Группы успешно добавлены на курс"}

    """Метод для добавления студента к курсу"""
    async def add_student(self, course_id, student_ids):
        course = await self.course_repo.get_by_id(course_id)

        if not course:
            raise HTTPException(404, "Курса с указанным UUID не существует")

        for si in student_ids:
            student_profile = await self.student_profile_repo.get_by_id(si)

            if not student_profile:
                raise HTTPException(404, "Студента с указанным UUID не существует")

            if await self.course_repo.get_student(course, student_profile):
                raise HTTPException(400, "Студента с указанным UUID уже состоит на данном курсе")

            await self.course_repo.add_student_to_course(course, student_profile)


        return {"message": "Студенты успешно добавлен на указанный курс"}