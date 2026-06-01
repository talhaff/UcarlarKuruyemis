from fastapi import APIRouter, Depends, Header, HTTPException
from typing import List
from uuid import UUID
from ...domain.entities.order import Order
from ...application.use_cases.order_service import OrderService
from ...core.dependencies import get_order_repository, get_product_repository, get_cart_repository
from ...domain.repositories.order_repository import OrderRepository

router = APIRouter(prefix="/orders", tags=["Orders"])

def get_order_service(
    order_repo = Depends(get_order_repository),
    product_repo = Depends(get_product_repository),
    cart_repo = Depends(get_cart_repository)
) -> OrderService:
    return OrderService(order_repo, product_repo, cart_repo)

@router.post("/checkout", response_model=Order)
async def checkout(
    session_id: str = Header(..., description="Sepet Oturum ID'si"),
    user_id: str = Header(..., description="Kullanıcı ID'si"),
    service: OrderService = Depends(get_order_service)
):
    try:
        return await service.checkout(session_id, user_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error: " + str(e))

@router.get("/", response_model=List[Order])
async def list_orders(
    user_id: str = Header(...),
    order_repo: OrderRepository = Depends(get_order_repository)
):
    try:
        parsed_uuid = UUID(user_id)
        return await order_repo.get_by_user_id(parsed_uuid)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid User ID")
