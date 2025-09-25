import uuid

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from src.lms.app.models import Base
from typing import List

class Module(Base):
    __tablename__ = "module"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    module_sections: Mapped[List['ModuleSection']] = relationship(back_populates='modules', cascade="all, delete-orphan")

    tests: Mapped[List["Test"]] = relationship(back_populates='modules', cascade="all, delete-orphan")
    course_id: Mapped[UUID] = mapped_column(ForeignKey('course.id', ondelete="CASCADE"))
    course: Mapped["Course"] = relationship(back_populates="modules")

    def __str__(self):
        return str(self.id)
