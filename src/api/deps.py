from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.session import get_db
from src.services.product import ProductService

async def get_product_service(session: AsyncSession = Depends(get_db)) -> ProductService:
    return ProductService(session)
