from typing import Literal, List, Union, Optional
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from src.lms.app.core.enums import QuestionType, QuestionMediaType
from src.lms.app.schemas.question_options_schema import CreateOptionSchema, OptionsSchema

class QuestionMediaSchema(BaseModel):
    type: Optional[QuestionMediaType] = None
    info: Optional[str] = None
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

# Этот класс представляет правильные ответы для вопросов, которые нужно расположить в правильном порядке
class OrderCorrectAnswer(BaseCorrectAnswer):
    type: Literal["order"] = QuestionType.ORDER
    correct_answer: List[str] # Порядок важен

class MatchingCorrectAnswer(BaseCorrectAnswer):
    type: Literal["matching"] = QuestionType.MATCHING
    correct_answer: List[MatchingAnswer]

class OpenCorrectAnswer(BaseCorrectAnswer):
    type: Literal["open"] = QuestionType.OPEN
    correct_answer: str

class CreateQuestionSchema(BaseModel):
    title: str = Field(max_length=255)
    question_type: QuestionType
    media:  Optional[QuestionMediaSchema] = {}
    media_url: Optional[str] = None
    formula: Optional[str] = None
    score: int
    question_options: Optional[List[CreateOptionSchema]] = []
    answer_data: Optional[Union [
        SingleCorrectAnswer,
        MultipleCorrectAnswer,
        OrderCorrectAnswer,
        MatchingCorrectAnswer,
        OpenCorrectAnswer
    ]] = None

    model_config = ConfigDict(from_attributes=True, extra='ignore')

class QuestionSchema(BaseModel):
    id: UUID
    title: str = Field(max_length=255)
    question_type: QuestionType
    media:  Optional[QuestionMediaSchema] = {}
    score: int
    question_options: Optional[List[OptionsSchema]] = []

    # None был поставлен для того, чтобы нормально отрабатывал стерилизатор, при answer_data = None
    # Потому что на момент тестирования в БД присутствовали записи с answer_data = None
    answer_data: Optional[Union [
        SingleCorrectAnswer,
        MultipleCorrectAnswer,
        OrderCorrectAnswer,
        MatchingCorrectAnswer,
        OpenCorrectAnswer,
        None
    ]] = None

    model_config = ConfigDict(from_attributes=True, extra='ignore')

