# Асинхронный сервис для организации дистанционного обучения
## Архитектура приложения - слоистая:
```powershell
LMS/
├── .venv/
├── migration/                      # Каталог Alembic. Хранит версии
├── src/
│   ├── lms/
│   │   ├── app/
│   │   │   ├── api/
│   │   │   ├── core/               # Конфигурация, утилиты, логеры...
│   │   │   │    ├── __init.py__
│   │   │   │    ├── settings.py    # Конфигурационные значения приложения: порты, строка БД...
│   │   │   │    └── utils.py       # Малоразмерные вторичные скрипты, утилиты
│   │   │   ├── db/                 # Подключение к БД, миграции
│   │   │   ├── integrations/       # Интеграция с внешними сервисами (SSO, API)
│   │   │   ├── models/             # Модели базы данных
│   │   │   │    ├── __init.py__
│   │   │   │    ├── base.py        # Базовая модель SQLAlchemy
│   │   │   │    └── dummy.py       # Временная модель-заглушка
│   │   │   ├── repositories/       # Скрипты для I/O логики (DAO)
│   │   │   ├── schemas/            # Pydantic-схемы
│   │   │   ├── services/           # Бизнес-логика
│   │   │   └── main.py             # Точка входа, FastApi-приложение
│   │   │
│   │   ├── __init.py__
│   │   └── run.py                  # Скрипт запуска ASGI
├── tests/                          # Пакет для тестирования приложения
├── .gitignore
├── poetry.lock                     # Хранит историю значения версий зависимостей (Генерирует Poetry)
├── pyproject.toml                  # Конфигурация Poetry: метаданные, зависимости
└── README.md                       # Документация к приложению
```

# Предварительный перечень технологий:
- Python 3.12
- FastApi
- PostgreSQL + asyncpg
- SQLAlchemy
- Uvicorn
- Pydantic
- Redis
- Dishka

# Установка зависимостей

1. Перейти в корневой каталог проекта, предварительно установив Poetry. \
После воспользуйтесь командой:
```commandline
poetry install --sync
```
2. Добавить файл конфигурации .env в корне проекта
```dotenv
# --- Приложение ---
APP_PORT=5000
APP_HOST=localhost

# --- PostgreSQL ---
URL_DATABASE=postgresql+asyncpg://<пользователь>:<пароль>@<хост>/<база данных>
PST_PORT=5432
PST_HOST=localhost
```
Вместо пропусков вставить свои значение

3. Применить миграции к базе данных
```commandline
alembic revision --autogenerate & alembic upgrade head
```

# Запуск приложения
Рекомендуется запуск в виртуальной среде Poetry. \
Пребывая в корневом каталоге проекта, воспользуйтесь командой:
```powershell
poetry run python run.py
```