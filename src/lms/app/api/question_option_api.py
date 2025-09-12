from fastapi import APIRouter, status, HTTPException

from src.lms.app.schemas.question_options_schema import CreateOptionSchema
from src.lms.app.di.annotated import OptionServiceAnnotation
from src.lms.app.core.utils import is_valid_uuid

option_router = APIRouter(prefix="/option", tags=["option"])

@option_router.post("/question/{question_id}", status_code=status.HTTP_201_CREATED)
async def add_option_to_question(question_id, create_option: CreateOptionSchema, option_service: OptionServiceAnnotation):
    if not is_valid_uuid(question_id):
        raise HTTPException(400, "Передан неверный uuid формат")

    return await option_service.add_option_to_question(question_id, create_option)