from fastapi import FastAPI
from .core.db_context import create_table, hello_from_db

fastapi_app = FastAPI()

async def init_main():
    await create_table()
    await hello_from_db()
