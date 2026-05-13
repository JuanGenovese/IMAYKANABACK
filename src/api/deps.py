from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.session import get_db
from src.services.product import ProductService
from src.services.storage import StorageService

async def get_product_service(session: AsyncSession = Depends(get_db)) -> ProductService:
    return ProductService(session)

async def get_storage_service() -> StorageService:
    from src.services.storage import storage_service
    return storage_service
