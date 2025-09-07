from pydantic import BaseModel

class CreateCourseSchema(BaseModel):
    name: str
    description: str

    class Config:
        from_attributes = True