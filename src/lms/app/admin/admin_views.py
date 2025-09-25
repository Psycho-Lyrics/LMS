from sqlalchemy import select

from sqladmin import ModelView
from sqladmin.filters import ForeignKeyFilter
from sqlalchemy import Select
from starlette.requests import Request

from src.lms.app.models import StudentProfile, TeacherProfile, StudentGroup
from src.lms.app.models.academic import student_group
from src.lms.app.models.courses.course import Course
from src.lms.app.models.courses.module import Module
from src.lms.app.models.courses.module_section import ModuleSection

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
    def list_query(self, request: Request) -> Select:
        group_id = request.query_params.get("group_id")
        query = select(StudentProfile)

        if group_id:
            query = query.join(StudentProfile.student_group).where(StudentGroup.id == group_id)

        return query

    name = "Профиль студента"
    name_plural = "Профиль студентов"
    category = "Пользователи"

    column_filters = [
        ForeignKeyFilter(StudentProfile.group_id, StudentGroup.name, title="Группа")
    ]
    column_list = [
        StudentProfile.id,
        StudentProfile.student_group,
        StudentProfile.group_id
    ]
    column_labels = {
        StudentProfile.id: "Идентификатор",
        StudentProfile.student_group: "Группы",
        StudentProfile.grades: "Оценки",
        StudentProfile.group_id: "Идентификатор группы",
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
    category = "Пользователи"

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

        StudentGroup.group_assignments: "Задания группы",

        StudentGroup.students: "Студенты группы"
    }
    column_formatters = {
        "Студенты": lambda m, a: Markup(f"<a href='http://localhost:5000/admin/student-profile/list?group_id={m.id}'> Студенты </a>")
    }

    # --- Конфигурация деталей группы ---
    column_details_list = [
        StudentGroup.name,
        StudentGroup.educational_level,
        StudentGroup.group_assignments,
        "Студенты группы",
        "Курсы группы"
    ]

    column_formatters_detail = {
        "Студенты группы": lambda m, a: Markup(f"<a href='http://localhost:5000/admin/student-profile/list?group_id={m.id}'> Студенты </a>"),
        "Курсы группы": lambda m, a: Markup(f"<a href='http://localhost:5000/admin/course/list?group_id={m.id}'> Курсы </a>")
    }


# --- Конфигурация для курсов ---
class CoursesAdmin(BasicModelViewConfig, model=Course):
    def list_query(self, request: Request) -> Select:
        group_id = request.query_params.get("group_id")
        query = select(Course)

        if group_id:
            query = query.join(Course.student_groups).where(StudentGroup.id == group_id)

        return query

    name = "Курс"
    name_plural = "Курсы"
    category = "Курсы"

    column_list = [
        Course.name,
        Course.status,
        Course.assignments,
        Course.student_groups,
        Course.teacher_profile,
        "Модули курса"
    ]
    column_labels = {
        Course.name: "Название",
        Course.status: "Текущий статус",
        Course.assignments: "Задания курса",
        Course.student_groups: "Группы студентов курса",
        Course.teacher_profile: "Автор курса",

        Course.id: "Идентификатор",
        Course.description: "Описание",
        Course.image_path: "Путь к изображению",
        Course.teacher_profile_id: "Идентификатор автора",
    }

    column_formatters = {
        Course.name: lambda m, a: f"{m.name[:20]}.." if len(m.name) > 20 else m.name,
        "Модули курса": lambda m, a: Markup(f"<a href='http://localhost:5000/admin/module/list?course_id={m.id}'> Модули </a>")
    }

    # --- Конфигурация деталей курса ---
    column_details_list = [
        Course.name,
        Course.status,
        Course.assignments,
        Course.student_groups,
        Course.teacher_profile,
        "Модули курса"
    ]
    column_formatters_detail = {
        "Модули курса": lambda m, a: Markup(f"<a href='http://localhost:5000/admin/module/list?course_id={m.id}'> Модули </a>")
    }


class ModulesAdmin(BasicModelViewConfig, model=Module):
    def list_query(self, request: Request) -> Select:
        course_id = request.query_params.get("course_id")
        query = select(Module)

        if course_id:
            query = query.join(Course).where(Course.id == course_id)

        return query

    name = "Модуль"
    name_plural = "Модули"
    category = "Курсы"

    column_filters = [
        ForeignKeyFilter(Module.course_id, Course.name, title="Курс")
    ]
    column_list = [
        Module.name,
        "Занятия модуля",
        Module.tests,
        Module.course_id,
        Module.course
    ]
    column_labels = {
        Module.name: "Название модуля",
        Module.tests: "Тесты модуля",
        Module.course_id: "Идентификатор курса",
        Module.course: "Принадлежит курсу",

        Module.id: "Идентификатор",
    }
    column_formatters = {
        Module.name: lambda m, a: f"{m.name[:20]}.." if len(m.name) > 20 else m.name,
        "Занятия модуля": lambda m, a: Markup(f"<a href='http://localhost:5000/admin/module-section/list?module_id={m.id}'> Занятия модуля </a>")
    }

    # --- Конфигурация деталей модуля ---
    column_details_list = [
        Module.name,
        "Занятия модуля",
        Module.tests,
        Module.course_id,
        Module.course
    ]
    column_formatters_detail = {
        "Занятия модуля": lambda m, a: Markup(f"<a href='http://localhost:5000/admin/module-section/list?module_id={m.id}'> Занятия модуля </a>")
    }


class ModuleSectionsAdmin(BasicModelViewConfig, model=ModuleSection):
    def list_query(self, request: Request) -> Select:
        module_id = request.query_params.get("module_id")
        query = select(ModuleSection)
        if module_id:
            query = query.join(ModuleSection.modules).where(Module.id == module_id)

        return query

    name = "Занятие"
    name_plural = "Занятия"
    category = "Курсы"

    column_list = [
        ModuleSection.title,
        ModuleSection.type,
        ModuleSection.modules,
    ]
    column_filters = [
        ForeignKeyFilter(ModuleSection.module_id, Module.id, title="Модуль")
    ]
    column_labels = {
        ModuleSection.title: "Название занятий",
        ModuleSection.type: "Тип занятий",
        ModuleSection.modules: "Модуль занятия",

        ModuleSection.id: "Идентификатор",
        ModuleSection.module_id: "Идентификатор модуля занятия",
    }
    column_formatters = {
        ModuleSection.title: lambda m, a: f"{m.title[:20]}.." if len(m.title) > 20 else m.title,
    }