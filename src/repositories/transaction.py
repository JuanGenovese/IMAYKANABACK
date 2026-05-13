from sqlalchemy.ext.asyncio import AsyncSession
from src.models.product import Product, ProductStatus
from src.models.transaction import Transaction

class TransactionRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_transaction(
        self,
        product: Product,
        transaction_type: str,
        whatsapp_contact: str = None
    ) -> Transaction:
        transaction = Transaction(
            product_id=product.id,
            transaction_type=transaction_type,
            whatsapp_contact=whatsapp_contact
        )
        self.session.add(transaction)
        
        # update product status
        if transaction_type == "RESERVED":
            product.status = ProductStatus.RESERVED
        elif transaction_type == "SOLD":
            product.status = ProductStatus.SOLD
            
        await self.session.flush()
        await self.session.refresh(transaction)
        await self.session.refresh(product)
        return transaction
