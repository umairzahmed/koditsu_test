from contextlib import asynccontextmanager

from beanie import init_beanie
from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient

from config import Settings
from models import Note
from routers.notes import router

settings = Settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncIOMotorClient(settings.mongodb_url)
    await init_beanie(
        database=client[settings.db_name],
        document_models=[Note],
    )
    yield
    client.close()


app = FastAPI(title="Notes Service", version="0.1.0", lifespan=lifespan)
app.include_router(router, prefix="/notes", tags=["notes"])
