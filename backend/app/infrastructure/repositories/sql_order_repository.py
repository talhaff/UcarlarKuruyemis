from typing import Optional, List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ...domain.repositories.order_repository import OrderRepository
from ...domain.entities.order import Order
from ..database.sql_models.order import OrderModel, OrderItemModel

class SQLOrderRepository(OrderRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, order_id: UUID) -> Optional[Order]:
        result = await self.session.execute(select(OrderModel).where(OrderModel.id == str(order_id)))
        model = result.scalar_one_or_none()
        return Order(**model.__dict__, items=[]) if model else None

    async def get_by_user_id(self, user_id: UUID) -> List[Order]:
        result = await self.session.execute(select(OrderModel).where(OrderModel.user_id == str(user_id)))
        models = result.scalars().all()
        return [Order(**model.__dict__, items=[]) for model in models]

    async def create(self, order: Order) -> Order:
        order_dict = order.model_dump(exclude={'items'}, mode='json')
        order_model = OrderModel(**order_dict)
        self.session.add(order_model)
        
        for item in order.items:
            item_model = OrderItemModel(**item.model_dump(mode='json'), order_id=order_model.id)
            self.session.add(item_model)
            
        await self.session.commit()
        return order

    async def update_status(self, order_id: UUID, status: str) -> bool:
        result = await self.session.execute(select(OrderModel).where(OrderModel.id == str(order_id)))
        model = result.scalar_one_or_none()
        if model:
            model.status = status
            await self.session.commit()
            return True
        return False
