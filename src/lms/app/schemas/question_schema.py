from pydantic import BaseModel, Field, ConfigDict
from src.lms.app.core.enums import QuestionType, QuestionMediaType
from uuid import UUID

class QuestionMediaSchema(BaseModel):
    type: QuestionMediaType
    info: str
    model_config = ConfigDict(from_attributes=True, extra='ignore')

class CreateQuestionSchema(BaseModel):
    title: str = Field(max_length=255)
    question_type: QuestionType
    media:  QuestionMediaSchema
    media_url: str | None
    formula: str | None
    score: int
    test_id: UUID

    model_config = ConfigDict(from_attributes=True, extra='ignore')


