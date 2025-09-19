from sqladmin import  ModelView
from src.lms.app.models import StudentProfile, TeacherProfile

class StudentProfileAdmin(ModelView, model=StudentProfile):
    column_list = [
        StudentProfile.id,
    ]

class TeacherProfileAdmin(ModelView, model=TeacherProfile):
    column_list = [
        TeacherProfile.id,
    ]
