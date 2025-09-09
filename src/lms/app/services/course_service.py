from ..schemas.course_schema import CreateCourseSchema, CourseSchema
from .. repositories.course_repo import CourseRepo

class CourseService:
    def __init__(self, course_repo: CourseRepo):
        self.course_repo = course_repo

    async def add_new_course(self, create_course_schema: CreateCourseSchema):
        new_course = await self.course_repo.add_instance(create_course_schema.model_dump())
        return CreateCourseSchema.model_validate(new_course)

    async def get_all(self):
        courses = await self.course_repo.get_all()
        return [CourseSchema.model_validate(c) for c in courses]

    async def get_by_id(self, course_id):
        course = await self.course_repo.get_by_id(course_id)
        return CourseSchema.model_validate(course)