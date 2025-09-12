from pydantic import BaseModel, ConfigDict
from src.lms.app.core.enums import EducationalLevel

class CreateStudentGroupSchema(BaseModel):
    name: str
    educational_level: EducationalLevel

class StudentGroupSchema(BaseModel):
    name: str
    educational_level: EducationalLevel

    model_config = ConfigDict(from_attributes=True, extra='ignore')