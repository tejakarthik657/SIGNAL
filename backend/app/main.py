from fastapi import FastAPI
from .api.routes import signals, health
from .storage.mongodb import db

app = FastAPI(
    title="SIGNAL: Smart Intelligent Guidance Network",
    description="Privacy-first community intelligence system",
    version="0.1.0"
)


# Database Lifecycle Management
@app.on_event("startup")
async def startup_db_client():
    await db.connect()


@app.on_event("shutdown")
async def shutdown_db_client():
    await db.close()


# Include Routers
app.include_router(signals.router)
app.include_router(health.router)


@app.get("/")
async def root():
    return {"message": "SIGNAL System Online", "docs": "/docs"}

