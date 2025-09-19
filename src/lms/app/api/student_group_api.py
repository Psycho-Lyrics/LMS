from fastapi import APIRouter
from starlette.status import HTTP_201_CREATED, HTTP_200_OK
from src.lms.app.di.annotated import StudentGroupServiceAnnotation
from src.lms.app.schemas.student_group_schema import CreateStudentGroupSchema, StudentGroupSchema
from src.lms.app.schemas.student_profile_schema import StudentProfileSchema, AddStudentSchema
from typing import List

student_group_router = APIRouter(prefix="/student-group", tags=["student groups"])

@student_group_router.post("/", response_model=StudentGroupSchema, status_code=HTTP_201_CREATED)
async def create_student_group(student_group_service: StudentGroupServiceAnnotation,
                               create_student_group_schema: CreateStudentGroupSchema):
    return await student_group_service.add_student_group(create_student_group_schema)

@student_group_router.post("/all", response_model=List[CreateStudentGroupSchema], status_code=HTTP_201_CREATED)
async def create_student_group_all(student_group_service: StudentGroupServiceAnnotation,
                               create_student_group_schema: List[CreateStudentGroupSchema]):
    return await student_group_service.add_student_group_all(create_student_group_schema)

@student_group_router.post("/{student_group_id}/student", response_model=StudentProfileSchema, status_code=HTTP_200_OK)
async def add_student_to_group(student_group_service: StudentGroupServiceAnnotation,
                               add_student_schema: AddStudentSchema,
                               student_group_id):
    return await student_group_service.add_student_to_group(student_group_id, add_student_schema)

@student_group_router.post("/{student_group_id}/students", response_model=List[StudentProfileSchema], status_code=HTTP_200_OK)
async def add_students_to_group(student_group_service: StudentGroupServiceAnnotation,
                               add_students_schema: List[AddStudentSchema],
                               student_group_id):
    return await student_group_service.add_students_to_group(student_group_id, add_students_schema)

@student_group_router.get("/", response_model=List[StudentGroupSchema], status_code=HTTP_200_OK)
async def get_student_groups(student_group_service: StudentGroupServiceAnnotation):
    return await student_group_service.get_all()