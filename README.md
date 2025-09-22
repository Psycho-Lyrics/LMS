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
│   │   │   │    ├── academic/      # Хранит модели связанные с оценками студентов
│   │   │   │    ├── assessment/          # Хранит модели связанные с тестирование
│   │   │   │    ├── association_table/   # Хранит ассоциативные связи для many-to-many связей
│   │   │   │    ├── courses/       # Хранит модели связанные с курсами
│   │   │   │    ├── users/         # Хранит модели связанные с пользователями
│   │   │   │    ├── base.py        # Базовый класс для моеделй SQLALchemy
│   │   │   ├── poetry_cli/         # Содержит скрипты для работы в виртуальном окружении Poetry
│   │   │   │    ├── main/              # Хранит области для централизации контекста (app, db..)
│   │   │   │    ├── __init__.py    
│   │   │   │    ├── alembic_cli.py     # Скрипты для работы с alembic
│   │   │   │    └── run_application.py # Скрипты для запуска приложения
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
- SqlAdmin
- Redis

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
# Испильзуется для настройкий авторизации в админ панели
LMS_SECRETE_KEY=<секретные ключ>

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

# Админ панель
В данном приложении реализована админ панель, с помощью технологии SqlAdmin. Для того чтобы получить доступ к ней, нужно
вбить в поисковую строку браузера

```dotenv
<Адресс приложения>/amdin
```

# Перечень доступных команд
Для корректной работы команд важно находится в корне проекта
## app:
```powershell
poetry run app start [OPTION: --migration --reload] - запуск FastApi + Uvicorn
```
## db:
```poweshell
poetry run alembic migrate [OPTION "revision_message"] - Генерация миграции
poetry run alembic upgrade - Закрепление миграции

poetry run db init - Пересоздание схемы public, применение актуальной ревизии, наполнение моковыми данными
```