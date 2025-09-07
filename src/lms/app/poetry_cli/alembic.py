import subprocess
import logging

from .. core.utils import get_root_path

logger = logging.getLogger("lms")


def alembic_migrate():
    migrate = subprocess.run(
        ["poetry", "run", "alembic", "revision", "--autogenerate"],
        cwd=get_root_path(),
        text=True
    )

    if migrate.returncode != 0:
        print(migrate.stdout)
        logger.error(migrate.stderr)

    else:
        print(migrate.stdout)
        logger.debug(migrate.stdout)


def alembic_upgrade():
    upgrade = subprocess.run(
        ["poetry", "run", "alembic", "upgrade", "head"],
        cwd=get_root_path(),
        text=True
    )

    if upgrade.returncode != 0:
        print(upgrade.stderr)
        logger.error(upgrade.stderr)

    else:
        print(upgrade.stdout)
        logger.debug(upgrade.stdout)