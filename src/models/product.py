import enum
from sqlalchemy import String, Enum, Text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column
from src.models.base import Base

class ProductStatus(str, enum.Enum):
    AVAILABLE = "AVAILABLE"
    RESERVED = "RESERVED"
    SOLD = "SOLD"

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String)
    category: Mapped[str] = mapped_column(String)
    photo_urls: Mapped[list[str]] = mapped_column(ARRAY(String))
    description_summary: Mapped[str] = mapped_column(Text)
    size: Mapped[str] = mapped_column(String)
    color: Mapped[str] = mapped_column(String)
    specific_measurements: Mapped[str] = mapped_column(String)
    status: Mapped[ProductStatus] = mapped_column(Enum(ProductStatus), default=ProductStatus.AVAILABLE)
