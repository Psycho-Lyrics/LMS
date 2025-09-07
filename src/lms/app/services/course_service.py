from ..schemas.course_schema import CreateCourseSchema
from .. repositories.course_repo import CourseRepo

class CourseService:
    def __init__(self, course_repo: CourseRepo):
        self.course_repo = course_repo

    async def add_new_course(self, create_course_schema: CreateCourseSchema):
        new_course = await self.course_repo.add_instance(create_course_schema.model_dump())
        return CreateCourseSchema.model_validate(new_course)