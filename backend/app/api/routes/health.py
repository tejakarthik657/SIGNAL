from fastapi import APIRouter, Depends
from ...storage.mongodb import db
from ...dependencies import get_signal_service

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/")
async def health_check():
    """Basic system health check."""
    return {
        "status": "online",
        "service": "SIGNAL System",
        "version": "0.1.0"
    }


@router.get("/database")
async def database_health():
    """Check database connection status."""
    try:
        # Ping the database
        await db.client.admin.command('ping')
        return {
            "status": "connected",
            "database": "MongoDB",
            "connection": "healthy"
        }
    except Exception as e:
        return {
            "status": "disconnected",
            "database": "MongoDB",
            "error": str(e)
        }


@router.get("/system")
async def system_diagnostics(service = Depends(get_signal_service)):
    """Get system statistics and diagnostics."""
    try:
        total_signals = await service.repo.count_all()
        return {
            "status": "operational",
            "total_signals": total_signals,
            "pipeline_status": "active"
        }
    except Exception as e:
        return {
            "status": "degraded",
            "error": str(e)
        }
