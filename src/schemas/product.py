from pydantic import BaseModel, Field, ConfigDict, computed_field
from typing import List
from src.models.product import ProductStatus

class ProductBase(BaseModel):
    name: str = Field(..., description="Nombre de la prenda")
    category: str = Field(..., description="Categoría (Blusón, Pantalón, etc)")
    photo_urls: List[str] = Field(default_factory=list, description="Lista de URLs de fotos")
    description_summary: str = Field(..., description="Resumen descriptivo breve")

class ProductCreate(ProductBase):
    size: str = Field(..., description="Talla de la prenda")
    color: str = Field(..., description="Color de la prenda")
    specific_measurements: str = Field(..., description="Medidas en centímetros u otra unidad")

class ProductList(ProductBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ProductDetail(ProductBase):
    id: int
    size: str = Field(..., description="Talla de la prenda")
    color: str = Field(..., description="Color de la prenda")
    specific_measurements: str = Field(..., description="Medidas en centímetros u otra unidad")
    status: ProductStatus = Field(..., description="Estado interno de sistema")
    
    @computed_field
    @property
    def is_available(self) -> bool:
        """Banderín calculado proactivamente que indica disponibilidad"""
        return self.status not in (ProductStatus.RESERVED, ProductStatus.SOLD)
    
    model_config = ConfigDict(from_attributes=True)
