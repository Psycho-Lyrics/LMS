import uuid
from datetime import datetime

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from src.lms.app.models import Base

class Grade(Base):
    __tablename__ = "grade"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    grade_value: Mapped[int] = mapped_column(Integer, nullable=False)
    date_given:  Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    comment: Mapped[str]

    assignment_id: Mapped[UUID] = mapped_column(ForeignKey("assignment.id"))
    assignment: Mapped["Assignment"] = relationship(back_populates="grades")

    student_profile_id: Mapped[UUID] = mapped_column(ForeignKey("student_profile.id"))
    student: Mapped["StudentProfile"] = relationship(back_populates="grades")