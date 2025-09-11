from fastapi import APIRouter, status
from ..schemas.section_schema import CreateSectionSchema
from ..di.annotated import ModuleSectionServiceAnnotation


module_section_router = APIRouter(
    prefix="/sections"
)

@module_section_router.post("/modules/{module_id}", status_code=status.HTTP_200_OK)
async def add_module_section(
        module_id,
        module_data: CreateSectionSchema,
        model_section_service: ModuleSectionServiceAnnotation):

    return await model_section_service.add_new_module_section(module_id, module_data)


@module_section_router.delete("/{module_section_id}", status_code=status.HTTP_200_OK)
async def delete_module_section(
        module_section_id,
        module_section_service: ModuleSectionServiceAnnotation
):
    return await module_section_service.delete_module_section(module_section_id)
