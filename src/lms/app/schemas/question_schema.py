from typing import Literal, List, Union

from pydantic import BaseModel, Field, ConfigDict
from src.lms.app.core.enums import QuestionType, QuestionMediaType
from src.lms.app.schemas.question_options_schema import CreateOptionSchema
from uuid import UUID




class QuestionMediaSchema(BaseModel):
    type: QuestionMediaType
    info: str
    model_config = ConfigDict(from_attributes=True, extra='ignore')

class BaseCorrectAnswer(BaseModel):
    type: str

class MatchingAnswer(BaseModel):
    left_option: str
    right_option: str

class SingleCorrectAnswer(BaseCorrectAnswer):
    type: Literal["single"] = QuestionType.SINGLE
    correct_answer: str

class MultipleCorrectAnswer(BaseCorrectAnswer):
    type: Literal["multiple"] = QuestionType.MULTIPLE
    correct_answer: List[str]

# Этот класс в котором представляются правильные ответы для вопросов, которые нужно расположить в правильном порядке
class OrderCorrectAnswer(BaseCorrectAnswer):
    type: Literal["order"] = QuestionType.ORDER
    correct_answer: List[str] # Порядок важен

class MatchingCorrectAnswer(BaseCorrectAnswer):
    type: Literal["matching"] = QuestionType.MATCHING
    correct_answer: List[MatchingAnswer]

class OpenCorrectAnswer(BaseCorrectAnswer):
    type: Literal["open"] = QuestionType.OPEN
    correct_answer: str

CorrectAnswerModel = Union[
    SingleCorrectAnswer,
    MultipleCorrectAnswer,
    OrderCorrectAnswer,
    MatchingCorrectAnswer,
    OpenCorrectAnswer
]

class CorrectAnswerSchema(BaseModel):
    answer_data: CorrectAnswerModel

class CreateQuestionSchema(BaseModel):
    title: str = Field(max_length=255)
    question_type: QuestionType
    media:  QuestionMediaSchema
    media_url: str | None
    formula: str | None
    score: int
    question_options: List[CreateOptionSchema]
    answer_data: CorrectAnswerSchema

    test_id: UUID

    model_config = ConfigDict(from_attributes=True, extra='ignore')

class QuestionSchema(BaseModel):
    title: str = Field(max_length=255)
    question_type: QuestionType
    media_url: str | None
    formula: str | None
    score: int

    model_config = ConfigDict(from_attributes=True, extra='ignore')

