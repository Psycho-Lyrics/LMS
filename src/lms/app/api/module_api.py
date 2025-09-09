from fastapi import APIRouter, status
from ..schemas.module_schema import CreateModuleSchema
from ..di.annotated import ModuleServiceAnnotation

module_router = APIRouter(
    prefix="/modules"
)

@module_router.post("/{course_id}", status_code=status.HTTP_200_OK)
async def add_module(
        course_id,
        module_data: CreateModuleSchema,
        module_service: ModuleServiceAnnotation):

    return await module_service.add_new_module(course_id, module_data)

