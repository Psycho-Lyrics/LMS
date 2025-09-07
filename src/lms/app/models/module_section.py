from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from sqlalchemy import String, ForeignKey
from ..core.enums import ModuleSectionType
from ..models import Base


class ModuleSection(Base):
    __tablename__ = "module_section"
    __table_args__ = {"schema": "courses"}

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[ModuleSectionType] = mapped_column(nullable=False)

    module_id: Mapped[int] = mapped_column(ForeignKey('courses.module.id'))
    modules: Mapped['Module'] = relationship(back_populates='module_sections')
    module_section_content: Mapped["ModuleSectionContent"] = relationship(back_populates='module_section')