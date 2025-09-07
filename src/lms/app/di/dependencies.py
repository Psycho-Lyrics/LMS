from .. db.settings import AsyncSessionLocal

async def get_db():
    """
    Функция-зависимость. Создаёт локальную сессию с базой данных и закрывает её.
    """
    try:
        async with AsyncSessionLocal() as session:
            return session
    finally:
        session.close()
