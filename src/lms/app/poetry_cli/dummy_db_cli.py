import logging
import asyncio

import faker
import random

from typing import List

import typer

from alembic import command
from alembic.config import Config

from sqlalchemy import text

from src.lms.app.db.settings import async_engine, AsyncSessionLocal

from src.lms.app.core.utils import get_root_path
from src.lms.app.core.enums import CourseStatus, BlockType, ModuleSectionType, EducationalLevel

from src.lms.app.models.courses.course import Course
from src.lms.app.models.courses.module import Module
from src.lms.app.models.courses.module_section import ModuleSection

from src.lms.app.models.users.teacher_profile import TeacherProfile
from src.lms.app.models.users.student_profile import StudentProfile

from src.lms.app.models.academic.student_group import StudentGroup

from src.lms.app.models.assesments.test import Test
from src.lms.app.models.assesments.question import Question
from src.lms.app.models.assesments.option import Option



logger = logging.getLogger("lms")
faker = faker.Faker()

dummy_db_typer = typer.Typer()
alembic_config = Config(get_root_path() / "alembic.ini")

# --- Точка входа ---
@dummy_db_typer.command()
def init():
    asyncio.run(db_init())


# --- Вторичные функции ---
def db_migrate():
    command.upgrade(config=alembic_config, revision="head")


# --- Комплекс функций для генерации контента лекций и практик к модулям ---
def get_fake_section_block():
    """Генерирует полноценный блок контента с валидными моковыми данными"""
    result = list()
    for _ in range(5):
        content_type_choice = random.choice(list(BlockType))
        result.append(get_fake_content_of_type(key=content_type_choice))

    return result


def get_fake_content_of_type(key: BlockType):
    """Возвращает валидную пару ключ-значения с моковыми данными"""
    dummy_static_path = get_root_path() / "src" / "lms" / "dummy_static"
    content_of_type = {
        BlockType.TEXT: lambda : faker.text(max_nb_chars=100),
        BlockType.FORMULA: lambda : faker.text(max_nb_chars=100),
        BlockType.VIDEO_LINK: lambda: faker.url(),

        BlockType.VIDEO: lambda: str(dummy_static_path / "Video.MP4"),
        BlockType.IMAGE: lambda: str(dummy_static_path / "Image.jpg"),
        BlockType.FILE: lambda: str(dummy_static_path / "File.docx"),
        BlockType.CODE: lambda: str(dummy_static_path / "Code.html"),
        BlockType.AUDIO: lambda: str(dummy_static_path / "Audio.ogg"),

        BlockType.CALLOUT: lambda: get_specific_content_of_type(BlockType.CALLOUT),
        BlockType.BUTTON: lambda: get_specific_content_of_type(BlockType.BUTTON),
        BlockType.TABLE: lambda: get_specific_content_of_type(BlockType.TABLE),
    }
    return {key.value: content_of_type[key]()}


def get_specific_content_of_type(key: BlockType):
    # --- Возвращает контент специфического типа ---
    match key:
        case BlockType.CALLOUT:
            callout = {
                "title": faker.text(),
                "text": faker.text(),
                "icon": "#",
            }
            result = callout

        case BlockType.TABLE:
            actions = (faker.text, faker.random_int)
            matrix = [
                [random.choice(actions)() for _ in range(4)]
                for _ in range(4)
            ]
            result = matrix

        case BlockType.BUTTON:
            button = {
                "title": faker.text(),
                "url": faker.url(),
            }
            result = button

    return result


# --- Функция-агрегатор ---
async def db_init():
    async with async_engine.connect() as conn:
        conn = await conn.execution_options(isolation_level="AUTOCOMMIT")

        try:
            await conn.execute(text("DROP SCHEMA public CASCADE;"))
        except Exception as e:
            print(e)
        finally:
            await conn.execute(text("CREATE SCHEMA public;"))
            await asyncio.to_thread(db_migrate)

    # --- Операции наполнения контентом ---
    profiles = await create_all_profiles()
    courses = await create_courses(profiles["teachers"])
    modules = await create_modules(courses)
    await create_module_sections(modules)
    await create_student_groups(students=profiles["students"], courses=courses)


