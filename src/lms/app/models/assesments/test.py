import uuid
from typing import List

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Integer, ForeignKey, String, text
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column

from lms.app.core.enums import ModuleSectionType
from src.lms.app.models.association_tables.assignment_test_association import assignment_test_association
from src.lms.app.models import Base

class Test(Base):
    __tablename__ = "test"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False, server_default=text("'Untitled'"))
    type: Mapped[ModuleSectionType] = mapped_column(nullable=False, server_default=ModuleSectionType.TEST.value.upper())

    questions: Mapped[List["Question"]] = relationship(back_populates='test')

    module_id: Mapped[UUID] = mapped_column(ForeignKey('module.id'))
    modules: Mapped["Module"] = relationship(back_populates="tests")

    assignments: Mapped[List["Assignment"]] = relationship(
        secondary=assignment_test_association, back_populates="tests"
    )


