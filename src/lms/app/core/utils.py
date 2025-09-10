import os
import logging

from pathlib import Path
import uuid


logger = logging.getLogger("lms")


def get_root_path():
    """
    Возвращает корневой каталог проекта: LMS
    """
    return Path(__file__).parent.parent.parent.parent.parent


def get_static_path():
    """
    Возвращает маршрут к каталогу статики
    """
    return get_root_path() / "src" / "lms" / "static"


def make_static_dirs():
    logger.debug(f"Создание каталогов статики..")

    # --- Маршруты ---
    course_images_path = get_static_path() / "courses" / "images"

    # --- Каталоги статики ---
    os.makedirs(course_images_path, exist_ok=True)


def is_valid_uuid(val):
    try:
        uuid.UUID(str(val))
        return True
    except ValueError:
        return False
