from fastapi import HTTPException

from src.lms.app.repositories.test_repo import TestRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.schemas.test_schema import CreateTestSchema

class TestService:
    def __init__(self, test_repo: TestRepo, module_repo: ModuleRepo):
        self.test_repo = test_repo
        self.module_repo = module_repo

    async def add_test_to_module(self, module_id, create_test_schema: CreateTestSchema):
        module = await self.module_repo.get_by_id(module_id)

        if not module:
            raise HTTPException(404, "Модуль не найден по id")

        await self.test_repo.add_test(module, create_test_schema.model_dump())

        return {"message": "Тест успешно добавлен"}
