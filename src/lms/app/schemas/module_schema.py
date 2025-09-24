from pydantic import BaseModel, ConfigDict
from src.lms.app.schemas.section_schema import SectionSchema
from typing import List, Optional
from uuid import UUID

class InputCreateModuleSchema(BaseModel):
    name: str

class OutputCreateModuleSchema(BaseModel):
    id: UUID
    name: str
    module_sections: List | None

    model_config = ConfigDict(from_attributes=True)

class ModuleSchema(BaseModel):
    id: UUID
    name: str

    module_sections: List[SectionSchema]
    tests: Optional[List[SectionSchema]] = None
    model_config = ConfigDict(from_attributes=True)

class ModuleSchemaWithoutNesting(BaseModel):
    id: UUID
    name: str
    model_config = ConfigDict(from_attributes=True)