import uuid

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from src.lms.app.models import Base

class Option(Base):
    __tablename__ = "option"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    # Это поле, которое служит постоянным идентификатором для ответа
    # Мы будем использовать его в JSONB-поле answer_data для ссылок
    option_code: Mapped[str] = mapped_column(String(255), nullable=False,  unique=False)

    question_id: Mapped[UUID] = mapped_column(ForeignKey('question.id', ondelete="CASCADE"))
    question: Mapped["Question"] = relationship(back_populates="options")

    __table_args__ = (
        UniqueConstraint('question_id', 'option_code', name='_question_option_code_uc'),
    )