from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Integer
from ..models import Base
from typing import List

class Module(Base):
    __tablename__ = "module"
    __table_args__ = {"schema": "courses"}

    id: Mapped[int] = mapped_column(Integer, primary_key = True)
    name: Mapped[str] = mapped_column(String(2555), nullable=False)

    module_sections: Mapped[List['ModuleSection']] = relationship(back_populates='modules')

    course_id: Mapped[int] = mapped_column(ForeignKey('courses.course.id'))
    courses: Mapped["Course"] = relationship(back_populates="modules")