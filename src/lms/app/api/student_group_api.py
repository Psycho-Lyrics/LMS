from fastapi import APIRouter
from starlette.status import HTTP_201_CREATED
from src.lms.app.di.annotated import StudentGroupServiceAnnotation
from src.lms.app.schemas.student_group_schema import CreateStudentGroupSchema, StudentGroupSchema
from typing import List

student_group_router = APIRouter(prefix="/student-group", tags=["student_group"])

@student_group_router.post("/", response_model=StudentGroupSchema, status_code=HTTP_201_CREATED)
async def create_student_group(student_group_service: StudentGroupServiceAnnotation,
                               create_student_group_schema: CreateStudentGroupSchema):
    return await student_group_service.add_student_group(create_student_group_schema)

@student_group_router.post("/all", response_model=List[CreateStudentGroupSchema], status_code=HTTP_201_CREATED)
async def create_student_group_all(student_group_service: StudentGroupServiceAnnotation,
                               create_student_group_schema: List[CreateStudentGroupSchema]):
    return await student_group_service.add_student_group_all(create_student_group_schema)

