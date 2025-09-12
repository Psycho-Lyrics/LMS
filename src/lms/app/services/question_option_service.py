from fastapi import HTTPException

from lms.app.repositories.question_option_repo import OptionRepo
from lms.app.repositories.question_repo import QuestionRepo
from lms.app.schemas.question_options_schema import CreateOptionSchema


class OptionService:
    def __init__(self, option_repo: OptionRepo, question_repo: QuestionRepo):
        self.option_repo = option_repo
        self.question_repo = question_repo

    async def add_option_to_question(self, question_id, create_option_schema: CreateOptionSchema):
        question = await self.question_repo.get_by_id(question_id)

        if not question:
            raise HTTPException(404, "Вопрос не найден по указанному uuid")

        await self.option_repo.add_option_to_question(question, create_option_schema.model_dump())

        return {"message": "Вариант ответа успешно добавлен к вопросу"}
