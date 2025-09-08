from datetime import datetime

from sqlalchemy import Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from src.lms.app.models import Base

# TODO: добавить потом связь с пользователями
class Grade(Base):
    __tablename__ = "grade"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    grade_value: Mapped[int] = mapped_column(Integer, nullable=False)
    date_given:  Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    semester_module_id: Mapped[int] = mapped_column(ForeignKey('semester_module.id'))
    semester_modules: Mapped["SemesterModule"] = relationship(back_populates="grades")

    student_profile_id: Mapped[int] = mapped_column(ForeignKey("student_profile.id"))
    student: Mapped["StudentProfile"] = relationship(back_populates="grades")