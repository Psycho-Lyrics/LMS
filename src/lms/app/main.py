from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from src.lms.app.api.course_api import course_router

from src.lms.app.api.module_api import module_router
from src.lms.app.api.module_section_api import module_section_router
from src.lms.app.api.test_api import test_router
from src.lms.app.api.question_api import question_route


fastapi_app = FastAPI(
    title="API v1",
    description="The first version of the LMS API",
    docs_url="/docs",
    redoc_url="/redoc"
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


fastapi_app.include_router(course_router, prefix="/api/v1")
fastapi_app.include_router(module_router, prefix="/api/v1")
fastapi_app.include_router(module_section_router, prefix="/api/v1")
fastapi_app.include_router(test_router, prefix="/api/v1")
fastapi_app.include_router(question_route, prefix="/api/v1")
