from fastapi import APIRouter

# Import routes
from app.api.endpoints import auth

route = APIRouter()

route.include_router(auth.router)

