from .base_repo import BaseRepo
from ..models import Course

class CourseRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(Course, session)


