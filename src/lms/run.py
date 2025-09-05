import uvicorn

from app.core.settings import Settings
from app.main import fastapi_app

# --- Инициализация конфигурации приложения ---
settings = Settings()

if __name__ == '__main__':
    uvicorn.run(
        app=fastapi_app,
        host=settings.APP_HOST,
        port=int(settings.APP_PORT)
    )
