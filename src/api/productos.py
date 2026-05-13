from fastapi import APIRouter, Depends
from typing import List
from src.schemas.product import ProductList, ProductDetail
from src.services.product import ProductService
from src.api.deps import get_product_service

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.get("", response_model=List[ProductList])
async def list_products(service: ProductService = Depends(get_product_service)):
    return await service.list_products()

@router.get("/{id}", response_model=ProductDetail)
async def get_product_detail(id: int, service: ProductService = Depends(get_product_service)):
    return await service.get_product_detail(id)
