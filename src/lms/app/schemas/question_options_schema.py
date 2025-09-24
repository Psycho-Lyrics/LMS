from pydantic import BaseModel, ConfigDict


class CreateOptionSchema(BaseModel):
    name: str
    option_code: str

    model_config = ConfigDict(from_attributes=True, extra='ignore')