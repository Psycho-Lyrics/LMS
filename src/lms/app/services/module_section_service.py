import logging

from fastapi import HTTPException
from starlette.datastructures import UploadFile

from src.lms.app.repositories.module_section_repo import ModuleSectionRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.schemas.section_schema import CreateSectionSchema
from src.lms.app.core.utils import get_static_path, custom_make_static_dir, save_file


logger = logging.getLogger("lms")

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

        module_static_path = get_static_path() / "modules" / str(module_id)
        await custom_make_static_dir(module_static_path)

        module_section = await self.module_section_repo.add_module_section(module, create_module_section_schema.model_dump())
        return module_section


    async def update_module_section(self, module_section_id, section_data: list):
        # --- Проверка существования занятия ---
        module_section = await self.module_section_repo.get_by_id(module_section_id)
        if not module_section:
            raise HTTPException(status_code=404, detail=f"Занятия с ID: {module_section_id} не существует.")

        # --- Создание директории для родительского модуля ---
        module_static_path = get_static_path() / "modules" / str(module_section.module_id)
        await custom_make_static_dir(module_static_path)

        # --- Создание директории занятия ---
        module_section_static_path = module_static_path / str(module_section_id)
        await custom_make_static_dir(module_section_static_path)

        # --- ---
        insert_data = list()
        for index, item in enumerate(section_data):
            dict_item = {item[0]: item[1]}
            insert_data.append(dict_item)

            if isinstance(item[1], UploadFile):
                file_path = await save_file(files=[ item[1] ], path=module_section_static_path)
                insert_data[index][item[0]] = file_path
                continue
        await self.module_section_repo.update_content_module_section(module_section_id, insert_data)

        return None

    async def delete_module_section(self, module_section_id):
        await self.module_section_repo.delete_by_id(module_section_id)
        return {"message": "Занятие успешно удалено"}