from app.schemas.user import UserCreate
from pydantic import ValidationError

def test_user_create_schema_valid():
    data = {"name": "Alice", "email": "alice@example.com", "age": 30}
    u = UserCreate(**data)
    assert u.name == "Alice"

def test_user_create_schema_invalid_email():
    try:
        UserCreate(name="Bob", email="not-an-email")
        assert False, "should have raised"
    except ValidationError:
        assert True
