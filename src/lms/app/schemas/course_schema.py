from pydantic import BaseModel

class CreateCourseSchema(BaseModel):
    name: str
    description: str
    image_url: str
    teacher_profile_id: str

    class Config:
        from_attributes = True

class CourseSchema(BaseModel):
    name: str
    description: str
    image_url: str
    class Config:
        from_attributes = True
