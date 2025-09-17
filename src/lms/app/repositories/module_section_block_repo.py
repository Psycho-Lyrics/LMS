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


    async def add_block_to_module_section(self, block_order, module_section_id, content, block_type):
        new_block = self.model(
            block_order=block_order,
            type=block_type,
            module_section_id=module_section_id,
            content=content
        )

        self.session.add(new_block)
        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return new_block

    async def get_blocks_module_section(self, module_section_id):
        stmt = select(ModuleSectionBlock).filter_by(module_section_id=module_section_id).order_by(ModuleSectionBlock.block_order)

        record = await self.session.execute(stmt)

        result = record.scalars().all()

        return result
