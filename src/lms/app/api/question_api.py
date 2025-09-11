import json

from fastapi import APIRouter, Form, UploadFile, File, HTTPException
from starlette.status import HTTP_201_CREATED

from lms.app.core.utils import is_valid_uuid
from src.lms.app.core.enums import QuestionType, QuestionMediaType
from src.lms.app.schemas.question_schema import QuestionMediaSchema
from uuid import UUID

from src.lms.app.schemas.question_schema import CreateQuestionSchema
from src.lms.app.di.annotated import QuestionServiceAnnotation

question_route = APIRouter(prefix="/questions")

@question_route.post("/test/{test_id}", status_code=HTTP_201_CREATED)
async def add_question_to_test(test_id,
                               question_service: QuestionServiceAnnotation,
                               title: str = Form(...),
                               question_type: str = Form(...),
                               media: str = Form(...),
                               score: str = Form(...),
                               media_file: UploadFile | None= File(None)
):
    if not is_valid_uuid(test_id):
        raise HTTPException(400, "Неверный формат uuid")

    question_data = CreateQuestionSchema (
        title=title,
        question_type=QuestionType[question_type],
        media=QuestionMediaSchema(**json.loads(media)),
        score=int(score),
        test_id=test_id,
        media_url=None,
        formula=None
    )

    return await question_service.add_question_to_test(question_data, media_file)