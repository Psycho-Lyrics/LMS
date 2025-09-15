from fastapi import HTTPException

from src.lms.app.repositories.module_section_repo import ModuleSectionRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.schemas.section_schema import CreateSectionSchema, SectionSchema

class ModuleSectionService:
    def __init__(self, module_section_repo: ModuleSectionRepo, module_repo: ModuleRepo):
        self.module_section_repo = module_section_repo
        self.module_repo = module_repo

    async def add_new_module_section(self,
            module_id,
            create_module_section_schema: CreateSectionSchema
    ):
        module = await self.module_repo.get_by_id(module_id)

        if not module:
            raise HTTPException(status_code=404, detail="Модуль не найден по указанному id")

        module_section = await self.module_section_repo.add_module_section(module, create_module_section_schema.model_dump())

        return module_section


    async def delete_module_section(self, module_section_id):
        await self.module_section_repo.delete_by_id(module_section_id)
        return {"message": "Занятие успешно удалено"}