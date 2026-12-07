import os

from collections.abc import AsyncGenerator
from dotenv import load_dotenv

from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

load_dotenv()

DB_URL = os.environ.get("DB_URL")

if not DB_URL:
  raise ValueError("La variable de entorno DB_URL no está configurada.")
else:
  DB_URL = DB_URL.replace("postgresql://", "postgresql+asyncpg://")

engine = create_async_engine(DB_URL, echo=False)

AsyncLocalSession = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

async def init_db() -> None:
  async with engine.begin() as conn:
    await conn.run_sync(SQLModel.metadata.create_all)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
  async with AsyncLocalSession() as session:
    yield session