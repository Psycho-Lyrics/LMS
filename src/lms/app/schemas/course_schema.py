from fastapi import UploadFile
from pydantic import BaseModel, ConfigDict
from typing import List
from src.lms.app.schemas.module_schema import ModuleSchema
from uuid import UUID


class InputCreateCourseSchema(BaseModel):
    name: str
    description: str
    image_path: str
    teacher_profile_id: UUID
    model_config = ConfigDict(from_attributes=True)


class CourseSchema(BaseModel):
    id: UUID
    name: str
    description: str
    teacher_profile_id: UUID

    model_config = ConfigDict(from_attributes=True)


class CourseSchemaById(BaseModel):
    name: str
    description: str

    modules: List[ModuleSchema]

    model_config = ConfigDict(from_attributes=True)

class UpdateCourseSchema(BaseModel):
    name: str | None
    description: str | None
    image: UploadFile | None
    image_path: str | None

