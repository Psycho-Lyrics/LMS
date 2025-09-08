import uuid

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.lms.app.models import Base

# TODO: добавить в дальнейшем связь со студентами
class GroupAssignments(Base):
    __tablename__ = "group_assignments"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    assignment_id: Mapped[UUID] = mapped_column(ForeignKey("assignment.id"))
    assignments: Mapped["Assignment"] = relationship(back_populates="group_assignments")

    student_group_id: Mapped[UUID] = mapped_column(ForeignKey("student_group.id"))
    student_groups: Mapped["StudentGroup"] = relationship(back_populates="group_assignments")
