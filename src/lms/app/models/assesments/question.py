from typing import List

from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import JSONB

from src.lms.app.models import Base
from src.lms.app.core.enums import QuestionType


class Question(Base):
    __tablename__ = "question"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    question_type: Mapped[QuestionType] = mapped_column(nullable=False)
    media_url: Mapped[str]
    formula: Mapped[str]
    score: Mapped[str] = mapped_column(nullable=False)

    answer_data: Mapped[dict] = mapped_column(JSONB, nullable=False)

    options: Mapped[List["Option"]] = relationship(
        back_populates='question',
        cascade="all, delete-orphan",
    )

    test_id: Mapped[int] = mapped_column(ForeignKey('test.id'))
    test: Mapped["Test"] = relationship(back_populates="questions")