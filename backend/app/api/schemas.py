from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
from ..core.enums import PriorityLevel, SignalCategory


class SignalCreate(BaseModel):
    """What the user/sensor sends to us."""
    content: str = Field(..., min_length=1, max_length=1000)
    source_id: str
    location: Optional[Dict[str, float]] = None


class SignalRead(BaseModel):
    """What we send back to the user."""
    id: str
    timestamp: datetime
    content: str
    priority: PriorityLevel
    category: SignalCategory
    confidence: float
    processing_trace: List[Dict]

    class Config:
        from_attributes = True
