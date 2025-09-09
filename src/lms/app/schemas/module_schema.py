from pydantic import BaseModel, ConfigDict
from uuid import UUID

class CreateModuleSchema(BaseModel):
    name: str

class ModuleSchema(BaseModel):
    id: UUID
    name: str

    model_config = ConfigDict(from_attributes=True)