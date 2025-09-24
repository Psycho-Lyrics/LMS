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

    content: Mapped[dict] = mapped_column(JSONB, nullable=True)

    module_id: Mapped[UUID] = mapped_column(ForeignKey('module.id', ondelete="CASCADE"))
    modules: Mapped['Module'] = relationship(back_populates='module_sections')

    def __str__(self):
        return str(self.id)