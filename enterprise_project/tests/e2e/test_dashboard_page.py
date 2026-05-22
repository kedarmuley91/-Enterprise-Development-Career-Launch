import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    response = await client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"

@pytest.mark.asyncio
async def test_index_page(client: AsyncClient):
    response = await client.get("/")
    assert response.status_code == 200
    html = response.read().decode("utf-8")
    assert "<html" in html
    assert "AuraFit" in html
    assert "tailwind" in html
