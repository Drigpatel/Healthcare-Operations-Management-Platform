import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import api_router
from app.core.config import settings
from app.core.database import Base, engine
from app.core.logging_config import configure_logging
import app.models  # noqa: F401

configure_logging()
app = FastAPI(title="Enterprise Healthcare Management API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)
app.include_router(api_router, prefix="/api/v1")

@app.on_event("startup")
def initialize_demo_database():
    # Convenience for a portfolio demo only; use Alembic migrations in deployed environments.
    Base.metadata.create_all(bind=engine)

@app.get("/health", tags=["Operations"])
def health():
    return {"status": "healthy", "service": "enterprise-healthcare-management-api"}
