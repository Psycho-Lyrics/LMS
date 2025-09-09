from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from src.lms.app.api.course_api import course_router
from src.lms.app.api.module_api import module_router
from src.lms.app.api.module_section_api import module_section_router
from src.lms.app.core.db_context import hello_from_db

fastapi_app = FastAPI()

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

fastapi_app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

fastapi_app.include_router(course_router)
fastapi_app.include_router(module_router)
fastapi_app.include_router(module_section_router)

async def init_main():
    await hello_from_db()
