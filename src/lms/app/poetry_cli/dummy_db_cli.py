import logging
import asyncio

import faker
import random

from typing import List

import typer

from alembic import command
from alembic.config import Config

from sqlalchemy import select, text

from src.lms.app.db.settings import async_engine, AsyncSessionLocal

from src.lms.app.core.utils import get_root_path
from src.lms.app.core.enums import CourseStatus

from src.lms.app.models.courses.course import Course
from src.lms.app.models.courses.module import Module

from src.lms.app.models.users.teacher_profile import TeacherProfile
from src.lms.app.models.users.student_profile import StudentProfile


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
    teacher_profiles = await create_all_profiles()
    courses = await create_courses(teacher_profiles)
    modules = await create_modules(courses)


# --- Скрипты для генерации данных БД ---
async def create_all_profiles():

    async with AsyncSessionLocal() as session:
        teacher_profiles = list()
        for _ in range(10):
            teacher_profile = TeacherProfile()
            student_profile = StudentProfile()

            session.add_all( [teacher_profile, student_profile] )
            teacher_profiles.append(teacher_profile)

        await session.commit()

    return teacher_profiles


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
                image_path = str(get_root_path() / "src" / "lms" / "dummy_static" / "Test.jpg"),
                status = status_choice,
                teacher_profile_id = teacher_choice.id,
                teacher_profile = teacher_choice
            )
            session.add(course)
            courses.append(course)

        await session.commit()
        return courses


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


