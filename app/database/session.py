#from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_session
from sqlmodel import SQLModel
from sqlalchemy.orm import sessionmaker

from typing import Annotated
from fastapi import Depends
from app.config import settings

engine = create_async_engine(
    url=settings.POSTGRES_URL,
    echo=True,
    #connect_args={"check_same_thread": False},
)

async def create_db_tables():
    async with engine.begin() as connection:
        #from app.api.schemas.shipment import Shipment
        await connection.run_sync(SQLModel.metadata.create_all)


async def get_session():
    async_session= sessionmaker(bind=engine,class_=AsyncSession,expire_on_commit=False)
    async with async_session() as session:
        yield session

"""session=Session(bind=engine)
session.get(
    Shipment,12708
)
session.add(
    Shipment()
)
session.commit()"""


