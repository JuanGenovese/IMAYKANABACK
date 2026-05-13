from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from src.repositories.product import ProductRepository
from src.models.product import Product, ProductStatus
from src.schemas.product import ProductList, ProductDetail, ProductCreate

class ProductService:
    def __init__(self, session: AsyncSession):
        self.repository = ProductRepository(session)

    async def list_products(self) -> List[ProductList]:
        products = await self.repository.get_all()
        return [ProductList.model_validate(p) for p in products]

    async def get_product_detail(self, product_id: int) -> ProductDetail:
        product = await self.repository.get_by_id_or_raise(product_id)
        
        return ProductDetail.model_validate(product)

    async def create_product(self, product_in: ProductCreate) -> ProductDetail:
        product = Product(
            **product_in.model_dump(),
            status=ProductStatus.AVAILABLE
        )
        created_product = await self.repository.create(product)
        return ProductDetail.model_validate(created_product)
