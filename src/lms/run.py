import asyncio
import uvicorn

from app.core.settings import Settings
from app.main import fastapi_app, init_main

# --- Инициализация конфигурации приложения ---
settings = Settings()

if __name__ == '__main__':
    asyncio.run(init_main())

    uvicorn.run(
        app=fastapi_app,
        host=settings.APP_HOST,
        port=settings.APP_PORT
    )
