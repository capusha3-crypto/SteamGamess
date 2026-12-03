from fastapi import FastAPI
from app.api.endpoints.routes import route

app = FastAPI()

app.include_router(route)



