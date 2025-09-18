from typing import List

from fastapi import UploadFile, HTTPException
from src.lms.app.core.enums import  BlockType
from src.lms.app.core.utils import save_file, get_static_path
from pathlib import Path

# ------ Определение фабрики для создания путей для разных типов файлов------

def get_video_path() -> Path:
    return get_static_path() / "videos"

def get_image_path() -> Path:
    return get_static_path() / "images"

def get_file_path() -> Path:
    return get_static_path() / "files"

def get_audio_path() -> Path:
    return get_static_path() / "audios"

PATH_FACTORY = {
    BlockType.VIDEO: get_video_path,
    BlockType.IMAGE: get_image_path,
    BlockType.AUDIO: get_audio_path,
    BlockType.FILE: get_file_path
}

""" Метод для сохранения списка файлов одного типа """

async def save_media_files(file_type: BlockType, files: List[UploadFile]):
    # Определяем функцию для отображения пути в зависимости от типа файла
    path_getter_function = PATH_FACTORY.get(file_type)
    current_media_path = str(path_getter_function())

    file_path = await save_file(files, current_media_path)

    serialized_response = [{"file_path": fp} for fp in file_path]

    return serialized_response

""" Метод для сохранения файла """

async def save_media_file(file_type: BlockType, file):

    # Определяем функцию для отображения пути в зависимости от типа файла
    path_getter_function = PATH_FACTORY.get(file_type)

    if not file:
        raise HTTPException(400, "Не был предоставлен файл для сохранения")

    current_media_path = str(path_getter_function())

    files = [file]

    await save_file(files, current_media_path)

    return {"file_path": current_media_path}

""" Метод для отображения пути файла, по которому он будет сохранятся """

async def get_media_filepath(file_type: BlockType, file: UploadFile):
    path_getter_function = PATH_FACTORY.get(file_type)
    current_media_path = str(path_getter_function())

    filepath = Path(current_media_path) / file.filename

    return {"file_path": str(filepath)}