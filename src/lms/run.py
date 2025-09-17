import uvicorn

from src.lms.app.core.settings import Settings
from src.lms.app.core.log_configs import LogSetup
from src.lms.app.core.utils import init_make_static_dirs

# --- Инициализация конфигурации приложения ---
settings = Settings()
Log_setup = LogSetup()

def main(reload: bool):
    init_make_static_dirs()

    uvicorn.run(
        app="src.lms.app.main:fastapi_app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=reload,
        reload_dirs=["src/"],
        reload_excludes=["*.log", "*.tmp", "__pycache__"]
    )

if __name__ == "__main__":
    main(reload=False)
