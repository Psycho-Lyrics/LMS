from pydantic import BaseModel, ConfigDict

class CreateTestSchema(BaseModel):
    number: int
    model_config = ConfigDict(from_attributes=True)