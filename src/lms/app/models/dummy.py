from datetime import timezone, datetime
from sqlalchemy.orm import Mapped, mapped_column
from src.lms.app.models import Base

class Dummy(Base):
    __tablename__ = "dummy"
    id: Mapped[int] = mapped_column(primary_key=True)
    dummy_field: Mapped[str] = mapped_column(nullable=False, unique=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(
        default=datetime.now(timezone.utc),
        onupdate=datetime.now(timezone.utc)
    )
