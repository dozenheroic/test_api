import pytest
from httpx import AsyncClient, ASGITransport
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from api import app


@pytest.mark.asyncio
async def test_ping():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.get("/ping")
        assert r.status_code == 200
        assert r.json() == {"message": "pong"}


@pytest.mark.asyncio
async def test_sum_numbers():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.get("/sum", params={"a": 2, "b": 3})
        assert r.status_code == 200
        assert r.json()["result"] == 5


@pytest.mark.asyncio
async def test_sum_missing_params():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.get("/sum")
        assert r.status_code == 422


@pytest.mark.asyncio
async def test_divide_ok():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.post("/divide", json={"a": 10, "b": 2})
        assert r.status_code == 200
        assert r.json()["result"] == 5


@pytest.mark.asyncio
async def test_divide_by_zero():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.post("/divide", json={"a": 10, "b": 0})
        assert r.status_code == 400
        assert r.json()["detail"] == "Division by zero"


@pytest.mark.asyncio
async def test_divide_missing_fields():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.post("/divide", json={})
        assert r.status_code == 422


@pytest.mark.asyncio
async def test_not_found():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r = await ac.get("/no-such-route")
        assert r.status_code == 404
