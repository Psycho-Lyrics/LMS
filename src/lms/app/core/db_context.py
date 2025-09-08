import sqlalchemy.schema

from sqlalchemy import text
from ..db.settings import async_engine
from ..db.settings import AsyncSessionLocal


async def hello_from_db():
    async with AsyncSessionLocal() as session:
        stmt = text("SELECT 'Hello World'")
        result = await session.execute(stmt)
        print(f"Результат запроса: {result.first()}")