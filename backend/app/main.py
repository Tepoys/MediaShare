from fastapi import APIRouter, FastAPI

app = FastAPI()
api = APIRouter(prefix="/api")
v1 = APIRouter(prefix="/v1")

api.include_router(v1)
app.include_router(api)
