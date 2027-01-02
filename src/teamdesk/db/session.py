from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from teamdesk.core.config import get_settings

settings = get_settings()

engine = create_async_engine(
    settings.database_url,           # postgresql+asyncpg://...
    pool_size=10,                    # steady connections
    max_overflow=20,                 # extra under bursts
    pool_pre_ping=True,              # drop dead connections gracefully
    echo=settings.debug,             # log SQL while debugging
)

SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_session() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session                # closed automatically afterwards 
        
        
