import pytest

pytestmark = pytest.mark.asyncio

async def test_listar_productos_catalogo_general(client, mock_repo):
    response = await client.get("/productos")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] == "Blusa"

async def test_detalle_prenda_disponible_muestra_disponible(client, mock_repo):
    response = await client.get("/productos/1")
    assert response.status_code == 200
    data = response.json()
    assert data["is_available"] is True
    assert data["status"] == "AVAILABLE"

async def test_detalle_prenda_reservada_frena_reserva(client, mock_repo):
    response = await client.get("/productos/2")
    assert response.status_code == 200
    data = response.json()
    assert data["is_available"] is False
    assert data["status"] == "RESERVED"

async def test_detalle_prenda_vendida_frena_reserva(client, mock_repo):
    response = await client.get("/productos/3")
    assert response.status_code == 200
    data = response.json()
    assert data["is_available"] is False
    assert data["status"] == "SOLD"

async def test_excepcion_producto_no_encontrado(client, mock_repo):
    response = await client.get("/productos/999")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Producto no encontrado"
