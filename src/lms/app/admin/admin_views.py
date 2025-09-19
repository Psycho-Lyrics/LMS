from sqladmin import  ModelView
from src.lms.app.models import StudentProfile, TeacherProfile, StudentGroup


class BasicModelViewConfig(ModelView):
    can_create = True
    can_edit = True
    can_delete = True
    can_view_details = True
    can_export=True


class StudentProfileAdmin(BasicModelViewConfig, model=StudentProfile):
    name = "Профиль студента"
    name_plural = "Профиль студентов"

    column_list = [
        StudentProfile.id,
        StudentProfile.student_group
    ]

class TeacherProfileAdmin(BasicModelViewConfig, model=TeacherProfile):
    name = "Профиль учителя"
    name_plural = "Профиль учителей"

    column_list = [
        TeacherProfile.id,
        TeacherProfile.courses
    ]

class StudentGroupAdmin(BasicModelViewConfig, model=StudentGroup):
    name = "Группа студентов"
    name_plural = "Группы студентов"

    column_list = [
        StudentGroup.id,
        StudentGroup.name,
        StudentGroup.educational_level,
        StudentGroup.students
    ]
