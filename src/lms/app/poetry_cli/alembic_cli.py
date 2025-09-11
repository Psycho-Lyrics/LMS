import subprocess
import logging
import typer

from src.lms.app.core.utils import get_root_path


logger = logging.getLogger("lms")
migrate_typer = typer.Typer()


@migrate_typer.command()
def migrate(
        message: str = typer.Argument("", help="Set message for migration"),
):
    logger.info("Генерация миграции...")
    command = ["poetry", "run", "alembic", "revision", "--autogenerate"]

    if message:
        command.extend(["-m", message])

    result = subprocess.run(
        command,
        cwd=get_root_path(),
        text=True
    )

    if result.returncode != 0:
        print(result.stdout)
        logger.error(result.stderr)

    else:
        print(result.stdout)
        logger.debug(result.stdout)


@migrate_typer.command()
def upgrade():

    logger.info("Закрепление миграции...")

    result = subprocess.run(
        ["poetry", "run", "alembic", "upgrade", "head"],
        cwd=get_root_path(),
        text=True
    )

    if result.returncode != 0:
        print(result.stderr)
        logger.error(result.stderr)

    else:
        print(result.stdout)
        logger.debug(result.stdout)
