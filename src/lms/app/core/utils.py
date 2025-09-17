import os
import logging
import uuid
import aiofiles
import aiofiles.os
from pathlib import Path

from fastapi import UploadFile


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
    course_videos_path = get_static_path() / "courses" / "videos"

    # --- Каталоги статики ---
    os.makedirs(course_images_path, exist_ok=True)
    os.makedirs(course_videos_path, exist_ok=True)


async def save_file(file: UploadFile, file_path: str):
    # --- Запись файла в файловую структуру ОС ---
    content = await file.read()
    async with aiofiles.open(file_path, "wb") as f:
        await f.write(content)

    return file_path

async def delete_file(file_path: str):
    try:
        await aiofiles.os.remove(file_path)
    except FileNotFoundError:
        logger.error(f"Файл {file_path} не найден")

def is_valid_uuid(val):
    try:
        uuid.UUID(str(val))
        return True
    except ValueError:
        return False
