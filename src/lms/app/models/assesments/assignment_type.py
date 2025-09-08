from typing import List

from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.lms.app.models import Base

class AssignmentType(Base):
    __tablename__ = "assignment_type"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(125), nullable=False)

    assignments: Mapped[List["Assignment"]] = relationship(back_populates='assignment_types')

