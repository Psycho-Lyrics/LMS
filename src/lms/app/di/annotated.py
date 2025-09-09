from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from .dependencies import get_db, get_course_service, get_module_service
from ..services.course_service import CourseService
from ..services.module_service import ModuleService

AsyncLocalSession = Annotated[Session, Depends(get_db)]
CourseServiceAnnotation = Annotated[CourseService, Depends(get_course_service)]
ModuleServiceAnnotation = Annotated[ModuleService, Depends(get_module_service)]
