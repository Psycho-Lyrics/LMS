from dotenv import load_dotenv
import os

load_dotenv()

class Settings:

    # --- Конфигурация приложения ---
    APP_PORT = os.getenv('APP_PORT')
    APP_HOST = os.getenv('APP_HOST')

    # --- Конфигурация PostgreSQL ---
    PST_PORT = os.getenv('PST_PORT')
    URL_DATABASE = os.getenv('URL_DATABASE')

