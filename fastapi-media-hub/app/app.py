from fastapi import FastAPI
from app.schemas import PostCreate
from fastapi.responses import JSONResponse
from app.db import Post, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health_check():
    return {"message": "server is running!"}