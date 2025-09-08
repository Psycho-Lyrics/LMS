import uuid
from typing import List

from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import String, ForeignKey
from src.lms.app.models import Base


class SemesterModule(Base):
    __tablename__ = "semester_module"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    course_id: Mapped[UUID] = mapped_column(ForeignKey('course.id'))
    courses: Mapped["Course"] = relationship(back_populates="modules")

    grades: Mapped[List["Grade"]] = relationship(back_populates='semester_modules')