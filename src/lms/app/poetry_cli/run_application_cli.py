import logging
import typer

from src.lms.run import main
from src.lms.app.poetry_cli import alembic_cli


run_app_typer = typer.Typer()
logger = logging.getLogger("lms")

@run_app_typer.command()
def start(
        migration: bool = typer.Option(default=False),
        reload: bool = typer.Option(default=False),
):
    logger.info("Запуск LMS..")

    if migration:
        alembic_cli.sync_alembic_migrate(message="Auto")
        alembic_cli.sync_alembic_upgrade(revision="head")

    main(reload=reload)

