from fastapi import FastAPI
from src.lms.app.api.course_api import course_router
from src.lms.app.core.db_context import hello_from_db

fastapi_app = FastAPI()
fastapi_app.include_router(course_router)

async def init_main():
    await hello_from_db()
