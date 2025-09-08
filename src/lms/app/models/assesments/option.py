from sqlalchemy import Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column
from src.lms.app.models import Base

class Option(Base):
    __tablename__ = "option"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    # Это поле, которое служит постоянным идентификатором для ответа
    # Мы будем использовать его в JSONB-поле answer_data для ссылок
    option_code: Mapped[str] = mapped_column(String(255), nullable=False)

    question_id: Mapped[int] = mapped_column(ForeignKey('question.id'))
    question: Mapped["Question"] = relationship(back_populates="options")

    __table_args__ = (
        UniqueConstraint('question_id', 'option_code', name='_question_option_code_uc'),
    )