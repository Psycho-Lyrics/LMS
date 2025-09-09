from pydantic import BaseModel, Field
from src.lms.app.core.enums import ModuleSectionType


class CreateSectionSchema(BaseModel):
    title: str = Field(max_length=255)
    type: ModuleSectionType
    content: dict