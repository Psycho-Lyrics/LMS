from pydantic import BaseModel

class CreateOptionSchema(BaseModel):
    name: str
    option_code: str
