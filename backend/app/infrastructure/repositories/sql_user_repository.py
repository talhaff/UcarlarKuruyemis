from typing import Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ...domain.repositories.user_repository import UserRepository
from ...domain.entities.user import User
from ..database.sql_models.user import UserModel

class SQLUserRepository(UserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        result = await self.session.execute(select(UserModel).where(UserModel.id == str(user_id)))
        model = result.scalar_one_or_none()
        return User(**model.__dict__) if model else None

    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.session.execute(select(UserModel).where(UserModel.email == email))
        model = result.scalar_one_or_none()
        return User(**model.__dict__) if model else None

    async def create(self, user: User) -> User:
        model = UserModel(**user.model_dump(mode='json'))
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)
        return user
