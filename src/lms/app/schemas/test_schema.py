from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CreateTestSchema(BaseModel):
    title: str = Field(max_length=255)
    model_config = ConfigDict(from_attributes=True)


class TestSchema(BaseModel):
    id: UUID
    title: str = Field(max_length=255)
    model_config = ConfigDict(from_attributes=True)