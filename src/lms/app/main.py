from fastapi import FastAPI
from fastapi_pagination import add_pagination
from starlette import status
from starlette.middleware.cors import CORSMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from src.lms.app.admin.admin_views import StudentGroupAdmin
from src.lms.app.admin.auth import AdminAuth
from src.lms.app.core.settings import Settings
from src.lms.app.api.student_profile_api import student_profile_router
from src.lms.app.api.teacher_profile_api import teacher_profile_router
from src.lms.app.api.course_api import course_router
from fastapi.staticfiles import StaticFiles
from src.lms.app.api.module_api import module_router
from src.lms.app.api.module_section_api import module_section_router
from src.lms.app.api.question_option_api import option_router
from src.lms.app.api.student_group_api import student_group_router
from src.lms.app.api.file_api import file_router
from src.lms.app.api.test_api import test_router
from src.lms.app.api.question_api import question_route
from src.lms.app.core.utils import get_static_path
from sqladmin import Admin
from src.lms.app.core.db_context import async_engine

fastapi_app = FastAPI(
    title="API v1",
    description="The first version of the LMS API",
    docs_url="/docs",
    redoc_url="/redoc"
)

settings = Settings()

@fastapi_app.exception_handler(Exception)
async def universal_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": f"Внутренняя ошибка сервера: {exc}"}
    )

origins = [
    "http://localhost:8080",
    "http://localhost:8000",
    "http://localhost:5000"
]

fastapi_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"]
)

fastapi_app.mount("/static", StaticFiles(directory=get_static_path()), name="static")

fastapi_app.include_router(option_router, prefix="/api/v1")
fastapi_app.include_router(course_router, prefix="/api/v1")
fastapi_app.include_router(module_router, prefix="/api/v1")
fastapi_app.include_router(module_section_router, prefix="/api/v1")
fastapi_app.include_router(test_router, prefix="/api/v1")
fastapi_app.include_router(question_route, prefix="/api/v1")
fastapi_app.include_router(student_group_router, prefix="/api/v1")
fastapi_app.include_router(student_profile_router, prefix="/api/v1")
fastapi_app.include_router(file_router, prefix="/api/v1")
fastapi_app.include_router(teacher_profile_router, prefix="/api/v1")

# --- Настройка пагинации в приложении ---
add_pagination(fastapi_app)

# ---- Настройка админ панели ----
from src.lms.app.admin.admin_views import (StudentProfileAdmin, TeacherProfileAdmin,
                                           CoursesAdmin, ModulesAdmin, ModuleSectionsAdmin)

# ---- Настройка авторизации для админ панели ----
authentication_backend = AdminAuth(secret_key=settings.SECRETE_KEY)

# ---- Настройка Вью моделей для отображения в интерфейсе админ панели ----
admin = Admin(app=fastapi_app, engine=async_engine, authentication_backend=authentication_backend)
admin.add_view(StudentProfileAdmin)
admin.add_view(TeacherProfileAdmin)

admin.add_view(StudentGroupAdmin)

admin.add_view(CoursesAdmin)
admin.add_view(ModulesAdmin)
admin.add_view(ModuleSectionsAdmin)