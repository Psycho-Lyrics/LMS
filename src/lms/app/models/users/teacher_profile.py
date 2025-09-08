from typing import List

from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.lms.app.models import Base

class TeacherProfile(Base):
    __tablename__ = "teacher_profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    courses: Mapped[List["Course"]] = relationship(back_populates='teacher_profile')