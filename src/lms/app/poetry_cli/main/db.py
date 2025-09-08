import logging

from typer import Typer
from src.lms.app.poetry_cli.alembic_cli import migrate_typer

db = Typer()
db.add_typer(migrate_typer)

if __name__ == '__main__':
    db()