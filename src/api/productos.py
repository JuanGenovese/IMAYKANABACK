from fastapi import APIRouter, Depends, File, UploadFile, Form
from typing import List
import json
from src.schemas.product import ProductList, ProductDetail, ProductCreate
from src.services.product import ProductService
from src.services.storage import StorageService
from src.api.deps import get_product_service, get_storage_service

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.post("", response_model=ProductDetail)
async def create_product(
    name: str = Form(...),
    category: str = Form(...),
    description_summary: str = Form(...),
    size: str = Form(...),
    color: str = Form(...),
    specific_measurements: str = Form(...),
    file: UploadFile = File(...),
    service: ProductService = Depends(get_product_service),
    storage: StorageService = Depends(get_storage_service)
):
    # 1. Subir la imagen a S3
    file_content = await file.read()
    file_name = f"products/{file.filename}"
    photo_url = await storage.upload_file(file_content, file_name, content_type=file.content_type)
    
    # 2. Crear el objeto ProductCreate
    product_in = ProductCreate(
        name=name,
        category=category,
        description_summary=description_summary,
        size=size,
        color=color,
        specific_measurements=specific_measurements,
        photo_urls=[photo_url]
    )
    
    # 3. Guardar en DB
    return await service.create_product(product_in)

@router.get("", response_model=List[ProductList])
async def list_products(service: ProductService = Depends(get_product_service)):
    return await service.list_products()

@router.get("/{id}", response_model=ProductDetail)
async def get_product_detail(id: int, service: ProductService = Depends(get_product_service)):
    return await service.get_product_detail(id)
