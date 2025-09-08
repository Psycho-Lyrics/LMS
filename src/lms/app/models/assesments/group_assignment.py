from sqlalchemy import Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.lms.app.models import Base

# TODO: добавить в дальнейшем связь со студентами
class GroupAssignments(Base):
    __tablename__ = "group_assignments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    assignment_id: Mapped[int] = mapped_column(ForeignKey("assignment.id"))
    assignments: Mapped["Assignment"] = relationship(back_populates="group_assignments")

    student_group_id: Mapped[int] = mapped_column(ForeignKey("student_group.id"))
    student_groups: Mapped["StudentGroup"] = relationship(back_populates="group_assignments")
