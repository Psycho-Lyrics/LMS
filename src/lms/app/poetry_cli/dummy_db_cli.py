import logging
import asyncio

import asyncpg

import typer

from alembic import command
from alembic.config import Config

from sqlalchemy import select, text

from src.lms.app.api.student_profile_api import student_profile_router
from src.lms.app.core.utils import get_root_path
from src.lms.app.models.users.teacher_profile import TeacherProfile
from src.lms.app.models.users.student_profile import StudentProfile
from src.lms.app.db.settings import async_engine, AsyncSessionLocal

logger = logging.getLogger("lms")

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


# --- Скрипты для генерации данных БД ---
async def create_all_profiles():
    async with AsyncSessionLocal() as session:
        for i in range(10):
            # Профили преподавателей
            teacher_profile = TeacherProfile()
            session.add(teacher_profile)

            # Профили студентов
            student_profile = StudentProfile()
            session.add(student_profile)

        await session.commit()


