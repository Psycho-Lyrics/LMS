import logging

from fastapi import Depends
from sqlalchemy.orm import Session

from src.lms.app.db.settings import AsyncSessionLocal
from src.lms.app.repositories.course_repo import CourseRepo
from src.lms.app.services.course_service import CourseService


logger = logging.getLogger("lms")


async def get_db():
    """
    Функция-зависимость. Создаёт локальную сессию с базой данных и закрывает её.
    """
    async with AsyncSessionLocal() as session:
        yield session
        await session.close()


def get_course_repo(session: Session = Depends(get_db)) -> CourseRepo:
    return CourseRepo(session=session)

def get_course_service(course_repo: CourseRepo = Depends(get_course_repo)) -> CourseService:
    return CourseService(course_repo=course_repo)

