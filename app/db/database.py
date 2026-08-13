from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import get_settings

settings = get_settings()


engine = create_async_engine(  # асинхронный движок engine с настройкой пула соединений с базой данных
    settings.DATABASE_URL,
    echo=settings.ENVIRONMENT == "development",  # логи SQL только в dev-режиме
    pool_pre_ping=True,  # проверка соединения
    pool_size=10,  # количество соединений, всегда доступных для повторного использования при нормальном трафике
    max_overflow=20,  # временные дополнительные соединения сверх pool_size, если все базовые соединения заняты
    pool_timeout=30,  # timeout соединения из пула перед тем, как будет выброшена ошибка TimeoutError
)

AsyncSessionLocal = async_sessionmaker(  # создание фабрики асинхронных сессий
    bind=engine,  # фабрика будет использовать асинхронный движок engine для создания сессий
    class_=AsyncSession,  # тип создаваемых сессий - AsyncSession
    expire_on_commit=False,  # для работы с атрибутами объектов после вызова commit()
)


async def get_db():
    """Зависимость для инъекции сессии в роутеры"""
    async with AsyncSessionLocal() as session:
        yield session
