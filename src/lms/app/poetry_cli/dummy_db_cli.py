import logging
import asyncio

import faker
import random

import typer

from alembic import command
from alembic.config import Config

from sqlalchemy import select, text

from src.lms.app.db.settings import async_engine, AsyncSessionLocal

from src.lms.app.core.utils import get_root_path
from src.lms.app.core.enums import CourseStatus

from src.lms.app.models.courses.course import Course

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
    await create_all_profiles()
    await create_courses()


# --- Скрипты для генерации данных БД ---
async def create_all_profiles():

    async with AsyncSessionLocal() as session:
        teacher_profiles = list()
        for i in range(10):
            teacher_profile = TeacherProfile()
            student_profile = StudentProfile()

            session.add_all(teacher_profile, student_profile)
            teacher_profiles.append(teacher_profile)

        await session.commit()

    return teacher_profiles


async def create_courses(teacher_profile_ids: list):
    async with AsyncSessionLocal() as session:
        for i in range(5):
            status_choice = random.choice(list(CourseStatus))
            teacher_choice = random.choice(teacher_profile_ids)
            course = Course(
                name=faker.name(),
                description=faker.text(),
                image_path = get_root_path() / "src" / "lms" / "dummy_static" / "Test.jpg",
                status = status_choice,
                teacher_profile_ids = teacher_choice
            )