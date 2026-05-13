import pytest
from httpx import AsyncClient, ASGITransport
from src.main import app
from src.db.session import get_db
from src.models.product import ProductStatus

class MockProduct:
    def __init__(self, id, name, category, status):
        self.id = id
        self.name = name
        self.category = category
        self.photo_urls = ["http://img1"]
        self.description_summary = "Desc"
        self.size = "M"
        self.color = "Rojo"
        self.specific_measurements = "Largo 40"
        self.status = status

class MockRepository:
    def __init__(self, *args, **kwargs):
        pass

    async def get_all(self):
        return [
            MockProduct(1, "Blusa", "Blusón", ProductStatus.AVAILABLE),
            MockProduct(2, "Pantalón", "Pantalón", ProductStatus.RESERVED)
        ]

    async def get_by_id_or_raise(self, product_id):
        from src.core.exceptions import ProductNotFoundException
        if product_id == 1:
            return MockProduct(1, "Blusa", "Blusón", ProductStatus.AVAILABLE)
        if product_id == 2:
            return MockProduct(2, "Pantalón", "Pantalón", ProductStatus.RESERVED)
        if product_id == 3:
            return MockProduct(3, "Chaqueta", "Chaqueta", ProductStatus.SOLD)
        raise ProductNotFoundException()

async def override_get_db():
    yield None

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
def mock_repo(monkeypatch):
    import src.services.product
    monkeypatch.setattr(src.services.product, "ProductRepository", MockRepository)

@pytest.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
