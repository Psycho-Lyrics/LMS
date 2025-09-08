from typing import List

from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from sqlalchemy import Integer, String, ForeignKey
from src.lms.app.models import Base


class SemesterModule(Base):
    __tablename__ = "semester_module"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    course_id: Mapped[int] = mapped_column(ForeignKey('course.id'))
    courses: Mapped["Course"] = relationship(back_populates="modules")

    grades: Mapped[List["Grade"]] = relationship(back_populates='semester_modules')