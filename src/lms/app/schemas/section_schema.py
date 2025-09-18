from typing import List

from pydantic import BaseModel, Field, ConfigDict
from src.lms.app.core.enums import ModuleSectionType, BlockType
from uuid import UUID

class CreateSectionSchema(BaseModel):
    title: str = Field(max_length=255)
    type: ModuleSectionType

    model_config = ConfigDict(from_attributes=True)

class SectionSchema(BaseModel):
    id: UUID
    title: str = Field(max_length=255)
    type: ModuleSectionType

    model_config = ConfigDict(from_attributes=True)

class ModuleSectionContentData(BaseModel):
    type: BlockType
    content: dict | List[dict]

    model_config = ConfigDict(from_attributes=True)
