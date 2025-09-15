from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models.users.student_profile import StudentProfile

class StudentProfileRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(StudentProfile, session)