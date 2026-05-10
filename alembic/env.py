import asyncio
from logging.config import fileConfig

from alembic import context

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from app.core.config import get_settings

from app.models.base import Base
from app.models.user import User
from app.models.pet import Pet
from app.models.vaccination import Vaccination
from app.models.health_record import HealthRecord
from app.models.feeding import FeedingPlan
from app.models.weight_log import WeightLog
from app.models.reminder import Reminder
from app.models.event import Event


settings = get_settings()
print(settings.DATABASE_URL)

config = context.config

# ЛОГИ
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# URL БД
config.set_main_option(
    "sqlalchemy.url",
    settings.DATABASE_URL
)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Offline migrations."""

    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Online migrations."""

    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()