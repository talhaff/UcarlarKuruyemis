from uuid import uuid4, UUID
from ...domain.entities.order import Order, OrderItem, OrderStatus
from ...domain.repositories.order_repository import OrderRepository
from ...domain.repositories.product_repository import ProductRepository
from ...domain.repositories.cart_repository import CartRepository
from datetime import datetime

class OrderService:
    def __init__(self, order_repo: OrderRepository, product_repo: ProductRepository, cart_repo: CartRepository):
        self.order_repo = order_repo
        self.product_repo = product_repo
        self.cart_repo = cart_repo

    async def checkout(self, session_id: str, user_id: str) -> Order:
        cart = await self.cart_repo.get_by_session_id(session_id)
        if not cart or not cart.items:
            raise ValueError("Sepet boş")

        reserved_items = []
        try:
            # 1. ATOMİK STOK DÜŞÜRME (RACE CONDITION ENGELLENİR)
            for item in cart.items:
                success = await self.product_repo.decrease_stock(item.product_id, item.variation_id, item.quantity)
                if not success:
                    raise ValueError(f"Stok yetersiz veya ürün bulunamadı: {item.product_id}")
                reserved_items.append(item)

            # 2. SQL SERVER SİPARİŞ OLUŞTURMA
            order_items = [
                OrderItem(
                    id=uuid4(),
                    product_id=item.product_id,
                    variation_id=item.variation_id,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    total_price=item.unit_price * item.quantity
                ) for item in cart.items
            ]
            
            # String olarak gelen user_id UUID'ye çevriliyor
            parsed_user_id = UUID(user_id) if isinstance(user_id, str) else user_id
            
            order = Order(
                id=uuid4(),
                user_id=parsed_user_id,
                status=OrderStatus.PENDING,
                total_amount=cart.total_amount,
                payment_id=None,
                items=order_items,
                created_at=datetime.utcnow()
            )
            created_order = await self.order_repo.create(order)
            
            # 3. SEPETİ TEMİZLE
            await self.cart_repo.delete(session_id)
            return created_order

        except Exception as e:
            # HATA DURUMUNDA STOKLARI GERİ VER (COMPENSATING TRANSACTION)
            for item in reserved_items:
                # decrease_stock methoduna negatif değer verilerek stok $inc ile artırılır
                await self.product_repo.decrease_stock(item.product_id, item.variation_id, -item.quantity)
            raise e
