import uuid
from typing import List

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.lms.app.models import Base

class TeacherProfile(Base):
    __tablename__ = "teacher_profile"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    courses: Mapped[List["Course"]] = relationship(back_populates='teacher_profile', cascade="all, delete-orphan")

    def __str__(self):
        return str(self.id)