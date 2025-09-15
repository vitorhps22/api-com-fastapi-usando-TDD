import pytest
from app.main import create_app
from httpx import AsyncClient
from app.repositories.memory_repo import MemoryRepository

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.fixture
async def app():
    return create_app()

@pytest.fixture
async def client(app):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

@pytest.fixture
def memory_repo():
    return MemoryRepository()
