from pydantic import BaseModel, ConfigDict
from uuid import UUID


class CreateCourseSchema(BaseModel):
    name: str
    description: str
    image_url: str
    teacher_profile_id: str

    model_config = ConfigDict(from_attributes=True)

class CourseSchema(BaseModel):
    id: UUID
    name: str
    description: str
    image_url: str

    model_config = ConfigDict(from_attributes=True)