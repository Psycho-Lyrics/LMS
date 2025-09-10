from src.lms.app.schemas.course_schema import CreateCourseSchema
from src.lms.app.repositories.course_repo import CourseRepo

class CourseService:
    def __init__(self, course_repo: CourseRepo):
        self.course_repo = course_repo

    async def add_new_course(self, course_data: CreateCourseSchema):
        new_course = await self.course_repo.add_instance(course_data.model_dump())
        return CreateCourseSchema.model_validate(new_course)
