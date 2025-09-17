from typing import Union, List
import logging
from collections import defaultdict

from uuid import UUID

from fastapi import APIRouter, status, Request, HTTPException

from src.lms.app.schemas.test_schema import TestSchema
from src.lms.app.schemas.section_schema import CreateSectionSchema, SectionSchema, ModuleSectionContentData
from src.lms.app.di.annotated import ModuleSectionServiceAnnotation
# from src.lms.app.core.enums import ModelSectionContentType


logger = logging.getLogger("lms")

module_section_router = APIRouter(
    prefix="/sections",
    tags=["module sections"]
)

@module_section_router.post("/modules/{module_id}", response_model=Union[SectionSchema, TestSchema], status_code=status.HTTP_201_CREATED)
async def add_module_section(
        module_id: UUID,
        module_data: CreateSectionSchema,
        model_section_service: ModuleSectionServiceAnnotation
):
    logger.info(module_data)
    return await model_section_service.add_new_module_section(module_id, module_data)

@module_section_router.put("/{module_section_id}/content", status_code=status.HTTP_200_OK)
async def add_module_section_content(
        module_section_id: UUID,
        content_data: List[ModuleSectionContentData],
        model_section_service: ModuleSectionServiceAnnotation
):
    return await model_section_service.add_module_section_content(module_section_id, content_data)


@module_section_router.post("/update/{module_section_id}")
async def insert_content_model_section(
        module_section_id: UUID,
        module_section_service: ModuleSectionServiceAnnotation,
        request: Request
):
    # --- Инициализация и извлечение данных запроса ---
    form_data = await request.form()

    for item in form_data.multi_items():
        if item[0] in ("files", "hint"):
            raise HTTPException(status_code=501, detail=f"Функционал {item[0]} на этой версии не реализован")

    # --- Работа сервиса ---
    await module_section_service.update_module_section(module_section_id, form_data.multi_items())

    # --- Ответ сервера ---
    return {"message": "Нормалёк"}

@module_section_router.delete("/{module_section_id}", status_code=status.HTTP_200_OK)
async def delete_module_section(
        module_section_id: UUID,
        module_section_service: ModuleSectionServiceAnnotation
):
    return await module_section_service.delete_module_section(module_section_id)
