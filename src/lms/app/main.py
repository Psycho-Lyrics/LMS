from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from src.lms.app.api.course_api import course_router
from src.lms.app.api.module_api import module_router
from src.lms.app.api.module_section_api import module_section_router
from src.lms.app.core.db_context import hello_from_db

app_v1 = FastAPI(
    title="API v1",
    description="The first version of the LMS API",
    docs_url="/v1/docs",
    redoc_url="/v1/redoc"
)

app_v1.include_router(course_router)
app_v1.include_router(module_router)
app_v1.include_router(module_section_router)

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


fastapi_app.mount("/api/", app_v1)

async def init_main():
    await hello_from_db()
