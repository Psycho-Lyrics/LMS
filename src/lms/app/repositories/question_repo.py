from sqlalchemy.exc import SQLAlchemyError
from lms.app.schemas.question_schema import CreateQuestionSchema
from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models import Question

class QuestionRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(Question, session)

    async def add_question_to_test(self, test, data: CreateQuestionSchema):
        question = self.model(
            title=data.title,
            question_type=data.question_type,
            media_url=data.media_url,
            formula=data.formula,
            score=data.score,
        )

        question.test = test

        self.session.add(question)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return question