import logging

from uuid import UUID

from fastapi import APIRouter, status

from src.lms.app.schemas.question_options_schema import CreateOptionSchema
from src.lms.app.di.annotated import OptionServiceAnnotation


option_router = APIRouter(prefix="/option", tags=["options"])

@option_router.post("/question/{question_id}", status_code=status.HTTP_201_CREATED)
async def add_option_to_question(
        question_id: UUID,
        create_option: CreateOptionSchema,
        option_service: OptionServiceAnnotation):

    return await option_service.add_option_to_question(question_id, create_option)