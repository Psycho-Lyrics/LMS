from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from typing import List
from ..models import Base

class Course(Base):
    __tablename__ = "course"
    __table_args__ = {"schema": "courses"}

    id: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(nullable=False)

    modules: Mapped[List["Module"]] = relationship(back_populates='courses')
