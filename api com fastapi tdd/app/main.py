from fastapi import FastAPI
from app.routes import users

def create_app():
    app = FastAPI(title="FastAPI TDD Example")
    app.include_router(users.router, prefix="/users", tags=["users"])
    return app

app = create_app()
