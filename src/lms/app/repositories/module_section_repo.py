from fastapi import HTTPException

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select

from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models import ModuleSection

class ModuleSectionRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(ModuleSection, session)

    async def add_module_section(self, module, data):
        module_section = self.model(**data)

        module_section.modules = module

        self.session.add(module_section)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return module_section

