from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel
from ...domain.entities.cart import Cart
from ...application.use_cases.cart_service import CartService
from ...core.dependencies import get_cart_repository, get_product_repository

router = APIRouter(prefix="/cart", tags=["Cart"])

def get_cart_service(
    cart_repo = Depends(get_cart_repository),
    product_repo = Depends(get_product_repository)
) -> CartService:
    return CartService(cart_repo, product_repo)

class AddCartItemRequest(BaseModel):
    product_id: str
    variation_id: str
    quantity: int

class RemoveCartItemRequest(BaseModel):
    product_id: str
    variation_id: str

@router.get("/", response_model=Cart)
async def get_cart(
    session_id: str = Header(..., description="Sepet Oturum ID'si"),
    service: CartService = Depends(get_cart_service)
):
    cart = await service.get_cart(session_id)
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    return cart

@router.post("/add", response_model=Cart)
async def add_item(
    req: AddCartItemRequest,
    session_id: str = Header(..., description="Sepet Oturum ID'si"),
    service: CartService = Depends(get_cart_service)
):
    try:
        return await service.add_item_to_cart(session_id, req.product_id, req.variation_id, req.quantity)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/remove", response_model=Cart)
async def remove_item(
    req: RemoveCartItemRequest,
    session_id: str = Header(..., description="Sepet Oturum ID'si"),
    service: CartService = Depends(get_cart_service)
):
    cart = await service.remove_item_from_cart(session_id, req.product_id, req.variation_id)
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    return cart
