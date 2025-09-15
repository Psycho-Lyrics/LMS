from pydantic import BaseModel, ConfigDict
from src.lms.app.schemas.section_schema import SectionSchema
from typing import List
from uuid import UUID

class CreateModuleSchema(BaseModel):
    name: str

class ModuleSchema(BaseModel):
    id: UUID
    name: str

    module_sections: List[SectionSchema]

    model_config = ConfigDict(from_attributes=True)

class ModuleSchemaWithoutNesting(BaseModel):
    id: UUID
    name: str
    model_config = ConfigDict(from_attributes=True)