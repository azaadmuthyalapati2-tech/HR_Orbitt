from fastapi import FastAPI
from app.roters.routers import LoginService
from app.roters.routers import router


app = FastAPI()


app.include_router(router)
