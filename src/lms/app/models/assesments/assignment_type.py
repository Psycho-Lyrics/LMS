import uuid
from typing import List

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.lms.app.models import Base

class AssignmentType(Base):
    __tablename__ = "assignment_type"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    name: Mapped[str] = mapped_column(String(125), nullable=False)

    assignments: Mapped[List["Assignment"]] = relationship(back_populates='assignment_types')

