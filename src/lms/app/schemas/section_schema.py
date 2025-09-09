from pydantic import BaseModel, Field, ConfigDict
from src.lms.app.core.enums import ModuleSectionType
from uuid import UUID

class CreateSectionSchema(BaseModel):
    title: str = Field(max_length=255)
    type: ModuleSectionType
    content: dict

    model_config = ConfigDict(from_attributes=True)

class SectionSchema(BaseModel):
    id: UUID
    title: str = Field(max_length=255)
    type: ModuleSectionType
    content: dict

    model_config = ConfigDict(from_attributes=True)