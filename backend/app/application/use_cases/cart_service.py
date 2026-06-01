from typing import Optional
from ...domain.entities.cart import Cart, CartItem
from ...domain.repositories.cart_repository import CartRepository
from ...domain.repositories.product_repository import ProductRepository
from datetime import datetime

class CartService:
    def __init__(self, cart_repo: CartRepository, product_repo: ProductRepository):
        self.cart_repo = cart_repo
        self.product_repo = product_repo

    async def add_item_to_cart(self, session_id: str, product_id: str, variation_id: str, quantity: int) -> Cart:
        if quantity <= 0:
            raise ValueError("Miktar sıfırdan büyük olmalıdır.")

        product = await self.product_repo.get_by_id(product_id)
        if not product or not product.is_active:
            raise ValueError("Ürün bulunamadı veya aktif değil.")

        variation = next((v for v in product.variations if v.variation_id == variation_id), None)
        if not variation:
            raise ValueError("Ürün varyasyonu bulunamadı.")
            
        if variation.stock < quantity:
            raise ValueError("Yetersiz stok.")

        cart = await self.cart_repo.get_by_session_id(session_id)
        if not cart:
            cart = Cart(session_id=session_id, items=[], updated_at=datetime.utcnow())

        existing_item = next((item for item in cart.items if item.product_id == product_id and item.variation_id == variation_id), None)
        
        if existing_item:
            if variation.stock < (existing_item.quantity + quantity):
                raise ValueError("Yetersiz stok.")
            existing_item.quantity += quantity
        else:
            cart.items.append(CartItem(
                product_id=product_id,
                variation_id=variation_id,
                quantity=quantity,
                unit_price=variation.price
            ))
            
        cart.updated_at = datetime.utcnow()
        return await self.cart_repo.save(cart)

    async def remove_item_from_cart(self, session_id: str, product_id: str, variation_id: str) -> Optional[Cart]:
        cart = await self.cart_repo.get_by_session_id(session_id)
        if not cart:
            return None
            
        cart.items = [item for item in cart.items if not (item.product_id == product_id and item.variation_id == variation_id)]
        cart.updated_at = datetime.utcnow()
        
        return await self.cart_repo.save(cart)

    async def get_cart(self, session_id: str) -> Optional[Cart]:
        return await self.cart_repo.get_by_session_id(session_id)
