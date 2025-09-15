import logging

from uuid import UUID

from fastapi import APIRouter, status
from src.lms.app.schemas.test_schema import CreateTestSchema
from src.lms.app.di.annotated import TestServiceAnnotation

test_router = APIRouter(
    prefix="/tests",
    tags=["tests"]
)

@test_router.post("/modules/{module_id}", status_code=status.HTTP_201_CREATED)
async def create_test(
        module_id: UUID,
        course_data: CreateTestSchema,
        test_service: TestServiceAnnotation):

    return await test_service.add_test_to_module(module_id, course_data)

