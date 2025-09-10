from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models import TeacherProfile


class TeacherProfileRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(TeacherProfile, session)