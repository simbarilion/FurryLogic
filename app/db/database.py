from collections.abc import AsyncGenerator
from typing import Any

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


async def get_db() -> AsyncGenerator[AsyncSession | Any, Any]:
    """Зависимость для инъекции сессии в роутеры"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


async def get_test_db() -> AsyncGenerator[AsyncSession | Any, Any]:
    """Создает сессию для тестов (с тестовой базой данных)"""
    test_engine = create_async_engine(settings.TEST_DATABASE_URL, echo=False)
    test_session = async_sessionmaker(bind=test_engine, class_=AsyncSession, expire_on_commit=False)
    async with test_session() as session:
        try:
            yield session
        finally:
            await session.close()
