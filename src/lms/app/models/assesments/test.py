from typing import List

from sqlalchemy import Integer, ForeignKey
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from src.lms.app.models.association_tables.assignment_test_association import assignment_test_association
from src.lms.app.models import Base

class Test(Base):
    __tablename__ = "test"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    number: Mapped[int] = mapped_column(Integer, nullable=False)

    questions: Mapped[List["Question"]] = relationship(back_populates='test')

    module_id: Mapped[int] = mapped_column(ForeignKey('module.id'))
    modules: Mapped["Course"] = relationship(back_populates="tests")

    assignments: Mapped[List["Assignment"]] = relationship(
        secondary=assignment_test_association, back_populates="tests"
    )


