from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import SQLModel

from api.v1.router import api_router
# from core.database import engine
from core.error_handlers import register_exception_handlers
from models import user  

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     SQLModel.metadata.create_all(engine)  
#     yield


app = FastAPI(title="Scalable API")
app.include_router(api_router, prefix="/api/v1")
register_exception_handlers(app)

print("Hello from main")
print("Hello from main")
print("Hello from main")