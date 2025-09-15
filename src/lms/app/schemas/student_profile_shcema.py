from pydantic import BaseModel
from uuid import UUID

# Этот класс для отображения профиля, тут в дальнейшем будут поля с first name last name и т.д
class StudentProfileSchema(BaseModel):
    id: UUID

# Этот класс для добавления студента в группу
class AddStudentSchema(BaseModel):
    id: UUID
