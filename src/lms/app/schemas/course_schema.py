from pydantic import BaseModel
from uuid import UUID


class CreateCourseSchema(BaseModel):
    name: str
    description: str
    image_url: str
    teacher_profile_id: str

    class Config:
        from_attributes = True

class CourseSchema(BaseModel):
    id: UUID
    name: str
    description: str
    image_url: str

    class Config:
        from_attributes = True
