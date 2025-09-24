import uuid
from typing import List
from sqlalchemy import String, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import JSONB, UUID

from src.lms.app.models import Base
from src.lms.app.core.enums import QuestionType
from src.lms.app.core.enums import QuestionMediaType

class Question(Base):
    __tablename__ = "question"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    question_type: Mapped[QuestionType] = mapped_column(nullable=False)
    score: Mapped[int] = mapped_column(Integer, nullable=False)
    media_url: Mapped[str] = mapped_column(nullable=True)
    formula: Mapped[str] = mapped_column(nullable=True)
    answer_data: Mapped[dict] = mapped_column(JSONB, nullable=True)
    media_type: Mapped[QuestionMediaType] = mapped_column(server_default="PHOTO", nullable=True)

    options: Mapped[List["Option"]] = relationship(
        back_populates='question',
        cascade="all, delete-orphan",
    )

    test_id: Mapped[UUID] = mapped_column(ForeignKey('test.id', ondelete="CASCADE"))
    test: Mapped["Test"] = relationship(back_populates="questions")