from . import utils

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # --- Конфигурация приложения со значениями по умолчанию ---
    APP_PORT: int = 5000
    APP_HOST: str = "localhost"
    SECRETE_KEY: str

    # --- Конфигурация PostgreSQL ---
    PST_USER: str
    PST_PASSWORD: str
    PST_DATABASE: str

    PST_PORT: str = 5432
    PST_HOST: str = "localhost"

    def get_db_url(self) -> str:
        return f"postgresql+asyncpg://{self.PST_USER}:{self.PST_PASSWORD}@{self.PST_HOST}:{self.PST_PORT}/{self.PST_DATABASE}"

    class Config:
        env_prefix = "LMS_"
        env_file = utils.get_root_path() / ".env"


