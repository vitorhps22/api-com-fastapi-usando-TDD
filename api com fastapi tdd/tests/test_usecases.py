import pytest
from app.models.user_model import User

@pytest.mark.asyncio
async def test_memory_repo_crud(memory_repo):
    u = User(name="TDD", email="tdd@example.com")

    created = await memory_repo.create(u)
    assert created.id == u.id

    listed = await memory_repo.list()
    assert len(listed) == 1

    got = await memory_repo.get(u.id)
    assert got.email == u.email

    updated = await memory_repo.update(u.id, {"name": "TDD2"})
    assert updated.name == "TDD2"

    deleted = await memory_repo.delete(u.id)
    assert deleted is True

    assert await memory_repo.get(u.id) is None
