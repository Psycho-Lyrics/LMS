from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Integer
from src.lms.app.models import Base
from typing import List

class Module(Base):
    __tablename__ = "module"

    id: Mapped[int] = mapped_column(Integer, primary_key = True)
    name: Mapped[str] = mapped_column(String(2555), nullable=False)

    module_sections: Mapped[List['ModuleSection']] = relationship(back_populates='module')

    tests: Mapped[List["Test"]] = relationship(back_populates='modules')
    course_id: Mapped[int] = mapped_column(ForeignKey('course.id'))
    course: Mapped["Course"] = relationship(back_populates="modules")