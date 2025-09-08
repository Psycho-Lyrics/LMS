import logging
import typer

from src.lms.run import main
from . import alembic_cli

from src.lms.app.core.utils import get_root_path


run_app_typer = typer.Typer()
logger = logging.getLogger("lms")

@run_app_typer.command()
def start(migration: bool = False):
    logger.info("Запуск LMS")

    if migration:
        alembic_cli.migrate()
        alembic_cli.upgrade()

    logger.info(migration)
    main()
