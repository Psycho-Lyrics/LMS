from fastapi import APIRouter, status
from ..schemas.course_schema import CreateCourseSchema, CourseSchema, CourseSchemaById
from ..di.annotated import CourseServiceAnnotation
from typing import List

course_router = APIRouter(
    prefix="/courses"
)

@course_router.post("/", response_model=CourseSchema, status_code=status.HTTP_201_CREATED)
async def create_course(
        course_data: CreateCourseSchema,
        course_service: CourseServiceAnnotation
):
    return await course_service.add_new_course(course_data)

@course_router.get("/", response_model=List[CourseSchema], status_code=status.HTTP_200_OK)
async def get_courses(course_service: CourseServiceAnnotation):
    return await course_service.get_all()

@course_router.get("/{course_id}", response_model=CourseSchemaById, status_code=status.HTTP_200_OK)
async def get_course_by(course_id, course_service: CourseServiceAnnotation):
    return await course_service.get_by_id(course_id)