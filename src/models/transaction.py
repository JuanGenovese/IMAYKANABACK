from typing import Optional
from datetime import datetime
from sqlalchemy import ForeignKey, DateTime, String
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base
from src.models.product import Product

class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    transaction_type: Mapped[str] = mapped_column(String) # "RESERVED" or "SOLD"
    whatsapp_contact: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    product: Mapped[Product] = relationship("Product")
