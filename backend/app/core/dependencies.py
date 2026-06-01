from fastapi import Depends
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from ..domain.repositories.user_repository import UserRepository
from ..domain.repositories.order_repository import OrderRepository
from ..domain.repositories.product_repository import ProductRepository
from ..domain.repositories.cart_repository import CartRepository

from ..infrastructure.repositories.sql_user_repository import SQLUserRepository
from ..infrastructure.repositories.sql_order_repository import SQLOrderRepository
from ..infrastructure.repositories.mongo_product_repository import MongoProductRepository
from ..infrastructure.repositories.mongo_cart_repository import MongoCartRepository

# SQL Server URL
DATABASE_URL = "mssql+aioodbc://sa:Ucarlar.2026_Secure@localhost/master?driver=ODBC+Driver+17+for+SQL+Server"
engine = create_async_engine(DATABASE_URL, echo=True)
async_session_maker = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session

def get_user_repository(session: AsyncSession = Depends(get_db_session)) -> UserRepository:
    return SQLUserRepository(session)

def get_order_repository(session: AsyncSession = Depends(get_db_session)) -> OrderRepository:
    return SQLOrderRepository(session)

def get_product_repository() -> ProductRepository:
    return MongoProductRepository()

def get_cart_repository() -> CartRepository:
    return MongoCartRepository()
