from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models import Option

class OptionRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(Option, session)

    async def add_option_to_question(self, question, data):
        option = self.model(**data)

        option.question = question

        self.session.add(option)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return option

    async def add_options_to_question(self, question, options):
        for o in options:
            option_object = Option(**o)

            if await self.get_options_by_question_id_and_option_code(question, option_object.option_code):
                return f"Вариант ответа с кодом {option_object.option_code} в данном вопросе уже существует", None

            option_object.question = question
            self.session.add(option_object)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return None, question

    async def get_options_by_question_id_and_option_code(self, question, option_code):
        query = select(self.model).filter_by(question_id=question.id, option_code=option_code)

        record = await self.session.execute(query)

        return record.scalar_one_or_none()