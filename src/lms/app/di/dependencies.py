from src.lms.app.repositories.question_option_repo import OptionRepo
from src.lms.app.repositories.student_group_repo import StudentGroupRepo
from src.lms.app.repositories.teacher_profile_repo import TeacherProfileRepo
from src.lms.app.repositories.test_repo import TestRepo
from src.lms.app.repositories.course_repo import CourseRepo
from src.lms.app.repositories.question_repo import QuestionRepo
from src.lms.app.repositories.module_repo import ModuleRepo
from src.lms.app.repositories.module_section_repo import ModuleSectionRepo
from src.lms.app.repositories.student_profile_repo import StudentProfileRepo

from src.lms.app.services.question_service import QuestionService
from src.lms.app.services.student_group_service import StudentGroupService
from src.lms.app.services.test_service import TestService
from src.lms.app.services.module_service import ModuleService
from src.lms.app.services.module_section_service import ModuleSectionService
from src.lms.app.services.question_option_service import OptionService
from src.lms.app.services.student_profile_service import StudentProfileService
from src.lms.app.services.teacher_profile_service import TeacherProfileService

import logging
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.lms.app.db.settings import AsyncSessionLocal
from src.lms.app.services.course_service import CourseService


logger = logging.getLogger("lms")

async def get_db():
    """
    Функция-зависимость. Создаёт локальную сессию с базой данных и закрывает её.
    """
    async with AsyncSessionLocal() as session:
        yield session
        await session.close()

# --- Depends для репозиториев ---

def get_course_repo(session: AsyncSession = Depends(get_db)) -> CourseRepo:
    return CourseRepo(session=session)

def get_module_repo(session: AsyncSession = Depends(get_db)) -> ModuleRepo:
    return ModuleRepo(session=session)

def get_module_section_repo(session: AsyncSession = Depends(get_db)) -> ModuleSectionRepo:
    return ModuleSectionRepo(session=session)

def get_test_repo(session: AsyncSession = Depends(get_db)) -> TestRepo:
    return TestRepo(session=session)

def get_teacher_profile_repo(session: AsyncSession = Depends(get_db)) -> TeacherProfileRepo:
    return TeacherProfileRepo(session)

def get_question_repo(session: AsyncSession = Depends(get_db)) -> QuestionRepo:
    return QuestionRepo(session)

def get_option_repo(session: AsyncSession = Depends(get_db)) -> OptionRepo:
    return OptionRepo(session)

def get_student_repo(session: AsyncSession = Depends(get_db)) -> StudentGroupRepo:
    return StudentGroupRepo(session)

def get_student_profile_repo(session: AsyncSession = Depends(get_db)) -> StudentProfileRepo:
    return StudentProfileRepo(session)

def get_student_group_repo(session: AsyncSession = Depends(get_db)) -> StudentGroupRepo:
    return StudentGroupRepo(session)


# --- Depends для сервисов ---

def get_course_service(course_repo: CourseRepo = Depends(get_course_repo),
                       teacher_profile_repo: TeacherProfileRepo = Depends(get_teacher_profile_repo),
                       student_group_repo: StudentGroupRepo = Depends(get_student_group_repo),
                       student_profile_repo: StudentProfileRepo = Depends(get_student_profile_repo)) -> CourseService:

    return CourseService(course_repo, teacher_profile_repo, student_group_repo, student_profile_repo)

def get_module_service(module_repo: ModuleRepo = Depends(get_module_repo),
                       course_repo: CourseRepo = Depends(get_course_repo)) -> ModuleService:
    return ModuleService(module_repo, course_repo)


def get_test_service(test_repo: TestRepo = Depends(get_test_repo),
                     module_repo: ModuleRepo = Depends(get_module_repo),
                     question_repo: QuestionRepo = Depends(get_question_repo)) -> TestService:
    return TestService(test_repo, module_repo, question_repo)

def get_module_section_service(module_section_repo: ModuleSectionRepo = Depends(get_module_section_repo),
                               module_repo: ModuleRepo = Depends(get_module_repo),
                               test_service: TestService = Depends(get_test_service)
                               ) -> ModuleSectionService:
    return ModuleSectionService(module_section_repo, module_repo, test_service)

def get_question_service(question_repo: QuestionRepo = Depends(get_question_repo),
                         test_repo: TestRepo = Depends(get_test_repo),
                         option_repo: OptionRepo = Depends(get_option_repo)) -> QuestionService:
    return QuestionService(question_repo, test_repo, option_repo)

def get_option_service(option_repo: OptionRepo = Depends(get_option_repo), question_repo: QuestionRepo = Depends(get_question_repo)) -> OptionService:
    return OptionService(option_repo, question_repo)

def get_student_group_service(student_repo: StudentGroupRepo = Depends(get_student_repo),
                              student_profile_repo: StudentProfileRepo = Depends(get_student_profile_repo)) -> StudentGroupService:
    return StudentGroupService(student_repo, student_profile_repo)

def get_student_profile_service(student_profile_repo: StudentProfileRepo = Depends(get_student_profile_repo)) -> StudentProfileService:
    return StudentProfileService(student_profile_repo)


# --- Сервисы профиля учителей ---
def get_teacher_profile_service(teacher_profile_repo: TeacherProfileRepo = Depends(get_teacher_profile_repo)) -> TeacherProfileService:
    return TeacherProfileService(teacher_profile_repo)