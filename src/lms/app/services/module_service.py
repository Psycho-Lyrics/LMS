import json

from src.lms.app.repositories.course_repo import CourseRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.schemas.module_schema import InputCreateModuleSchema, OutputCreateModuleSchema
from src.lms.app.core.utils import get_static_path, custom_make_static_dir

from pathlib import Path

from fastapi import HTTPException

class ModuleService:
    def __init__(self,
                 module_repo: ModuleRepo,
                 course_repo: CourseRepo):
        self.module_repo = module_repo
        self.course_repo = course_repo

    async def add_new_module(
            self,
            course_id,
            create_course_schema: InputCreateModuleSchema
    ):
        course = await self.course_repo.get_by_id(course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Курс не найден по указанному id")

        model = await self.module_repo.add_module(course, create_course_schema.model_dump())
        module_static_dir = get_static_path() / "modules" / str(model.id)
        await custom_make_static_dir(module_static_dir)

        module = {column.name: getattr(model, column.name) for column in model.__table__.columns}

        module['module_sections'] = []

        return  OutputCreateModuleSchema.model_validate(module)


    async def delete(self, module_uuid: int):
        await self.module_repo.delete_by_id(module_uuid)
        return {"message": "Модуль успешно удалён"}