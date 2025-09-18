import logging

from typer import Typer
from src.lms.app.poetry_cli.run_application_cli import run_app_typer

app = Typer()
app.add_typer(run_app_typer)

if __name__ == '__main__':
    app()