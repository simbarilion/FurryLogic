from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.db.database import settings

test_engine = create_async_engine(settings.TEST_DATABASE_URL, echo=False)
TestSessionLocal = async_sessionmaker(bind=test_engine, class_=AsyncSession, expire_on_commit=False)


async def get_test_db():
    """Создает сессию для тестов (с тестовой базой данных)"""
    async with TestSessionLocal() as session:
        yield session
