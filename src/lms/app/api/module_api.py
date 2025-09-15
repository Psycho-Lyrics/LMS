import logging

from uuid import UUID

from fastapi import APIRouter, status

from src.lms.app.schemas.module_schema import InputCreateModuleSchema, OutputCreateModuleSchema
from src.lms.app.di.annotated import ModuleServiceAnnotation


module_router = APIRouter(
    prefix="/modules",
    tags=["modules"]
)

@module_router.post("/{course_id}", response_model=OutputCreateModuleSchema ,status_code=status.HTTP_201_CREATED)
async def add_module(
        course_id: UUID,
        module_data: InputCreateModuleSchema,
        module_service: ModuleServiceAnnotation):

    return await module_service.add_new_module(course_id, module_data)


@module_router.delete("/{module_id}", status_code=status.HTTP_200_OK)
async def delete_module(
        module_id: UUID,
        module_service: ModuleServiceAnnotation
):
    return await module_service.delete(module_id)


