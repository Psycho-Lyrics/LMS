import asyncio
import platform

if platform.system() == "Windows":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from fastapi import FastAPI
from src.lms.app.api.course_api import course_router
from src.lms.app.core.db_context import create_schemas, hello_from_db


fastapi_app = FastAPI()
fastapi_app.include_router(course_router)

async def init_main():
    await create_schemas()
    await hello_from_db()
