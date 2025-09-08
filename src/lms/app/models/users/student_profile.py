from typing import List

from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from src.lms.app.models import Base
from src.lms.app.models.association_tables.student_group_association import student_group_association

class StudentProfile(Base):
    __tablename__ = "student_profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    tests: Mapped[List["StudentGrop"]] = relationship(
        secondary=student_group_association, back_populates="assignments"
    )

    grades: Mapped[List["Grade"]] = relationship(back_populates="student")
