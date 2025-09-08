from sqlalchemy import Table, ForeignKey, Column

from src.lms.app.models import Base


student_group_association = Table (
    "student_group_association",
    Base.metadata,
    Column("student_group_id", ForeignKey("student_group.id"), primary_key=True),
    Column("student_id", ForeignKey("student_profile.id"), primary_key=True),
)