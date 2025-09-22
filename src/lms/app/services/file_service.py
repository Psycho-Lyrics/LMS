import mimetypes
import os
from typing import List

from fastapi import UploadFile, HTTPException
from fastapi.responses import FileResponse
from starlette.status import HTTP_400_BAD_REQUEST

from lms.app.schemas.file_schema import FileResponseSchema, DownloadFileSchema
from src.lms.app.core.enums import  BlockType
from src.lms.app.core.utils import save_file, get_static_path, delete_file, file_exist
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

def get_etc_path() -> Path:
    return get_static_path() / "etc"

PATH_FACTORY = {
    BlockType.VIDEO: get_video_path,
    BlockType.IMAGE: get_image_path,
    BlockType.AUDIO: get_audio_path,
    BlockType.FILE: get_file_path
}

BASE_DIR = Path(__file__).resolve().parent.parent.parent

""" Метод для сохранения списка файлов разных типов """

async def save_media_files(files: List[UploadFile]):
    # Определяем функцию для отображения пути в зависимости от типа файла

    # Массив для хранения маршрутов файлов
    file_path = []

    # Проходимся по списку предоставленных файлов
    for f in files:
        file_type = f.content_type.split("/")[0]
        file_format = f.content_type.split("/")[1]
        try:
            file_type_enum = BlockType[file_type.upper()]
        except KeyError:
            raise HTTPException(
                status_code=HTTP_400_BAD_REQUEST,
                detail=f"Неверный тип вопроса. Доступные типы: {[q.value for q in BlockType]}"
            )

        path_getter_function = PATH_FACTORY.get(file_type_enum)
        current_media_path = str(path_getter_function())

        files = [f]

        list_current_media_path = await save_file(files, current_media_path, file_format)

        file_path.append(list_current_media_path[0])

    serialized_response = [{"file_path": fp} for fp in file_path]

    return serialized_response

""" Метод для сохранения файла """

async def save_media_file(file_type: BlockType | str, file: UploadFile, file_format):

    # Определяем функцию для отображения пути в зависимости от типа файла
    path_getter_function = PATH_FACTORY.get(file_type)

    if not path_getter_function:
        path_getter_function = get_etc_path

    if not file:
        raise HTTPException(400, "Не был предоставлен файл для сохранения")

    current_media_path = str(path_getter_function())

    files = [file]

    list_current_media_path = await save_file(files, current_media_path, file_format)

    path_obj = Path(list_current_media_path[0])

    # Выбираем нужные части пути
    result_path = Path(*path_obj.parts[-3:])

    return {"file_path": str(result_path)}

async def delete_file_by_filepath(filepath : FileResponseSchema):
    full_path = os.path.join(BASE_DIR, filepath.file_path) # Формируем полный путь к файлу

    if not await file_exist(full_path):
        raise HTTPException(404, f"Файл не найден по указанному маршруту: {filepath.file_path}")

    try:
        await delete_file(full_path)
    except FileNotFoundError as e:
        raise HTTPException(400,  f"Ошибка при удалении файла: {str(e)}")
    return {"message": "Файл успешно удален"}

""" Метод для отображения пути файла, по которому он будет сохранятся """

async def get_media_filepath(file_type: BlockType, file: UploadFile):
    path_getter_function = PATH_FACTORY.get(file_type)
    current_media_path = str(path_getter_function())


    full_path = Path(current_media_path) / file.filename

    if not await file_exist(full_path):
        raise HTTPException(404, f"Файл не найден по указанному маршруту: {full_path}")

    return {"file_path": str(full_path)}

""" Метод для отображения самого файла, для его скачивания """
async def get_file(filepath: DownloadFileSchema):
    full_path = os.path.join(BASE_DIR, filepath.file_path)

    if not await file_exist(full_path):
        raise HTTPException(404, f"Файл не найден по указанному маршруту: {filepath.file_path}")

    media_type, encoding = mimetypes.guess_type(full_path)

    return FileResponse(path=full_path, filename=filepath.file_name, media_type=media_type)