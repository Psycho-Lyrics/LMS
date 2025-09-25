import uuid
from typing import List

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped, relationship
from src.lms.app.models import Base
from src.lms.app.models.association_tables.student_group_course_association import student_group_course_association
from src.lms.app.models.association_tables.student_group_association import student_group_association
from src.lms.app.core.enums import EducationalLevel

class StudentGroup(Base):
    __tablename__ = "student_group"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(125), nullable=False, unique=False)
    educational_level: Mapped[EducationalLevel] = mapped_column(nullable=False)

    group_assignments: Mapped[List["GroupAssignments"]] = relationship(back_populates='student_groups')

    courses: Mapped[List["Course"]] = relationship(
        secondary=student_group_course_association, back_populates="student_groups"
    )

    students: Mapped[List["StudentProfile"]] = relationship(
        secondary=student_group_association, back_populates="student_group"
    )

    def __str__(self):
        return str(self.name)