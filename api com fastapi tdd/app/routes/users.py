from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.schemas.user import UserCreate, UserRead
from app.models.user_model import User
from app.core.db import get_repository_class

router = APIRouter()

def get_repo():
    RepoClass = get_repository_class()
    return RepoClass()

@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate, repo=Depends(get_repo)):
    user = User(**payload.dict())
    created = await repo.create(user)
    return created

@router.get("/", response_model=List[UserRead])
async def list_users(repo=Depends(get_repo)):
    return await repo.list()

@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: str, repo=Depends(get_repo)):
    user = await repo.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{user_id}", response_model=UserRead)
async def update_user(user_id: str, payload: UserCreate, repo=Depends(get_repo)):
    updated = await repo.update(user_id, payload.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: str, repo=Depends(get_repo)):
    deleted = await repo.delete(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return None