# --- Генерация профилей студентов и преподавателей ---
async def create_all_profiles():

    async with AsyncSessionLocal() as session:
        teacher_profiles = []
        student_profiles = []

        for _ in range(30):
            teacher_profile = TeacherProfile()
            student_profile = StudentProfile()

            session.add_all( [teacher_profile, student_profile] )
            teacher_profiles.append(teacher_profile)
            student_profiles.append(student_profile)

        await session.commit()

    return {"teachers": teacher_profiles, "students": student_profiles}


# --- Генерация курсов к преподавателю---
async def create_courses(teacher_profiles: List[TeacherProfile]):
    async with AsyncSessionLocal() as session:
        status_list = list(CourseStatus)
        courses= list()

        for _ in range(5):
            status_choice = random.choice(status_list)
            teacher_choice = random.choice(teacher_profiles)

            course = Course(
                name=faker.text(),
                description=faker.text(),
                image_path = str(get_root_path() / "src" / "lms" / "dummy_static" / "Image.jpg"),
                status = status_choice,
                teacher_profile_id = teacher_choice.id,
                teacher_profile = teacher_choice
            )
            session.add(course)
            courses.append(course)

        await session.commit()
        return courses


# --- Генерация модулей к курсам ---
async def create_modules(courses: List[Course]):
    async with AsyncSessionLocal() as session:
        modules = list()

        for _ in range(len(courses) * 2):
            course_choice = random.choice(courses)
            module = Module(
                name = faker.text(),
                course_id = course_choice.id,
                course = course_choice,
            )
            session.add(module)
            modules.append(module)

        await session.commit()
        return modules


# --- Генерация секций к занятиям ---
async def create_module_sections(modules: List[Module]):
    async with AsyncSessionLocal() as session:
        def get_another_section(section_type: ModuleSectionType) -> ModuleSection:
            res = ModuleSection(
                title = faker.text(),
                type = section_type,
                content = get_fake_section_block(),
                module_id = module_choice.id,
                modules = module_choice,
            )
            return res

        section = {
            ModuleSectionType.TEST: lambda: get_another_section(ModuleSectionType.TEST),
            ModuleSectionType.LECTURE: lambda: get_another_section(ModuleSectionType.LECTURE),
            ModuleSectionType.PRACTICE: lambda: get_another_section(ModuleSectionType.PRACTICE)
        }

        for i in range(len(modules) * 2):
            module_choice: Module = random.choice(modules)
            type_choice: ModuleSectionType = random.choice(list(ModuleSectionType))

            module_section = section[type_choice]()
            session.add(module_section)

        await session.commit()


# --- Создание групп студентов ---
async def create_student_groups(students: list[StudentProfile], courses: list[Course]):
    async with AsyncSessionLocal() as session:

        def update_group_ids(group: StudentGroup):
            """Присваивает группе студентов айди самой группы"""
            for student in group.students:
                student.group_id = group.id

        # --- Генерация групп студентов. Могут быть студенты без группы ---
        groups = []
        for i in range(5):
            random_num_student_group = f"{faker.random_int(min=2000, max=2025)}-0{faker.random_int(min=1, max=3)}0{faker.random_int(min=1, max=3)}.{faker.random_int(min=1, max=2)}"
            education_choice = random.choice(list(EducationalLevel))

            multiply_courses_choice = random.sample(courses, 2)
            multiply_student_choice = random.sample(students, 10)

            group = StudentGroup(
                name = random_num_student_group,
                educational_level = education_choice,
                courses = multiply_courses_choice,
                students = multiply_student_choice,
            )
            session.add(group)
            groups.append(group)

        await session.flush()

        # TODO: Костыль! Каждая новая группа перезаписывает StudentProfile.group_id. Нужно для колонок фильтрации в Admin. Стоит пересмотреть реализацию в будущем.
        # --- Присваивание студентам айди их группы ---
        for group in groups:
            update_group_ids(group)
            session.add(group)

        await session.commit()


if __name__ == "__main__":
    init()