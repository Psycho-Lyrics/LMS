from .. db.settings import AsyncSessionLocal
from ..repositories.course_repo import CourseRepo
from fastapi import Depends
from sqlalchemy.orm import Session

from ..services.course_service import CourseService

async def get_db():
    """
    Функция-зависимость. Создаёт локальную сессию с базой данных и закрывает её.
    """
    try:
        async with AsyncSessionLocal() as session:
            return session
    finally:
        session.close()

def get_course_repo(session: Session = Depends(get_db)) -> CourseRepo:
    return CourseRepo(session=session)

def get_course_service(course_repo: CourseRepo = Depends(get_course_repo)) -> CourseService:
    return CourseService(course_repo=course_repo)

