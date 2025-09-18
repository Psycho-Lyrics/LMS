import logging

from typer import Typer

from src.lms.app.poetry_cli.alembic_cli import migrate_typer

alembic = Typer()
alembic.add_typer(migrate_typer)

if __name__ == '__main__':
    alembic()