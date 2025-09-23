from typing import List
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from src.lms.app.core.enums import ModuleSectionType


class CreateTestSchema(BaseModel):
    title: str = Field(max_length=255)
    model_config = ConfigDict(from_attributes=True)


class TestSchema(BaseModel):
    id: UUID
    title: str = Field(max_length=255)
    type: ModuleSectionType
    model_config = ConfigDict(from_attributes=True)

class TestWithQuestionsSchema(BaseModel):
    id: UUID
    title: str = Field(max_length=255)
    type: ModuleSectionType
    content: List[dict]

    model_config = ConfigDict(from_attributes=True)