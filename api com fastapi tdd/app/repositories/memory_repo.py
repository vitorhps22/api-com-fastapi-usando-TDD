from typing import List, Optional
from app.models.user_model import User

class MemoryRepository:
    def __init__(self):
        self._data: dict[str, User] = {}

    async def create(self, user: User) -> User:
        self._data[user.id] = user
        return user

    async def list(self) -> List[User]:
        return list(self._data.values())

    async def get(self, user_id: str) -> Optional[User]:
        return self._data.get(user_id)

    async def update(self, user_id: str, data: dict) -> Optional[User]:
        user = self._data.get(user_id)
        if not user:
            return None
        updated = user.copy(update=data)
        self._data[user_id] = updated
        return updated

    async def delete(self, user_id: str) -> bool:
        return self._data.pop(user_id, None) is not None
