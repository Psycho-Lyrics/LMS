import asyncio
import uvicorn

from src.lms.app.core.settings import Settings
from src.lms.app.core.log_configs import LogSetup
from src.lms.app.main import fastapi_app, init_main

# --- Инициализация конфигурации приложения ---
settings = Settings()
Log_setup = LogSetup()

def main():
    asyncio.run(init_main())

    uvicorn.run(
        app=fastapi_app,
        host=settings.APP_HOST,
        port=settings.APP_PORT
    )

if __name__ == "__main__":
    main()
