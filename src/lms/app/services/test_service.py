from fastapi import HTTPException

from lms.app.repositories.question_repo import QuestionRepo
from src.lms.app.repositories.test_repo import TestRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.schemas.test_schema import CreateTestSchema, TestSchema

class TestService:
    def __init__(self, test_repo: TestRepo, module_repo: ModuleRepo, question_repo: QuestionRepo):
        self.test_repo = test_repo
        self.module_repo = module_repo,
        self.question_repo = question_repo

    async def add_test_to_module(self, module_id, create_test_schema: CreateTestSchema):
        module = await self.module_repo.get_by_id(module_id)

        if not module:
            raise HTTPException(404, "Модуль не найден по id")

        test = await self.test_repo.add_test(module, create_test_schema.model_dump())

        return test

    async def get_test(self, test_id):
        test = await self.test_repo.get_by_id(test_id)

        if not test:
            raise HTTPException(404, "Данный секция модуля не найден по указанному uuid")

        return TestSchema.model_validate(test)

    async def get_question_ids(self, test_id):
        test = await self.test_repo.get_by_id(test_id)

        if not test:
            raise HTTPException(404, "Данный секция модуля не найден по указанному uuid")

        question_ids = await self.question_repo.get_questions_by_test_id(test_id)

        return question_ids
