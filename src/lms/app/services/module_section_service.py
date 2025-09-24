from typing import List

from fastapi import HTTPException
from src.lms.app.services.test_service import TestService
from src.lms.app.repositories.module_section_repo import ModuleSectionRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.schemas.test_schema import TestWithQuestionsSchema
from src.lms.app.schemas.section_schema import CreateSectionSchema, ModuleSectionContentData
from src.lms.app.core.enums import ModuleSectionType

class ModuleSectionService:
    def __init__(self, module_section_repo: ModuleSectionRepo,
                 module_repo: ModuleRepo,
                 test_service: TestService):
        self.module_section_repo = module_section_repo
        self.module_repo = module_repo
        self.test_service = test_service

    async def add_new_module_section(self,
            module_id,
            create_module_section_schema: CreateSectionSchema
    ):
        module = await self.module_repo.get_by_id(module_id)

        if not module:
            raise HTTPException(status_code=404, detail="Модуль не найден по указанному id")

        # Проверка на то, что текущий тип секции тест
        if create_module_section_schema.type.value == ModuleSectionType.TEST.value:
            return await self.test_service.add_test_to_module(module_id, create_module_section_schema)

        module_section = await self.module_section_repo.add_module_section(module, create_module_section_schema.model_dump())

        return module_section

    async def add_module_section_content(self, module_section_id, content_data: List[ModuleSectionContentData]):
        module_section = await self.module_section_repo.get_by_id(module_section_id)

        if not module_section:
            raise HTTPException(404, "Данный секция модуля не найден по указанному uuid")

        # Сериализуем данные
        serialized_content_data = []

        for item in content_data:
            serialized_item = item.model_dump()
            serialized_item['type'] = item.type.value
            serialized_content_data.append(serialized_item)

        # Обновляем репозиторий с сериализованными данными
        await self.module_section_repo.update(module_section, {"content": serialized_content_data})

        return serialized_content_data


    async def get_module_section_content(self, module_section_id):
        module_section = await self.module_section_repo.get_by_id(module_section_id)

        # Проверка на существование модуля секции
        # Если практика или лекция существуют с таким module_section_id, то отображаем их содержимое
        # В противном случаем, мы проверяем существование теста по module_section_id
        # Если тест существует, то отображаем его содержимое, если нет, выбрасываем ошибку
        # Ошибка выбрасывается в сервисе для тестов
        if not module_section:
            test = await self.test_service.get_test(module_section_id)

            question_ids = await self.test_service.get_question_ids(test.id)

            # Формируем запрос на отображение контента для теста
            test_response = TestWithQuestionsSchema(
                content=[{"id": q.id, "type": q.question_type} for q in question_ids],
                id=test.id,
                title=test.title,
                type=test.type
            )
            return test_response

        if not module_section.content:
            return []

        content_block = module_section.content

        return content_block

    async def delete_module_section(self, module_section_id):
        await self.module_section_repo.delete_by_id(module_section_id)
        return {"message": "Занятие успешно удалено"}