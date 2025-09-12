from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models import StudentGroup

class StudentGroupRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(StudentGroup, session)