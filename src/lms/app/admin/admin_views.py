from sqladmin import  ModelView
from src.lms.app.models import StudentProfile, TeacherProfile, StudentGroup


# --- Базовая модель конфигурации ---
class BasicModelViewConfig(ModelView):
    can_create = True
    can_edit = True
    can_delete = True
    can_view_details = True
    can_export=True


# --- Конфигурации профилей пользователей ---
class StudentProfileAdmin(BasicModelViewConfig, model=StudentProfile):
    name = "Профиль студента"
    name_plural = "Профиль студентов"

    column_list = [
        StudentProfile.name,
        StudentProfile.id,
    ]

class TeacherProfileAdmin(BasicModelViewConfig, model=TeacherProfile):
    name = "Профиль учителя"
    name_plural = "Профиль учителей"

    column_list = [
        TeacherProfile.name,
        TeacherProfile.id,
        TeacherProfile.courses
    ]


# --- Конфигурация для групп ---
class StudentGroupAdmin(BasicModelViewConfig, model=StudentGroup):
    name = "Группа студентов"
    name_plural = "Группы студентов"

    column_list = [
        StudentGroup.name,
        StudentGroup.id,
        StudentGroup.educational_level,
        StudentGroup.students
    ]
