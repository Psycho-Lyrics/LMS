from src.lms.app.repositories.course_repo import CourseRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from ..schemas.module_schema import InputCreateModuleSchema, OutputCreateModuleSchema
from fastapi import HTTPException
from src.lms.app.core.utils import is_valid_uuid

class ModuleService:
    def __init__(self,
                 module_repo: ModuleRepo,
                 course_repo: CourseRepo):
        self.module_repo = module_repo
        self.course_repo = course_repo

    async def add_new_module(self,
                             course_id,
                             create_course_schema: InputCreateModuleSchema):

        if not is_valid_uuid(course_id):
            raise HTTPException(status_code=400, detail="Предоставлен неверный uuid формат")

        course = await self.course_repo.get_by_id(course_id)

        if not course:
            raise HTTPException(status_code=404, detail="Курс не найден по указанному id")

        model = await self.module_repo.add_module(course, create_course_schema.model_dump())

        return OutputCreateModuleSchema.model_validate(model)


    async def delete(self, module_uuid: int):
        await self.module_repo.delete_by_id(module_uuid)
        return {"message": "Модуль успешно удалён"}