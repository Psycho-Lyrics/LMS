import logging
import typer

from src.lms.run import main
from . import alembic_cli


run_app_typer = typer.Typer()
logger = logging.getLogger("lms")

@run_app_typer.command()
def start(migration: bool = False, reload: bool = False):
    logger.info("Запуск LMS..")

    if migration:
        alembic_cli.migrate(message="Auto")
        alembic_cli.upgrade()

    main(reload)
