from sqlalchemy import Column, String, DateTime, Numeric, ForeignKey, Integer
from sqlalchemy.orm import relationship
import uuid
from .base import Base

class OrderModel(Base):
    __tablename__ = "orders"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    status = Column(String(50), nullable=False, default="PENDING")
    total_amount = Column(Numeric(10, 2), nullable=False)
    payment_id = Column(String(255), nullable=True)
    created_at = Column(DateTime, nullable=False)
    
    user = relationship("UserModel", back_populates="orders")
    items = relationship("OrderItemModel", back_populates="order")

class OrderItemModel(Base):
    __tablename__ = "order_items"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False)
    product_id = Column(String(50), nullable=False)
    variation_id = Column(String(50), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    total_price = Column(Numeric(10, 2), nullable=False)
    
    order = relationship("OrderModel", back_populates="items")
