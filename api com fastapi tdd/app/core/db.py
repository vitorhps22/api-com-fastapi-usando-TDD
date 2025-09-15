import os
from dotenv import load_dotenv

load_dotenv()
MONGO_URL = os.getenv("MONGO_URL")

def get_repository_class():
    if MONGO_URL:
        from app.repositories.mongo_repo import MongoRepository
        return MongoRepository
    else:
        from app.repositories.memory_repo import MemoryRepository
        return MemoryRepository
