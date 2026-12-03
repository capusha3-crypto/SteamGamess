from fastapi import APIRouter

# Import routes
from app.api.endpoints import auth, login, errors, menu

route = APIRouter()

route.include_router(auth.router)
route.include_router(login.router)
route.include_router(errors.router)
route.include_router(menu.router)


