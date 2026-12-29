"""FastAPI application entry point."""

from fastapi import FastAPI

from .api.router import api_router

app = FastAPI(title="Shopee Clone API")
app.include_router(api_router, prefix="/api")
