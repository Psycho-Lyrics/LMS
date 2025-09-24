from typing import List

from fastapi import APIRouter
from starlette.status import HTTP_201_CREATED, HTTP_200_OK
from src.lms.app.schemas.student_profile_schema import StudentProfileSchema, AddStudentSchema
from src.lms.app.di.annotated import StudentProfileAnnotation

student_profile_router= APIRouter(
    prefix="/student-profile",
    tags=["Student Profiles"]
)

@student_profile_router.post("/", response_model=StudentProfileSchema, status_code=HTTP_201_CREATED)
async def add_student_profile(
    student_profile_service: StudentProfileAnnotation,
    student_profile: AddStudentSchema
):
    return await student_profile_service.add_student_profile(student_profile)

@student_profile_router.post("/all", response_model = List[StudentProfileSchema], status_code=HTTP_201_CREATED)
async def add_student_profiles(
        student_profile_service: StudentProfileAnnotation,
        student_profile: List[AddStudentSchema]
):
    return await student_profile_service.add_student_profiles(student_profile)

@student_profile_router.get("/", response_model= List[StudentProfileSchema], status_code=HTTP_200_OK)
async def get_student_profiles(
        student_profile_service: StudentProfileAnnotation
):
    return await student_profile_service.get_all()


@student_profile_router.get("/paginated", status_code=HTTP_200_OK)
async def get_student_profiles(
        student_profile_service: StudentProfileAnnotation,
        page: int = 1,
        size: int = 10
):
    return await student_profile_service.get_all_students_paginated(page, size)
