
from sqlalchemy import Table, ForeignKey, Column
from src.lms.app.models import Base

assignment_test_association = Table (
    "assignment_test_association",
    Base.metadata,
    Column("assignment_id", ForeignKey("assignment.id"), primary_key=True),
    Column("test_id", ForeignKey("test.id"), primary_key=True)
)