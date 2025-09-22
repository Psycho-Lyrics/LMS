from typing import List

from fastapi import APIRouter, UploadFile, File
from starlette.status import HTTP_201_CREATED, HTTP_200_OK
from src.lms.app.services.file_service import save_media_files, save_media_file, delete_file_by_filepath, get_file
from src.lms.app.schemas.common_schema import ResponseMessage
from src.lms.app.schemas.file_schema import FileResponseSchema, DownloadFileSchema
from src.lms.app.core.enums import BlockType

file_router = APIRouter(prefix="/files", tags=["files"])


@file_router.post("/", response_model=FileResponseSchema, status_code=HTTP_201_CREATED)
async def add_file (
        file: UploadFile = File(...),
):
    file_type = file.content_type.split("/")[0]
    file_format = file.content_type.split("/")[1]

    # --- Проверка на существование типа файл, если такого типа не предусмотрено, то файл будет помещён в папку etc ---
    try:
        file_type_enum = BlockType[file_type.upper()]
    except KeyError:
        file_type_enum = "etc"

    return await save_media_file(file_type_enum, file, file_format)

@file_router.delete("/", response_model=ResponseMessage, status_code=HTTP_200_OK)
async def delete_file(filepath : FileResponseSchema):
    return await delete_file_by_filepath(filepath)

@file_router.post("/all", response_model=List[FileResponseSchema], status_code=HTTP_201_CREATED)
async def add_files(
        files: List[UploadFile] = File(...)
):
    return await save_media_files(files)

@file_router.get("/filepath", response_model=FileResponseSchema, status_code=HTTP_200_OK)
async def get_filepath(
        file: UploadFile = File(...)
):
    file_type = file.content_type.split("/")[0]
    file_format = file.content_type.split("/")[1]

    # --- Проверка на существование типа файл, если такого типа не предусмотрено, то файл будет помещён в папку etc ---
    try:
        file_type_enum = BlockType[file_type.upper()]
    except KeyError:
        file_type_enum = "etc"

    return await save_media_file(file_type_enum, file, file_format)

@file_router.post("/download", status_code=HTTP_200_OK)
async def delete_file(filepath: DownloadFileSchema):
    return await get_file(filepath)