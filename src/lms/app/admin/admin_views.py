from sqladmin import  ModelView

from src.lms.app.models import StudentProfile, TeacherProfile, StudentGroup
from src.lms.app.models.academic import student_group
from src.lms.app.models.courses.course import Course
from src.lms.app.models.courses.module import Module

from markupsafe import Markup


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
    category = "Пользователи"

    column_list = [
        StudentProfile.id,
        StudentProfile.student_group
    ]
    column_labels = {
        StudentProfile.id: "Идентификатор",
        StudentProfile.student_group: "Группы",
        StudentProfile.grades: "Оценки"
    }

    # --- Конфигурация страницы деталей ---
    column_details_list = [
        StudentProfile.id,
        StudentProfile.grades,
        StudentProfile.student_group,
    ]


class TeacherProfileAdmin(BasicModelViewConfig, model=TeacherProfile):
    name = "Профиль учителя"
    name_plural = "Профиль учителей"
    category = "Пользователи"

    column_list = [
        TeacherProfile.id,
        TeacherProfile.courses
    ]
    column_labels = {
        TeacherProfile.id: "Идентификатор",
        TeacherProfile.courses: "Автор курсов"
    }

    # --- Конфигурация деталей ---
    column_details_list = [
        TeacherProfile.id,
        TeacherProfile.courses,
    ]


# --- Конфигурация для групп ---
class StudentGroupAdmin(BasicModelViewConfig, model=StudentGroup):
    name = "Группа студентов"
    name_plural = "Группы студентов"

    column_list = [
        StudentGroup.name,
        StudentGroup.id,
        StudentGroup.educational_level,
        "Студенты"
    ]
    column_labels = {
        StudentGroup.id: "Идентификатор",
        StudentGroup.name: "Номер группы",
        StudentGroup.educational_level: "Программа",

        StudentGroup.group_assignments: "Заданий группы",
        StudentGroup.courses: "Курсы группы",
        StudentGroup.students: "Студенты группы",
    }


# --- Конфигурация для курсов ---
class CoursesAdmin(BasicModelViewConfig, model=Course):
    name = "Курс"
    name_plural = "Курсы"
    category = "Курсы"

    column_list = [
        Course.name,
        Course.status,
        Course.assignments,
        Course.modules,
        Course.student_groups,
        Course.teacher_profile,
    ]
    column_labels = {
        Course.name: "Название",
        Course.status: "Текущий статус",
        Course.assignments: "Задания курса",
        Course.modules: "Модули курса",
        Course.student_groups: "Группы студентов курса",
        Course.teacher_profile: "Автор курса",
    }

class ModulesAdmin(BasicModelViewConfig, model=Module):
    name = "Модуль"
    name_plural = "Модули"
    category = "Курсы"

    column_list = [
        Module.name,
        Module.module_sections,
        Module.tests,
        Module.course_id,
        Module.course
    ]
    column_labels = {
        Module.name: "Название модуля",
        Module.module_sections: "Секции модуля",
        Module.tests: "Тесты модуля",
        Module.course_id: "Идентификатор курса",
        Module.course: "Принадлежит курсу",
    }