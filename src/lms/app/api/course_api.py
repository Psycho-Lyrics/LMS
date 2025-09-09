from fastapi import APIRouter, status
from ..schemas.course_schema import CreateCourseSchema
from ..di.annotated import CourseServiceAnnotation

course_router = APIRouter(
    prefix="/courses"
)

@course_router.post("/", response_model=CreateCourseSchema, status_code=status.HTTP_201_CREATED)
async def create_course(
        course_data: CreateCourseSchema,
        course_service: CourseServiceAnnotation
):
    return await course_service.add_new_course(course_data)

