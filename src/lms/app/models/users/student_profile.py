import uuid
from typing import List

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy.testing.schema import mapped_column
from src.lms.app.models import Base
from src.lms.app.models.association_tables.student_group_association import student_group_association

class StudentProfile(Base):
    __tablename__ = "student_profile"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    group_id: Mapped[UUID | None] = mapped_column(ForeignKey("student_group.id"))

    student_group: Mapped[List["StudentGroup"]] = relationship(
        secondary=student_group_association, back_populates="students"
    )
    grades: Mapped[List["Grade"]] = relationship(back_populates="student")

    def __str__(self):
        return str(self.id)
