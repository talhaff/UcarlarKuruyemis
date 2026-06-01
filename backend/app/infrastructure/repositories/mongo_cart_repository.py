from typing import Optional
from ...domain.repositories.cart_repository import CartRepository
from ...domain.entities.cart import Cart
from ..database.mongo_models.cart import CartDocument

class MongoCartRepository(CartRepository):
    async def get_by_session_id(self, session_id: str) -> Optional[Cart]:
        doc = await CartDocument.find_one({"session_id": session_id})
        return Cart(**doc.model_dump()) if doc else None
    
    async def save(self, cart: Cart) -> Cart:
        doc = await CartDocument.find_one({"session_id": cart.session_id})
        if doc:
            await doc.update({"$set": cart.model_dump()})
        else:
            doc = CartDocument(**cart.model_dump())
            await doc.insert()
        return cart
        
    async def delete(self, session_id: str) -> bool:
        doc = await CartDocument.find_one({"session_id": session_id})
        if doc:
            await doc.delete()
            return True
        return False
