from uuid import UUID

from fastapi import APIRouter
from starlette.status import HTTP_201_CREATED, HTTP_200_OK

from src.lms.app.schemas.question_schema import CreateQuestionSchema, QuestionSchema
from src.lms.app.di.annotated import QuestionServiceAnnotation

question_route = APIRouter(prefix="/questions", tags=["questions"])

@question_route.post("/test/{test_id}", response_model=QuestionSchema, status_code=HTTP_201_CREATED)
async def add_question_to_test(
        test_id: UUID,
        question_service: QuestionServiceAnnotation,
        question_data: CreateQuestionSchema
):

    return await question_service.add_question_to_test(test_id, question_data)

@question_route.put("/{question_id}", response_model=QuestionSchema, status_code=HTTP_201_CREATED)
async def update_question(
        question_id: UUID,
        question_service: QuestionServiceAnnotation,
        question_data: CreateQuestionSchema
):

    return await question_service.update_question_by_id(question_id, question_data)

@question_route.get("/{question_id}", response_model=QuestionSchema, status_code=HTTP_200_OK)
async def get_question(
        question_id: UUID,
        question_service: QuestionServiceAnnotation
):
    return await question_service.get_question(question_id)