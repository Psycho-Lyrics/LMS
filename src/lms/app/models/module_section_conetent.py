from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy import String, ForeignKey
from ..models import Base

class ModuleSectionContent(Base):
    __tablename__ = "module_section_content"
    __table_args__ = {"schema": "courses"}

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)

    content: Mapped[dict] = mapped_column(JSONB, nullable=False)

    module_section_id: Mapped[int] = mapped_column(ForeignKey('courses.module_section.id'))
    module_section: Mapped["ModuleSection"] = relationship(back_populates='module_section_content')