from sqlalchemy import Table, ForeignKey, Column, PrimaryKeyConstraint
from src.lms.app.models import Base

student_course_association = Table (
    "student_course_association",
    Base.metadata,
    Column("student_id", ForeignKey("student_profile.id"), primary_key=True),
    Column("course_id", ForeignKey("course.id"), primary_key=True),
    PrimaryKeyConstraint('student_id', 'course_id', name='pk_student_course')
)