from pydantic import BaseModel, ConfigDict
from uuid import UUID

# Этот класс для отображения профиля, тут в дальнейшем будут поля с first name last name и т.д
class StudentProfileSchema(BaseModel):
    id: UUID
    model_config = ConfigDict(from_attributes=True, extra='ignore')

# Этот класс для добавления студента в группу
class AddStudentSchema(BaseModel):
    id: UUID
