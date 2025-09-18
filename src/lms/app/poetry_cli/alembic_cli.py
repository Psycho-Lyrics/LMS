import subprocess
import logging
from traceback import print_tb

import typer

from src.lms.app.core.utils import get_root_path


logger = logging.getLogger("lms")
migrate_typer = typer.Typer()


@migrate_typer.command()
def migrate(
        message: str = typer.Argument("auto", help="Set message for migration"),
):
    # --- Закрепление последней существующей ревизии ---
    print("Проверка присутствия ревизий..")
    command = ["poetry", "run", "alembic", "stamp", "head"]
    result = subprocess.run(command, cwd=get_root_path(), text=True)

    if result.returncode != 0:
        print(result.stderr)
    else:
        print(result.stdout)

    # --- Генерация миграции ---
    print("Генерация миграции...")
    command = ["poetry", "run", "alembic", "revision", "--autogenerate"]
    if message:
        command.extend(["-m", message])

    result = subprocess.run(
        command,
        cwd=get_root_path(),
        text=True
    )
    if result.returncode != 0:
        print(result.stderr)
    else:
        print(result.stdout)


@migrate_typer.command()
def upgrade():

    print("Закрепление миграции...")

    result = subprocess.run(
        ["poetry", "run", "alembic", "upgrade", "head"],
        cwd=get_root_path(),
        text=True
    )
    if result.returncode != 0:
        print(result.stderr)
    else:
        print(result.stdout)
