from fastapi import APIRouter, Depends, HTTPException
from typing import List
from ..schemas import SignalCreate, SignalRead
from ...dependencies import get_signal_service

router = APIRouter(prefix="/signals", tags=["Signals"])


@router.post("/", response_model=SignalRead)
async def ingest_signal(
    payload: SignalCreate, 
    service = Depends(get_signal_service)
):
    """Receive a raw signal, process it through rules, and store it."""
    try:
        result = await service.handle_incoming_signal(payload.model_dump())
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/feed", response_model=List[SignalRead])
async def get_signal_feed(
    priority_min: int = 1,
    service = Depends(get_signal_service)
):
    """Retrieve the latest prioritized signals."""
    signals = await service.repo.find_recent(priority_threshold=priority_min)
    return signals
