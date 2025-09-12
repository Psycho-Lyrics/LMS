from typing import Literal, List, Union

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

class BaseCorrectAnswer(BaseModel):
    type: str

class SingleCorrectAnswer(BaseCorrectAnswer):
    type: Literal["single"] = QuestionType.SINGLE
    correct_answer: str

class MultipleCorrectAnswer(BaseCorrectAnswer):
    type: Literal["multiple"] = QuestionType.MULTIPLE
    correct_answer: List[str]

# Этот класс в котором представляются правильные ответы для вопросов, которые нужно расположить в правильном порядке
class OrderCorrectAnswer(BaseCorrectAnswer):
    type: Literal["order"] = QuestionType.MATCHING
    correct_answer: List[str] # Порядок важен

CorrectAnswerModel = Union[SingleCorrectAnswer, MultipleCorrectAnswer, OrderCorrectAnswer]

class CorrectAnswerSchema(BaseModel):
    answer_data: CorrectAnswerModel


