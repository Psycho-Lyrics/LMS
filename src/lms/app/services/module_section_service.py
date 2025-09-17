from typing import List

from fastapi import HTTPException

from lms.app.core.enums import BlockType
from src.lms.app.repositories.module_section_block_repo import ModuleSectionBlockRepo
from src.lms.app.schemas.test_schema import CreateTestSchema
from src.lms.app.services.test_service import TestService
from src.lms.app.repositories.module_section_repo import ModuleSectionRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.schemas.section_schema import CreateSectionSchema, ModuleSectionContentData
from src.lms.app.core.enums import ModuleSectionType

class ModuleSectionService:
    def __init__(self, module_section_repo: ModuleSectionRepo,
                 module_repo: ModuleRepo,
                 test_service: TestService,
                 module_section_block_repo: ModuleSectionBlockRepo
                 ):
        self.module_section_repo = module_section_repo
        self.module_repo = module_repo
        self.test_service = test_service
        self.module_section_block_repo = module_section_block_repo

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
        module_section = self.module_section_repo.get_by_id(module_section_id)

        if not module_section:
            raise HTTPException(404, "Данный секция модуля не найден по указанному uuid")

        max_order = await self.module_section_block_repo.get_max_order(module_section_id)

        # Если максимальный порядок равен Null значит это первое добавление блоков к текущей модуль секции
        current_order = max_order if max_order else 0

        section_content_block = []

        for content in content_data:
            current_order += 1
            module_section_block_data = content.model_dump()

            block_type = module_section_block_data['type'].value.upper()

            block = await self.module_section_block_repo.add_block_to_module_section(current_order, module_section_id, module_section_block_data["content"], block_type)

            section_content_block.append(block)

        for block in section_content_block:
            block.type = block.type.lower()


        return section_content_block


    async def get_module_section_content(self, module_section_id):
        module_section = await self.module_section_repo.get_by_id(module_section_id)

        if not module_section:
            raise HTTPException(404, "Данный секция модуля не найден по указанному uuid")

        content_block = await self.module_section_block_repo.get_blocks_module_section(module_section_id)

        for block in content_block:
            if isinstance(block.type, BlockType):
                block.type = block.type.value

        return content_block

    async def delete_module_section(self, module_section_id):
        await self.module_section_repo.delete_by_id(module_section_id)
        return {"message": "Занятие успешно удалено"}