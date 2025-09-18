import logging
import typer


from alembic import command
from alembic.config import Config

from src.lms.app.core.utils import get_root_path

logger = logging.getLogger("lms")


migrate_typer = typer.Typer()
alembic_ini_path = str(get_root_path() / "alembic.ini")
alembic_config = Config(alembic_ini_path)


# --- Функции-агрегаторы второго уровня ---
@migrate_typer.command()
def migrate(message: str = typer.Argument(default="auto", help="Set message for revision")):
    print("Генерация ревизии..")
    command.revision(
        config=alembic_config,
        message=message,
        autogenerate=True,
    )

@migrate_typer.command()
def upgrade(revision: str = typer.Argument(default="head", help="Set revision for upgrade")):
    print("Закрепление ревизии..")
    command.upgrade(
        config=alembic_config,
        revision=revision
    )
