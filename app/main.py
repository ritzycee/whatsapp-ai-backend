from fastapi import FastAPI
from app.webhook import router as webhook_router
from app.db import engine, Base

app = FastAPI(title="WhatsApp Multi-tenant Backend")

# create tables for dev (use alembic in production)
Base.metadata.create_all(bind=engine)

app.include_router(webhook_router, prefix="")

@app.get("/health")
async def health():
    return {"status": "ok"}
