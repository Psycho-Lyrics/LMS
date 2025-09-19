import logging

from typer import Typer

from src.lms.app.poetry_cli.dummy_db_cli import dummy_db_typer

db = Typer()
db.add_typer(dummy_db_typer)

if __name__ == '__main__':
    db()