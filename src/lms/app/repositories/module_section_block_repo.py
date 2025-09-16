from sqlalchemy.exc import SQLAlchemyError

from lms.app.repositories.base_repo import BaseRepo
from lms.app.models import ModuleSectionBlock
from sqlalchemy import func, select

class ModuleSectionBlockRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(ModuleSectionBlock, session)

    async def get_max_order(self, module_section_id):
        stmt = select(func.max(ModuleSectionBlock.block_order)).filter_by(module_section_id=module_section_id)

        record = await self.session.execute(stmt)

        result = record.scalars().first()

        return result


    async def add_block_to_module_section(self, block_order, module_section_id, content):
        new_block = self.model(
            block_order=block_order,
            module_section_id=module_section_id,
            **content
        )

        self.session.add(new_block)
        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return new_block
