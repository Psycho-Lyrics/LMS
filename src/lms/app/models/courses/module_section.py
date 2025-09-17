import uuid
from typing import List

from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from sqlalchemy import String, ForeignKey
from src.lms.app.core.enums import ModuleSectionType
from src.lms.app.models import Base
from sqlalchemy.dialects.postgresql import JSONB, UUID


class ModuleSection(Base):
    __tablename__ = "module_section"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[ModuleSectionType] = mapped_column(nullable=False)

    module_section_blocks: Mapped[List["ModuleSectionBlock"]] = relationship(back_populates='module_section', cascade="all, delete-orphan")

    module_id: Mapped[UUID] = mapped_column(ForeignKey('module.id'))
    modules: Mapped['Module'] = relationship(back_populates='module_sections')