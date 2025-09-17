from typing import List, Optional

from lms.app.core.utils import save_file
from lms.app.repositories.question_option_repo import OptionRepo
from lms.app.repositories.test_repo import TestRepo
from lms.app.schemas.question_options_schema import CreateOptionSchema
from lms.app.schemas.question_schema import CreateQuestionSchema, CorrectAnswerSchema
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

    async def add_question_to_test(self, question_data: CreateQuestionSchema, image: File):
        test = await self.test_repo.get_by_id(question_data.test_id)

        if not test:
            raise HTTPException(404, "Тест не найден по указанному uuid")

        # --- Работа с медиа файлами ---

        if question_data.media.type.value == "formula":
            if question_data.media.info != "":
                question_data.formula = question_data.media.info
            else:
                raise HTTPException(400, "Для медиа файла типа formula, была предоставлена пустая строка")
        else:
            current_media_path: str = ""
            if question_data.media.type.value == "video" and image:
                current_media_path = get_static_path() / "courses" / "videos" / image.filename
            elif question_data.media.type.value == "photo" and image:
                current_media_path = get_static_path() / "courses" / "images" / image.filename
            else:
                raise HTTPException(400, "Не был предоставлен файл для вопроса")

            await save_file(image, current_media_path)

            question_data.media_url = str(current_media_path)

        # --- Сохранение вариантов ответов для вопроса ---

        question = await self.question_repo.add_question_to_test(test, question_data)

        await self.add_options_to_question(question.id, question_data.question_options)

        # --- Сохранение правильных вариантов ответов для вопроса ---

        await self.add_correct_answer(question.id, question_data.answer_data)

        return question

    async def add_options_to_question(self, question_id, options: List[CreateOptionSchema]):
        question = await self.question_repo.get_by_id(question_id)

        if not question:
            raise HTTPException(404, "Вопрос не найден по указанному uuid")

        mapped_options = [CreateOptionSchema.model_dump(o) for o in options]

        error_message, model = await self.option_repo.add_options_to_question(question, mapped_options)

        if not model and error_message:
            raise HTTPException(400, error_message)

        return {"message": "Варианты ответов успешно добавлены"}

    async def add_correct_answer(self, question_id, correct_answer: CorrectAnswerSchema):
        if not is_valid_uuid(question_id):
            raise HTTPException(400, "Неверный формат uuid")

        question = await self.question_repo.get_by_id(question_id)

        if not question:
            raise HTTPException(404, "Вопрос не найден по указанному uuid")

        if correct_answer.answer_data.type != question.question_type.value:
            raise HTTPException(400, "Тип правильных ответов не совпадает с типом вопроса")

        await self.question_repo.update(question, correct_answer.model_dump())

        return {"message": "Правильный ответы на вопрос добавлены успешно"}

