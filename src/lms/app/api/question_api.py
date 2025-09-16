import json

from uuid import UUID

from fastapi import APIRouter, Form, UploadFile, File, HTTPException
from pydantic import ValidationError
from starlette.status import HTTP_201_CREATED, HTTP_400_BAD_REQUEST
from src.lms.app.core.enums import QuestionType
from src.lms.app.schemas.question_schema import QuestionMediaSchema

from src.lms.app.schemas.question_schema import CreateQuestionSchema, CorrectAnswerSchema, QuestionSchema
from src.lms.app.di.annotated import QuestionServiceAnnotation

question_route = APIRouter(prefix="/questions", tags=["questions"])

@question_route.post("/test/{test_id}", response_model=QuestionSchema, status_code=HTTP_201_CREATED)
async def add_question_to_test(
        test_id: UUID,
        question_service: QuestionServiceAnnotation,

        title: str = Form(...),
        question_type: str = Form(...),
        media: str = Form(...),
        score: str = Form(...),
        answer_data: str = Form(...),
        question_options: str = Form(...),
        media_file: UploadFile | None = File(None)
):
    # --- Парсинг JSON-строк в Python-объекты ---
    try:
        media_data = json.loads(media)
        answer_data_json = json.loads(answer_data)
        question_options_json = json.loads(question_options)
    except json.JSONDecodeError as e:
        raise HTTPException(
            status_code=HTTP_400_BAD_REQUEST,
            detail=f"Ошибка парсинга JSON: {e}"
        )

    # --- Создание вложенных Pydantic-схем ---
    try:
        validated_media = QuestionMediaSchema(**media_data)
        validated_answer_data = CorrectAnswerSchema(**answer_data_json)
    except ValidationError as e:
        raise HTTPException(
            status_code=HTTP_400_BAD_REQUEST,
            detail=f"Ошибка валидации данных: {e}"
        )

    # --- Преобразование question_type в Enum ---
    try:
        validated_question_type = QuestionType[question_type.upper()]
    except KeyError:
        raise HTTPException(
            status_code=HTTP_400_BAD_REQUEST,
            detail=f"Неверный тип вопроса. Доступные типы: {[q.value for q in QuestionType]}"
        )

    # --- Создание главной схемы CreateQuestionSchema ---
    question_data = CreateQuestionSchema(
        title=title,
        question_type=validated_question_type,
        media=validated_media,
        question_options=question_options_json,
        answer_data=validated_answer_data,
        score=int(score),
        test_id=test_id,
        media_url=None,
        formula=None
    )

    return await question_service.add_question_to_test(question_data, media_file)