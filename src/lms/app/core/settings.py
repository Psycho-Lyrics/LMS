from . import utils

from pydantic_settings import BaseSettings
from pydantic import PostgresDsn, Field


class Settings(BaseSettings):

    URL_DATABASE: PostgresDsn
    SECRET_KEY: str = Field(min_length=20)

    # --- Конфигурация приложения со значениями по умолчанию ---
    APP_PORT: int = 5000
    APP_HOST: str = "localhost"

    # --- Конфигурация PostgreSQL ---
    PST_PORT: int = 5432
    PST_HOST: str = "localhost"

    class Config:
        env_prefix = "LMS_"
        env_file = utils.get_root_path() / ".env"

