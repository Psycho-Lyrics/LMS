import uuid
from sqlalchemy import Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID, JSONB
from lms.app.core.enums import BlockType
from src.lms.app.models import Base


class ModuleSectionBlock(Base):
    __tablename__ = "module_section_block"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    type: Mapped[BlockType]
    block_order: Mapped[int] = mapped_column(Integer, nullable=False)
    module_section_id: Mapped[UUID] = mapped_column(ForeignKey('module_section.id'))
    module_section: Mapped['ModuleSection'] = relationship(back_populates="module_section_blocks")
    content: Mapped[dict] = mapped_column(JSONB, nullable=True)