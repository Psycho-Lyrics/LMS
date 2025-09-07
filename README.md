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
│   │   │   │    ├── db_context.py  # Создание схем базы данных
│   │   │   │    ├── enums.py       # Классы-перечисления
│   │   │   │    ├── settings.py    # Конфигурационные значения приложения: порты, строка БД...
│   │   │   │    └── utils.py       # Малоразмерные вторичные скрипты, утилиты
│   │   │   ├── db/                 # Подключение к БД, миграции
│   │   │   │    └── settings.py    # Хранит движок и асинхронную фабрику сессий
│   │   │   ├── di/                 # Конфигурация di-контейнера
│   │   │   │    ├── __init__.py    
│   │   │   │    ├── annotated.py   # Хранит аннотации типов для Depends
│   │   │   │    └── dependencies.py # Хранит объекты-зависимости для Depends
│   │   │   ├── integrations/       # Интеграция с внешними сервисами (SSO, API)
│   │   │   ├── models/             # Модели базы данных
│   │   │   ├── poetry_cli/         # Содержит скрипты для работы в виртуальном окружении Poetry
│   │   │   ├── repositories/       # Скрипты для I/O логики (DAO)
│   │   │   ├── schemas/            # Pydantic-схемы
│   │   │   ├── services/           # Бизнес-логика
│   │   │   └── main.py             # Точка входа, FastApi-приложение
│   │   │
│   │   ├── __init.py__
│   │   └── run.py                  # Скрипт запуска ASGI
│   └── __init__.py                 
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
LMS_APP_PORT=5000
LMS_APP_HOST=localhost

# --- PostgreSQL ---
LMS_PST_USER=postgres
LMS_PST_PASSWORD=0000
LMS_PST_DATABASE=lms

LMS_PST_PORT=5432
LMS_PST_HOST=localhost
```

3. Применить миграции к базе данных
```commandline
poetry run db-migrate
poetry run db-upgrade
```

# Запуск приложения
Пребывая в корневом каталоге проекта, воспользуйтесь командой:
```powershell
poetry run start
```
