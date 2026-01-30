from collections.abc import AsyncGenerator
import uuid

from sqlalchemy import Column, Integer, String, Text ,ForeignKey , DateTime
from sqlalchemy.dialects.postgresql import UUID
from  sqlalchemy.ext.asyncio import AsyncSession, create_async_engine , async_sessionmaker
from sqlalchemy.orm import DeclarativeBase , relationship
from datetime import datetime

DATABSE_URL="sqlite+aiosqlite:///./test.db"

class Base(DeclarativeBase):
    pass

class Post(Base):
    __tablename__ = "posts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    caption = Column(Text)
    url = Column(String ,nullable=False)
    fileType = Column(String ,nullable=False)
    fileName = Column(String ,nullable=False)
    createdAt = Column(DateTime , default=datetime.utcnow)

# create engine and sessionmaker : this will look the model like above and create the database and tables
engine = create_async_engine(DATABSE_URL)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

# create database and tables
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)# this will find all the classes inherited declarativebase and create them indside Database

#this will allow us to access the database and read and write from it asyncrounsly
async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session
