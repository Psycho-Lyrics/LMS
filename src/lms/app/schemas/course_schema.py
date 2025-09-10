from pydantic import BaseModel


class CreateCourseSchema(BaseModel):
    name: str
    description: str
    teacher_profile_id: str
    image_url: str

    class Config:
        from_attributes = True
