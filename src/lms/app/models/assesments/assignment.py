import uuid
from datetime import datetime
from typing import List
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.lms.app.models import Base
from src.lms.app.models.association_tables.assignment_test_association import assignment_test_association

class Assignment(Base):
    __tablename__ = "assignment"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String)
    due_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    assignment_type_id: Mapped[UUID] = mapped_column(ForeignKey("assignment_type.id"))
    assignment_types: Mapped["AssignmentType"] = relationship(back_populates="assignments")

    course_id: Mapped[UUID] = mapped_column(ForeignKey('course.id'))
    course: Mapped["Course"] = relationship(back_populates="assignments")

    grades: Mapped[List["Grade"]] = relationship(back_populates='assignment')

    group_assignments: Mapped[List["GroupAssignments"]] = relationship(back_populates='assignments')

    tests: Mapped[List["Test"]] = relationship(
        secondary=assignment_test_association, back_populates="assignments"
    )
