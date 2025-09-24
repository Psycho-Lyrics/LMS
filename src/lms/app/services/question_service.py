from typing import List, Optional, Union

from lms.app.core.enums import QuestionType, QuestionMediaType
from lms.app.core.utils import save_file
from lms.app.repositories.question_option_repo import OptionRepo
from lms.app.repositories.test_repo import TestRepo
from lms.app.schemas.question_options_schema import CreateOptionSchema
from lms.app.schemas.question_schema import CreateQuestionSchema, SingleCorrectAnswer, \
    MultipleCorrectAnswer, OrderCorrectAnswer, MatchingCorrectAnswer, OpenCorrectAnswer, QuestionSchema, \
    QuestionMediaSchema
from src.lms.app.repositories.question_repo import QuestionRepo
from src.lms.app.core.utils import get_static_path, is_valid_uuid
from fastapi import File, HTTPException


class QuestionService:
    def __init__(self,
                 question_repo: QuestionRepo,
                 test_repo: TestRepo,
                 option_repo: OptionRepo):
        self.question_repo = question_repo
        self.test_repo = test_repo
        self.option_repo = option_repo

    async def get_question(self, question_id):
        question = await self.question_repo.get_by_id(question_id, ["options"])

        media = QuestionMediaSchema(
            type=question.media_type,
            info=question.media_url
        )
        response = QuestionSchema(
            id=question.id,
            title=question.title,
            question_type=question.question_type,
            media=media,
            score=question.score,
            question_options=[op for op in question.options],
            answer_data=question.answer_data
        )

        return response

    async def add_question_to_test(self, test_id, question_data: CreateQuestionSchema):
        test = await self.test_repo.get_by_id(test_id)

        if not test:
            raise HTTPException(404, "Тест не найден по указанному uuid")

        if question_data.media:
            # --- Работа с медиа файлами ---
            if question_data.media.type.value == "formula":
                if question_data.media.info != "":
                    question_data.formula = question_data.media.info
                else:
                    raise HTTPException(400, "Для медиа файла типа formula, была предоставлена пустая строка")
            else:
                question_data.media_url = str(question_data.media.info)

        # --- Сохранение вариантов ответов для вопроса ---

        question = await self.question_repo.add_question_to_test(test, question_data)

        options = await self.add_options_to_question(question.id, question_data.question_options)

        # --- Сохранение правильных вариантов ответов для вопроса ---

        correct_answer = await self.add_correct_answer(question.id, question_data.answer_data)

        response = QuestionSchema(
            id=question.id,
            title=question.title,
            question_type=question.question_type,
            media=question_data.media,
            score=question_data.score,
            question_options=options,
            answer_data=correct_answer
        )

        return response

    async def add_options_to_question(self, question_id, options: List[CreateOptionSchema]):
        question = await self.question_repo.get_by_id(question_id)

        if not question:
            raise HTTPException(404, "Вопрос не найден по указанному uuid")

        mapped_options = [CreateOptionSchema.model_dump(o) for o in options]

        error_message, model = await self.option_repo.add_options_to_question(question, mapped_options)

        if not model and error_message:
            raise HTTPException(400, error_message)

        return options

    async def add_correct_answer(self,
                                 question_id,
                                 correct_answer: Union [
        SingleCorrectAnswer,
        MultipleCorrectAnswer,
        OrderCorrectAnswer,
        MatchingCorrectAnswer,
        OpenCorrectAnswer
    ]
):

        question = await self.question_repo.get_by_id(question_id)

        if not question:
            raise HTTPException(404, "Вопрос не найден по указанному uuid")

        if correct_answer.type != question.question_type.value:
            raise HTTPException(400, "Тип правильных ответов не совпадает с типом вопроса")

        update = {
            "answer_data": correct_answer.model_dump()
        }

        await self.question_repo.update(question, update)

        return correct_answer.model_dump()

