import pytest

@pytest.mark.asyncio
async def test_create_and_get_user(client):
    payload = {"name": "API User", "email": "api@example.com"}
    r = await client.post("/users/", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == payload["name"]
    assert "id" in data

    uid = data["id"]
    r2 = await client.get(f"/users/{uid}")
    assert r2.status_code == 200
    data2 = r2.json()
    assert data2["email"] == payload["email"]

@pytest.mark.asyncio
async def test_list_users_empty(client):
    r = await client.get("/users/")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
