from typing import List

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from starlette.status import HTTP_201_CREATED, HTTP_200_OK, HTTP_400_BAD_REQUEST
from src.lms.app.services.file_service import save_media_files, save_media_file, get_media_filepath
from src.lms.app.schemas.file_schema import FileResponseSchema
from src.lms.app.core.enums import BlockType

file_router = APIRouter(prefix="/files", tags=["files"])


@file_router.post("/", response_model=FileResponseSchema, status_code=HTTP_201_CREATED)
async def add_file (
        file: UploadFile = File(...),
        file_type: str = Form(...)
):
    try:
        file_type_enum = BlockType[file_type.upper()]
    except KeyError:
        raise HTTPException(
            status_code=HTTP_400_BAD_REQUEST,
            detail=f"Неверный тип вопроса. Доступные типы: {[q.value for q in BlockType]}"
        )
    return await save_media_file(file_type_enum, file)

@file_router.post("/all", response_model=List[FileResponseSchema], status_code=HTTP_201_CREATED)
async def add_files(
        files: List[UploadFile] = File(...),
        file_type: str = Form(...)
):
    try:
        file_type_enum = BlockType[file_type.upper()]
    except KeyError:
        raise HTTPException(
            status_code=HTTP_400_BAD_REQUEST,
            detail=f"Неверный тип вопроса. Доступные типы: {[q.value for q in BlockType]}"
        )
    return await save_media_files(file_type_enum, files)

@file_router.get("/filepath", response_model=FileResponseSchema, status_code=HTTP_200_OK)
async def get_filepath(
        file: UploadFile = File(...),
        file_type: str = Form(...)
):
    try:
        file_type_enum = BlockType[file_type.upper()]
    except KeyError:
        raise HTTPException(
            status_code=HTTP_400_BAD_REQUEST,
            detail=f"Неверный тип вопроса. Доступные типы: {[q.value for q in BlockType]}"
        )
    return await get_media_filepath(file_type_enum, file)