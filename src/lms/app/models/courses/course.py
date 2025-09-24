import uuid
from sqlalchemy import Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from typing import List
from src.lms.app.models import Base
from src.lms.app.models.association_tables.student_group_course_association import student_group_course_association
from src.lms.app.core.enums import CourseStatus

class Course(Base):
    __tablename__ = "course"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(nullable=False)
    image_path: Mapped[str] = mapped_column(default="some path")
    status: Mapped[CourseStatus] = mapped_column(Enum(CourseStatus), nullable=False, server_default="IN_PROGRESS")

    assignments: Mapped[List["Assignment"]] = relationship(back_populates="course")
    modules: Mapped[List["Module"]] = relationship(back_populates='course', cascade="all, delete-orphan")
    student_groups: Mapped[List["StudentGroup"]] = relationship(
        secondary=student_group_course_association, back_populates="courses"
    )

    teacher_profile_id: Mapped[UUID] = mapped_column(ForeignKey("teacher_profile.id"))
    teacher_profile: Mapped["TeacherProfile"] = relationship(back_populates="courses")

    def __str__(self):
        return str(self.id)