from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from src.lms.app.core.settings import Settings

settings = Settings()

async_engine = create_async_engine(url=settings.get_db_url(), echo=True)
AsyncSessionLocal = async_sessionmaker(async_engine, expire_on_commit=False)

