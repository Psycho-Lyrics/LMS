from sqlalchemy import Table, ForeignKey, Column
from src.lms.app.models import Base

student_group_course_association = Table (
    "student_group_course_association",
    Base.metadata,
    Column("student_group_id", ForeignKey("student_group.id"), primary_key=True),
    Column("course_id", ForeignKey("course.id"), primary_key=True),
)