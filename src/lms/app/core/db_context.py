import sqlalchemy.schema

from sqlalchemy import text
from ..db.settings import async_engine
from ..models import Base
from ..db.settings import AsyncSessionLocal


async def create_schemas() -> None:
    schemas = [
        'courses',
        'users',
        'assessments',
        'academic'
    ]

    async with async_engine.begin() as conn:
        for schema in schemas:
            schema_exists = await conn.run_sync(
                conn.dialect.has_schema, schema
            )
            if not schema_exists:
                await conn.execute(sqlalchemy.schema.CreateSchema(schema))


async def hello_from_db():
    async with AsyncSessionLocal() as session:
        stmt = text("SELECT 'Hello World'")
        result = await session.execute(stmt)
        print(f"Результат запроса: {result.first()}")