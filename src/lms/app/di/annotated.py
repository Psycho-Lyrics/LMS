from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session

from src.lms.app.di.dependencies import get_student_group_service, get_student_profile_service
from src.lms.app.services.question_service import QuestionService
from src.lms.app.services.student_group_service import StudentGroupService
from src.lms.app.services.student_profile_service import StudentProfileService
from src.lms.app.services.test_service import TestService
from src.lms.app.di.dependencies import (
    get_db, get_course_service, get_module_service, get_module_section_service,
    get_test_service, get_question_service, get_option_service,
    get_teacher_profile_service
)
from src.lms.app.services.teacher_profile_service import TeacherProfileService

from src.lms.app.services.course_service import CourseService
from src.lms.app.services.module_service import ModuleService
from src.lms.app.services.module_section_service import ModuleSectionService
from src.lms.app.services.question_option_service import OptionService

AsyncLocalSession = Annotated[Session, Depends(get_db)]

CourseServiceAnnotation = Annotated[CourseService, Depends(get_course_service)]

ModuleServiceAnnotation = Annotated[ModuleService, Depends(get_module_service)]
ModuleSectionServiceAnnotation = Annotated[ModuleSectionService, Depends(get_module_section_service)]

TestServiceAnnotation = Annotated[TestService, Depends(get_test_service)]
QuestionServiceAnnotation = Annotated[QuestionService, Depends(get_question_service)]
OptionServiceAnnotation = Annotated[OptionService, Depends(get_option_service)]

StudentGroupServiceAnnotation = Annotated[StudentGroupService, Depends(get_student_group_service)]
StudentProfileAnnotation = Annotated[StudentProfileService, Depends(get_student_profile_service)]

TeacherProfileAnnotation = Annotated[TeacherProfileService, Depends(get_teacher_profile_service)]