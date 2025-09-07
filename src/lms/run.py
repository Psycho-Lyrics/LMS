import uvicorn

from app.core.settings import Settings
from app.core.log_configs import LogSetup
from app.main import fastapi_app

# --- Инициализация конфигурации приложения ---
settings = Settings()
Log_setup = LogSetup()

if __name__ == '__main__':
    uvicorn.run(
        app=fastapi_app,
        host=settings.APP_HOST,
        port=settings.APP_PORT
    )
