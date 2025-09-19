import logging
import typer
import asyncio

from alembic import command
from alembic.config import Config

from src.lms.app.core.utils import get_root_path

logger = logging.getLogger("lms")


migrate_typer = typer.Typer()
alembic_ini_path = str(get_root_path() / "alembic.ini")
alembic_config = Config(alembic_ini_path)


# --- Точки входа ---
@migrate_typer.command()
def migrate(message: str = typer.Argument(default="auto", help="Set message for revision")):
    sync_alembic_migrate(message)

@migrate_typer.command()
def upgrade(revision: str = typer.Argument(default="head", help="Set revision for upgrade")):
    sync_alembic_upgrade(revision)


# --- Синхронные обёртки для функций-агрегаторов ---
def sync_alembic_migrate(message: str):
    asyncio.run(alembic_migrate(message))

def sync_alembic_upgrade(revision: str):
    asyncio.run(alembic_upgrade(revision))

# --- Функции-агрегаторы второго уровня ---
async def alembic_migrate(message: str):
    print("Генерация ревизии..")
    await asyncio.to_thread(
        command.revision,
        config=alembic_config,
        message=message,
        autogenerate=True,
    )

async def alembic_upgrade(revision: str):
    print("Закрепление ревизии..")
    await asyncio.to_thread(
        command.upgrade,
        config=alembic_config,
        revision=revision,
    )
