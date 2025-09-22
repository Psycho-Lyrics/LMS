import os
import logging
import uuid
import aiofiles
import aiofiles.os
from typing import List
from pathlib import Path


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


def init_make_static_dirs():
    logger.debug(f"Создание каталогов статики..")

    # --- Маршруты ---
    course_images_path = get_static_path() / "courses" / "images"
    course_videos_path = get_static_path() / "courses" / "videos"
    modules_path = get_static_path() / "modules"
    images_path = get_static_path() / "images"
    videos_path = get_static_path() / "videos"
    audios_path = get_static_path() / "audios"
    files_path = get_static_path() / "audios"
    etc_path = get_static_path() / "etc"

    # --- Каталоги статики ---
    os.makedirs(course_images_path, exist_ok=True)
    os.makedirs(course_videos_path, exist_ok=True)
    os.makedirs(modules_path, exist_ok=True)
    os.makedirs(images_path, exist_ok=True)
    os.makedirs(videos_path, exist_ok=True)
    os.makedirs(audios_path, exist_ok=True)
    os.makedirs(files_path, exist_ok=True)
    os.makedirs(etc_path, exist_ok=True)


async def custom_make_static_dir(path):
    os.makedirs(path, exist_ok=True)

async def file_exist(file_path, file=None) -> bool:
    if file:
        path = Path(file_path) / file.filename

        return path.exists()

    path = Path(file_path)
    return path.exists()


async def save_file(files: list, path: str, file_type=None) -> List[str]:
    results_path = list()
    path = Path(path)

    # --- Производит запись файла/файлов---
    for file in files:
        content = await file.read()

        if file_type:
            # Генерируем случайное имя в формате uuid для нового файла
            file_path = path / (str(uuid.uuid4()) + "." + file_type)
        else:
            file_path = path / file.filename

        async with aiofiles.open(str(file_path), "wb") as f:
            await f.write(content)
            results_path.append(str(file_path))

    return results_path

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

