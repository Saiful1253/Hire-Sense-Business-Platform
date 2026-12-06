from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.database import (
    connect_to_mongodb,
    close_mongodb_connection,
    database,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongodb()

    app.state.database = database

    yield

    await close_mongodb_connection()


app = FastAPI(
    title="HireSense Business Platform API",
    description="Backend API for HireSense Business Platform",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to HireSense Business Platform API",
        "status": "running",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "HireSense Backend",
        "database": "connected",
    }