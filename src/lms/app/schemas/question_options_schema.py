from pydantic import BaseModel, ConfigDict


class CreateOptionSchema(BaseModel):
    name: str
    option_code: str

    model_config = ConfigDict(from_attributes=True, extra='ignore')


class OptionsSchema(BaseModel):
    name: str | None
    option_code: str | None
    correct: bool | None

    model_config = ConfigDict(from_attributes=True, extra='ignore')
